#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""列出仍未补证据的字段，并带上草稿选的引文（只读）。

    python step6/checks/show_open.py                # 全部未覆盖
    python step6/checks/show_open.py --limit 40 --offset 0
    python step6/checks/show_open.py --card mesopotamia

和 list_backlog 的区别：这个按「现在」复算，并直接贴上 draft_evidence 生成的
引文，方便一条条判「这句到底支不支持」，不必来回翻两个文件。
"""

from __future__ import annotations

import argparse
import collections
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "step6"))

import evidence as EV  # noqa: E402

UNKNOWN = ("未核", "未载", "不适用")


def drafts() -> dict[tuple[str, str], dict]:
    cand = sorted((ROOT / "reports" / "drafts").glob("*-drafts-*.json"))
    if not cand:
        return {}
    data = json.loads(cand[-1].read_text(encoding="utf-8"))
    return {(i["card"], i["field"]): i for i in data["items"]}


def levels() -> dict[tuple[str, str], str]:
    p = ROOT / "step2" / "build" / "22-instance.schema.json"
    if not p.exists():
        return {}
    out = {}
    for t, tv in json.loads(p.read_text(encoding="utf-8")).get("types", {}).items():
        for g in tv.get("content_groups", []):
            for f in g.get("fields", []):
                out[(t, f["id"])] = f.get("level", "")
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--offset", type=int, default=0)
    ap.add_argument("--card", default="")
    ap.add_argument("--level", default="core",
                    choices=["core", "conditional", "optional", "all"])
    args = ap.parse_args()

    ctx = EV.compute(strict=False)
    have = {(e["slug"], e["field"]) for e in ctx["ev_rows"]}
    dm = drafts()
    lvl = levels()
    open_rows = []
    for slug, claims in ctx["claims_by_slug"].items():
        card = ctx["cards"][slug]
        for c in claims:
            if c["kind"] != "fact" or c["value"].strip() in UNKNOWN:
                continue
            if (slug, c["field"]) in have:
                continue
            if args.level != "all" and lvl.get((card["type"], c["field"])) != args.level:
                continue
            open_rows.append((slug, c, card))
    if args.card:
        open_rows = [r for r in open_rows if r[0] == args.card]
    total = len(open_rows)
    if args.limit:
        open_rows = open_rows[args.offset:args.offset + args.limit]
    else:
        open_rows = open_rows[args.offset:]

    by_card = collections.OrderedDict()
    for slug, c, card in open_rows:
        by_card.setdefault(slug, []).append((c, card))
    print(f"未覆盖 {total} 条；本页 {len(open_rows)} 条，{len(by_card)} 张卡")
    for slug, items in by_card.items():
        print(f"■ {slug}（{items[0][1]['type']}）")
        for c, card in items:
            d = dm.get((slug, c["field"]), {})
            print(f"  {c['field']} ｜值: {c['value'][:80]}")
            q = (d.get("quote") or "（草稿未产出）")
            print(f"    跨度 {d.get('span', '?')} ｜引: {q[:150]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
