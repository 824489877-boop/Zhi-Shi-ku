#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把逐章建卡结果并入证据/判读输入（幂等）。

每章的中间结果在 step3/build/chapter-cards/chNN.json；这里只做搬运：
  - 同章旧卡、旧证据、旧判读先移除，再写入新结果（重跑不会翻倍）；
  - ch01–ch03 的既有数据原样保留；
  - 写前打印差异，--dry 只看不写。

用法：
  python step3/merge_chapter_cards.py --dry
  python step3/merge_chapter_cards.py
  python step3/merge_chapter_cards.py 4 6 7     # 只合并指定章
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

PKG = Path(__file__).resolve().parent.parent
CARDS = PKG / "step3" / "build" / "chapter-cards"
EV = PKG / "step6" / "inputs" / "evidence.json"
RV = PKG / "step6" / "inputs" / "reviews.json"


def load(p: Path) -> dict:
    return json.loads(p.read_text(encoding="utf-8"))


def dump(p: Path, data: dict) -> None:
    p.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("chapters", nargs="*", type=int)
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()

    files = sorted(CARDS.glob("ch??.json"))
    if a.chapters:
        files = [p for p in files if int(p.stem[2:]) in a.chapters]
    batches = [load(p) for p in files]
    doc_ids = {f"ch{b['chapter']:02d}" for b in batches}
    slugs = {c["slug"] for b in batches for c in b["cards"]}

    ev, rv = load(EV), load(RV)
    old_ev_cards = len(ev["cards"])
    old_ev_rows = len(ev["rows"])
    old_rv_ev = len(rv["evidence"])
    old_rv_cl = len(rv["claims"])

    # 先算出「合并后仍然有效的卡」全集 = 非目标章的旧卡 + 本轮入选卡。
    # 清理分两层：
    #   1. 指向被淘汰卡的旧行/旧判读 → 不在 valid，删除；
    #   2. 指向本轮入选卡的旧行/旧判读 → 虽在 valid，但本轮会整批重写，
    #      必须先删净，否则新旧叠加（曾导致 6223→10175 的翻倍）。
    # 只有 ch01–ch03 等「非目标章」的行按原样保留。
    kept_cards = [c for c in ev["cards"] if c["doc_id"] not in doc_ids]
    valid = {c["slug"] for c in kept_cards} | slugs
    ev["cards"] = kept_cards
    ev["rows"] = [r for r in ev["rows"] if r["card"] in valid and r["card"] not in slugs]
    rv["evidence"] = [r for r in rv["evidence"] if r["card"] in valid and r["card"] not in slugs]
    rv["claims"] = [r for r in rv["claims"] if r["card"] in valid and r["card"] not in slugs]

    for b in batches:
        ev["cards"].extend(b["cards"])
        ev["rows"].extend(b["evidence"])
        rv["evidence"].extend(b["reviews"]["evidence"])
        rv["claims"].extend(b["reviews"]["claims"])
        rv["bundles"].extend(b["reviews"].get("bundles", []))

    # 同章内可能为多个字段值生成同一条引文；按 (card,field,span,quote) 去重，
    # 保持首条出现顺序，避免证据层出现完全重复的行。
    def dedup(rows: list, keyfn) -> list:
        seen, out = set(), []
        for r in rows:
            k = keyfn(r)
            if k in seen:
                continue
            seen.add(k)
            out.append(r)
        return out

    row_key = lambda r: (r["card"], r["field"], r.get("span", ""), r.get("quote", ""))
    ev["rows"] = dedup(ev["rows"], row_key)
    rv["evidence"] = dedup(rv["evidence"], lambda r: (r["card"], r["field"], r.get("span", ""), r.get("claim", "")))
    rv["claims"] = dedup(rv["claims"], lambda r: (r["card"], r["field"], r.get("claim", "")))

    print(f"章：{', '.join(str(b['chapter']) for b in batches)}（{len(doc_ids)} 章）")
    print(f"卡：{old_ev_cards} → {len(ev['cards'])}（+{len(ev['cards']) - old_ev_cards}）")
    print(f"证据：{old_ev_rows} → {len(ev['rows'])}（+{len(ev['rows']) - old_ev_rows}）")
    print(f"证据判读：{old_rv_ev} → {len(rv['evidence'])}（+{len(rv['evidence']) - old_rv_ev}）")
    print(f"陈述判读：{old_rv_cl} → {len(rv['claims'])}（+{len(rv['claims']) - old_rv_cl}）")
    if a.dry:
        print("--dry：未写盘")
        return 0
    dump(EV, ev)
    dump(RV, rv)
    print(f"已写入 {EV.relative_to(PKG)} 与 {RV.relative_to(PKG)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
