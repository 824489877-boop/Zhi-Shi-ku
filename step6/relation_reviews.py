#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""关系判读生成器：把卡片关系行的人工判读收成一张可回查的账。

输入（唯一可手改处）：
    step6/inputs/relation_reviews.json   每条边的 verdict／跨度／理由
                                         --init 时从卡片关系行初始化，之后人工维护

输出（生成物，不手改）：
    step6/build/relations/64-relation-reviews.md

用法：
    python step6/relation_reviews.py --init   # 首次：按 index 现网边生成台账
    python step6/relation_reviews.py          # 生成报表
    python step6/relation_reviews.py --check  # 与磁盘逐字节比对
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PKG = ROOT.parent
sys.path.insert(0, str(PKG))
sys.path.insert(0, str(ROOT))

from span import Source                      # noqa: E402

IN = ROOT / "inputs" / "relation_reviews.json"
OUT = ROOT / "build" / "relations" / "64-relation-reviews.md"
RE_SPAN = re.compile(r"\[(S1 [^\]]+)\]\s*$")
VERDICTS = ("supported", "partially_supported", "disputed", "unverifiable")


def edges() -> list[dict]:
    import index as IX
    idx, _ = IX.build()
    return idx["edges"]


def edge_key(e: dict) -> tuple[str, str, str]:
    return (e["from"], e["predicate"], e.get("to_ku") or e["to"])


def init() -> int:
    import index as IX
    idx, _ = IX.build()
    docs = {c["ku_id"]: c.get("doc_id", "") for c in idx["cards"]}
    # 增量：已有条目原样保留（人工改过的 verdict／note 不被覆盖），只补新边
    data = json.loads(IN.read_text(encoding="utf-8")) if IN.exists() else {"reviews": []}
    rows = data.get("reviews", [])
    have = {(r.get("from"), r.get("predicate"), r.get("to")) for r in rows}
    added = 0
    for e in edges():
        f, p, t = edge_key(e)
        if (f, p, t) in have:
            continue
        m = RE_SPAN.search(e.get("note", ""))
        span = m.group(1) if m else ""
        reason = RE_SPAN.sub("", e.get("note", "")).strip()
        rows.append({"from": f, "predicate": p, "to": t,
                     "doc_id": docs.get(f, ""), "span": span,
                     "verdict": "supported", "note": reason})
        have.add((f, p, t))
        added += 1
    data["note"] = ("关系判读台账：每条边一条。--init 从卡内关系行取跨度与理由，"
                    "之后人工维护；verdict 受控 supported／partially_supported／disputed／unverifiable。")
    data["reviews"] = rows
    IN.parent.mkdir(parents=True, exist_ok=True)
    IN.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n",
                  encoding="utf-8", newline="\n")
    print(f"已写 {IN.relative_to(PKG)}：共 {len(rows)} 条（新增 {added}）")
    return 0


def build() -> str:
    data = json.loads(IN.read_text(encoding="utf-8"))
    reviews = data["reviews"]
    cache: dict[str, Source] = {}

    def src_of(r: dict):
        doc = r.get("doc_id") or "ch01"
        if doc not in cache:
            cache[doc] = Source(PKG / "step3" / "source" / f"{doc}.md")
        return cache[doc]

    L = ["# 关系判读账", "",
         "生成物：改 `step6/inputs/relation_reviews.json` 后重跑 "
         "`python step6/relation_reviews.py`。",
         "",
         "图上的边原先只说明「某张卡的 `## 关系` 表写了这行」。这里给每条边补一条人工判读："
         "落点跨度、结论与理由。跨度可回原文，判读不再靠虚线本身。",
         "",
         "## 规模", "", "| 项 | 数 |", "|---|---|",
         f"| 边 | {len(reviews)} |",
         f"| 有跨度 | {sum(1 for r in reviews if r['span'])} |",
         f"| 判读结论 | " + "、".join(
             f"{v} {sum(1 for r in reviews if r['verdict'] == v)}" for v in VERDICTS
             if any(r["verdict"] == v for r in reviews)) + " |",
         "", "## 逐边判读", "",
         "| 从 | 谓词 | 到 | verdict | 跨度 | 可回查 | 理由 |",
         "|---|---|---|---|---|---|---|"]
    for r in reviews:
        sp = (r["span"] or "").strip()
        try:
            src_of(r).resolve(sp[3:] if sp.startswith("S1 ") else sp)
            back = "是"
        except Exception:
            back = "**否**"
        L.append("| `%s` | `%s` | `%s` | %s | %s | %s | %s |" % (
            r["from"].replace("units/", ""), r["predicate"],
            r["to"].replace("units/", ""), r["verdict"],
            sp or "—", back, (r["note"] or "—").replace("|", "／")))
    L += ["", "## 判据", "",
          "- `supported`：卡内关系行给出的跨度足以支持这条边。",
          "- `partially_supported`：跨度只覆盖关系的一部分（如只给身份未给时间）。",
          "- `disputed`：原文有相反陈述，边保留但标记为有争议。",
          "- `unverifiable`：跨度无法回查或原文未给出，边仅作待建占位。", ""]
    return "\n".join(L)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--init", action="store_true", help="从现网卡片关系行初始化台账")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    if a.init:
        return init()
    text = build()
    if a.check:
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != text:
            print(f"漂移：{OUT.relative_to(PKG)} 与重算结果不一致，重跑 python step6/relation_reviews.py")
            return 1
        print("一致性检查通过：关系判读账与输入一致。")
        return 0
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(text, encoding="utf-8", newline="\n")
    print(f"写出 {OUT.relative_to(PKG)}  {len(text)} 字符")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
