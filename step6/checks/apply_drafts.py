#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把证据草稿按档合并进 evidence.json / reviews.json。

    python step6/checks/apply_drafts.py --grades A            # 先落硬证据
    python step6/checks/apply_drafts.py --grades A,B --cards mesopotamia,sumer
    python step6/checks/apply_drafts.py --grades C --dry      # 只看会写什么

只写两处输入：`rows` 与判读的 `evidence` / `claims`。同一 (卡, 字段, 跨度)
已存在证据行时跳过，可反复执行。

档位与判读的对应关系（不要在 C 档上用它——C 档的引文是占位）：

| 档 | stance | support_review | outcome |
|---|---|---|---|
| A（整值逐字命中 / 书目锚定） | supports | confirmed | supported |
| B（同义改写，人工核过） | supports | confirmed | supported |
| 人工降档（值只被部分覆盖） | partially_supports | confirmed | partial |

草稿 JSON 里若某条自带 `stance` / `support_review` / `outcome`，以它为准——
人工逐条复核时改这三个字段即可，不必改脚本。
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
EV_IN = ROOT / "step6" / "inputs" / "evidence.json"
RV_IN = ROOT / "step6" / "inputs" / "reviews.json"

METHOD = "quote_verbatim+semantic_reading"
# 落界字段：值由两半组成——「本卡是 X」+「不是 Y（另建卡）」。原文只会说 X 是什么，
# 不会说「这不是 Y」；排他部分是分卡裁定。硬判 supports 会把建卡决定伪装成原文断言，
# 所以按部分支持记，note 里点明哪一半来自原文、哪一半是裁定。
BOUNDARY_FIELDS = {"boundary_note", "instance_boundary", "bibliographic_boundary",
                   "scope_note"}
BOUNDARY_NOTE = "原文此句界定该对象的身份／范围；值中的排他部分（「不是 Y，另建卡」）是本库分卡裁定，原文不作此断言"
# 人工核验结论放在这里，重跑 draft_evidence.py 不会丢：
# {"card/field": {"stance": ..., "support_review": ..., "outcome": ..., "note": ...}}
OVERRIDES = ROOT / "reports" / "drafts" / "overrides.json"

NOTE = {
    "A": "引文逐字含该值",
    "B": "引文为同义改写，语义等价",
    "partial": "引文覆盖该值的一部分，其余为上下文推出",
}


