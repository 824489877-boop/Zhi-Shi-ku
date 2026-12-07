#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""关系判读门禁：R1–R4。

    python step6/checks/validate_relations.py

R1 台账与现网边一一对应（无遗漏、无多余）
R2 verdict 受控，理由非空
R3 每条判读的跨度可按 doc_id 回原文
R4 判读的 doc_id 与边来源卡的 doc_id 一致

错误非零退出；提示只报不挡。
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PKG = ROOT.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(PKG))

from span import Source       # noqa: E402

IN = ROOT / "inputs" / "relation_reviews.json"
VERDICTS = ("supported", "partially_supported", "disputed", "unverifiable")


def main() -> int:
    errors: list[str] = []
    warns: list[str] = []
    if not IN.exists():
        print(f"错误 1｜提示 0｜缺台账：{IN.relative_to(PKG)}；先跑 python step6/relation_reviews.py --init")
        return 1

    data = json.loads(IN.read_text(encoding="utf-8"))
    reviews = data.get("reviews", [])
    import index as IX
    idx, _ = IX.build()
    edges = idx["edges"]
    docs = {c["ku_id"]: c.get("doc_id", "") for c in idx["cards"]}

    def ekey(e: dict) -> tuple[str, str, str]:
        return (e["from"], e["predicate"], e.get("to_ku") or e["to"])

    ekeys = {ekey(e) for e in edges}
    rkeys = {(r.get("from"), r.get("predicate"), r.get("to")) for r in reviews}
    for k in sorted(ekeys - rkeys):
        errors.append(f"[R1] 边未被判读：{k}")
    for k in sorted(rkeys - ekeys):
        errors.append(f"[R1] 判读指向不存在的边：{k}")

    cache: dict[str, Source] = {}
    for r in reviews:
        key = (r.get("from"), r.get("predicate"), r.get("to"))
        if r.get("verdict") not in VERDICTS:
            errors.append(f"[R2] verdict 非受控值：{key} → {r.get('verdict')}")
        if not str(r.get("note") or "").strip():
            errors.append(f"[R2] 理由为空：{key}")
        doc = r.get("doc_id") or ""
        if doc and docs.get(r.get("from")) and doc != docs[r["from"]]:
            errors.append(f"[R4] doc_id 与卡不符：{key} 台账 {doc}／卡 {docs[r['from']]}")
        sp = (r.get("span") or "").strip()
        if not sp:
            errors.append(f"[R3] 无跨度：{key}")
            continue
        if doc not in cache:
            cache[doc] = Source(PKG / "step3" / "source" / f"chapter-{doc[2:]}.md")
        try:
            cache[doc].resolve(sp[3:] if sp.startswith("S1 ") else sp)
        except Exception as exc:
            errors.append(f"[R3] 跨度无法回查：{key} @ {sp}（{exc}）")
        if r.get("verdict") == "unverifiable":
            warns.append(f"{key}：标为不可核，边仍留在图上作占位")

    print(f"共 {len(edges)} 边｜{len(reviews)} 判读｜错误 {len(errors)}｜提示 {len(warns)}")
    for w in warns[:8]:
        print(f"   提示 {w}")
    for e in errors[:15]:
        print(f"   错误 {e}")
    if len(errors) > 15:
        print(f"   … 另有 {len(errors) - 15} 条")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
