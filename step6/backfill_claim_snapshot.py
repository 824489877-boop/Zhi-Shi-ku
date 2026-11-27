#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""给旧判读输入补值快照 `claim`。

判读从「按 (卡, 字段) 挂接」改成「按 (卡, 字段, 值快照) 挂接」之后，
没有 `claim` 的条目一律视为无法证明审的是哪句话。本脚本把**当前值**写进去，
让旧输入重新可用。

⚠ 这是一次「按当前值重新声明：这一版我审过」的动作。
   它不能证明当初审的就是这个值——只在你确认「自上次判读以来卡片值没动过」时才做。
   已经改过值的条目不会被覆盖，会被列为「冲突」并让脚本非零退出。

    python step6/backfill_claim_snapshot.py            # 只看差异，不写文件
    python step6/backfill_claim_snapshot.py --write    # 写入 step6/inputs/reviews.json
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PKG = ROOT.parent
sys.path.insert(0, str(ROOT))

import evidence as EV          # noqa: E402
from span import Source, norm  # noqa: E402

RV = ROOT / "inputs" / "reviews.json"
SECTIONS = ("claims", "evidence", "bundles")


def insert_after_field(entry: dict, value: str) -> dict:
    """把 claim 插在 field 之后，其余键序不动——diff 才看得清加了什么。"""
    if "claim" in entry:
        return entry
    out: dict = {}
    for k, v in entry.items():
        out[k] = v
        if k == "field":
            out["claim"] = value
    if "claim" not in out:
        out["claim"] = value
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true", help="写回 reviews.json（默认只看）")
    a = ap.parse_args()

    ev_cfg = EV.load_json(EV.INPUT_EV)
    rv = EV.load_json(RV)
    src = Source(EV.SRC)
    claims = {}
    for card in ev_cfg["cards"]:
        for c in EV.card_claims(card, src):
            claims[(card["slug"], c["field"])] = c

    filled: list[tuple[str, str, str]] = []
    ok = 0
    missing_field: list[str] = []
    conflict: list[tuple[str, str, str, str]] = []

    for sec in SECTIONS:
        for i, entry in enumerate(rv.get(sec, [])):
            key = (entry.get("card"), entry.get("field"))
            claim = claims.get(key)
            if claim is None:
                missing_field.append(f"{sec}[{i}] {key[0]}/{key[1]}")
                continue
            snap = entry.get("claim")
            if isinstance(snap, str) and snap.strip():
                if norm(snap) != norm(claim["value"]):
                    conflict.append((sec, key[0], key[1], snap))
                else:
                    ok += 1
                continue
            filled.append((sec, key[0], key[1]))
            rv[sec][i] = insert_after_field(entry, claim["value"])

    print(f"已有快照且一致：{ok} 条")
    print(f"待补快照：{len(filled)} 条")
    for sec, card, field in filled[:12]:
        print(f"  + {sec} {card}/{field}")
    if len(filled) > 12:
        print(f"  … 另 {len(filled) - 12} 条")
    if missing_field:
        print(f"\n找不到对应陈述的条目：{len(missing_field)} 条")
        for m in missing_field[:10]:
            print(f"  ? {m}")
    if conflict:
        print(f"\n**快照与现值不符：{len(conflict)} 条**——这些条目被判读甩开了，不要回填，要重审：")
        for sec, card, field, snap in conflict[:20]:
            print(f"  ! {sec} {card}/{field}：判读时「{snap}」，现在「{claims[(card, field)]['value']}」")

    if not a.write:
        print("\n（预览模式，未写文件；加 --write 写入）")
        return 1 if (conflict or missing_field) else 0

    RV.write_text(json.dumps(rv, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"\n已写入 {RV.relative_to(PKG)}：补 {len(filled)} 条快照")
    if conflict or missing_field:
        print("仍有冲突／孤儿条目未处理，evidence.py 会继续报错。")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