def s1(span: str) -> str:
    """统一写成 S1 §节 ¶n，与现有 5496 行同形。"""
    sp = span.strip()
    return sp if sp.startswith("S1 ") else "S1 " + sp


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--drafts", default="", help="默认取 reports/drafts/ 下最新")
    ap.add_argument("--grades", default="A", help="逗号分隔：A,B,C")
    ap.add_argument("--cards", default="", help="逗号分隔 slug；留空表示全部")
    ap.add_argument("--fields", default="", help="逗号分隔字段；留空表示全部")
    ap.add_argument("--dry", action="store_true")
    ap.add_argument("--replace", action="store_true",
                    help="同 (卡, 字段) 已有证据行时先删掉再写——用于改跨度重挑引文")
    ap.add_argument("--partial", default="",
                    help="逗号分隔的 card/field，标为部分支持（引文只覆盖值的一部分）")
    args = ap.parse_args()

    cand = sorted((ROOT / "reports" / "drafts").glob("*-drafts-*.json"))
    path = Path(args.drafts) if args.drafts else (cand[-1] if cand else None)
    if not path or not path.exists():
        print("找不到草稿 JSON；先跑 step6/checks/draft_evidence.py")
        return 1

    data = json.loads(path.read_text(encoding="utf-8"))
    overrides = (json.loads(OVERRIDES.read_text(encoding="utf-8"))
                 if OVERRIDES.exists() else {})
    for i in data["items"]:
        ov = overrides.get(f"{i['card']}/{i['field']}")
        if ov:
            i.update(ov)
    grades = {g.strip().upper() for g in args.grades.split(",") if g.strip()}
    cards = {c.strip() for c in args.cards.split(",") if c.strip()}
    fields = {f.strip() for f in args.fields.split(",") if f.strip()}
    pick = [i for i in data["items"]
            if i["grade"] in grades and (not cards or i["card"] in cards)
            and (not fields or i["field"] in fields)
            and i["quote"] and i["verbatim"]]
    if not pick:
        print("没有符合条件的草稿")
        return 1

    ev = json.loads(EV_IN.read_text(encoding="utf-8"))
    rv = json.loads(RV_IN.read_text(encoding="utf-8"))
    have = {(r["card"], r["field"], s1(r["span"])) for r in ev["rows"]}
    ev_keys = {(r["card"], r["field"], s1(r["span"])) for r in rv["evidence"]}
    cl_keys = {(r["card"], r["field"]) for r in rv["claims"]}

    added_ev, added_rv, added_cl, skipped = 0, 0, 0, 0
    partial = {p.strip() for p in args.partial.split(",") if p.strip()}
    for i in pick:
        span = s1(i["span"])
        key = (i["card"], i["field"], span)
        if f"{i['card']}/{i['field']}" in partial:
            i.setdefault("stance", "partially_supports")
            i.setdefault("support_review", "confirmed")
            i.setdefault("outcome", "partial")
            i.setdefault("note", "引文覆盖值的主要断言之一；值的其余并列项在同一跨度内另句给出")
        if args.replace:
            for r in [r for r in ev["rows"]
                      if r["card"] == i["card"] and r["field"] == i["field"]]:
                ev["rows"].remove(r)
                old = s1(r["span"])
                rv["evidence"] = [e for e in rv["evidence"]
                                  if not (e["card"] == i["card"]
                                          and e["field"] == i["field"]
                                          and s1(e["span"]) == old)]
                have.discard((r["card"], r["field"], old))
                ev_keys.discard((r["card"], r["field"], old))
            rv["claims"] = [c for c in rv["claims"]
                            if not (c["card"] == i["card"] and c["field"] == i["field"])]
            cl_keys.discard((i["card"], i["field"]))
        if key in have:
            skipped += 1
            continue
        stance = i.get("stance") or ("partially_supports"
                                     if i["field"] in BOUNDARY_FIELDS else "supports")
        support = i.get("support_review") or "confirmed"
        outcome = i.get("outcome") or ("partial"
                                       if i["field"] in BOUNDARY_FIELDS else "supported")
        kind = "A" if i["grade"] in {"A"} else ("B" if i["grade"] == "B" else "partial")
        if stance == "partially_supports":
            outcome = i.get("outcome") or "partial"
        note = i.get("note") or (
            BOUNDARY_NOTE if i["field"] in BOUNDARY_FIELDS
            else f"{NOTE.get(kind, '')}（{i['span']}）")

        ev["rows"].append({"card": i["card"], "field": i["field"],
                           "span": span, "quote": i["quote"], "scope": i["scope"]})
        have.add(key)
        added_ev += 1

        if key not in ev_keys:
            rv["evidence"].append({
                "card": i["card"], "field": i["field"], "claim": i["value"],
                "span": span, "stance": stance, "support_review": support,
                "reviewed": True, "method": METHOD, "note": note,
            })
            ev_keys.add(key)
            added_rv += 1

        if (i["card"], i["field"]) not in cl_keys:
            rv["claims"].append({
                "card": i["card"], "field": i["field"], "claim": i["value"],
                "outcome": outcome,
                "source_reviews": [{"source_id": "ch02",
                                    "verdict": "supported" if outcome == "supported" else outcome,
                                    "reason": "逐字直述" if kind == "A" else "同义改写，语义等价"}],
                "reason": "单源直接陈述，逐字可回查" if kind == "A" else "同源改写，语义未变",
            })
            cl_keys.add((i["card"], i["field"]))
            added_cl += 1

    print(f"选中 {len(pick)} 条；新增证据行 {added_ev}，判读 {added_rv}＋陈述判读 {added_cl}；"
          f"已有跳过 {skipped}")
    if args.dry:
        for i in pick[:12]:
            print(f"  [干跑] {i['card']}/{i['field']} @ {s1(i['span'])}")
        print("（--dry 未写盘）")
        return 0

    EV_IN.write_text(json.dumps(ev, ensure_ascii=False, indent=2) + "\n",
                     encoding="utf-8", newline="\n")
    RV_IN.write_text(json.dumps(rv, ensure_ascii=False, indent=2) + "\n",
                     encoding="utf-8", newline="\n")
    print(f"已写 {EV_IN.relative_to(ROOT)} 与 {RV_IN.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
