#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""按关系图诊断补反向边（一次性数据修复，可重复执行）。

    python step6/checks/add_inverse_edges.py --dry    # 只看会写什么
    python step6/checks/add_inverse_edges.py         # 写回卡片

只读 runtime/build/72-graph.json 与 index 现网边，写 step3/build 下的卡片本体。
同一 (谓词, 对端) 已存在时跳过，可反复跑。
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import index as IX  # noqa: E402

PAIRING = ROOT / "runtime" / "build" / "72-graph.json"
CARDS = ROOT / "step6" / "inputs" / "evidence.json"

GROUP = {
    "term": "与术语", "work": "与作品", "person": "与人物", "place": "与地点",
    "institution": "与机构", "publication": "与出版物", "taxon": "与分类单元",
    "procedure": "与技术", "material": "与材料", "concept": "与概念",
    "group": "与群体", "movement": "与设计史的关系", "event": "与设计史的关系",
}
# 原先排除的 5 条已逐条处理：3 条谓词用错（located_at→created_by、
# visualized_in→illustrated_by、occurred_at→located_at）已在卡片上改正；
# part_of 的「亚种群」按域内层属关系保留；philon 的作者两说在关系判读里标 disputed。
# 因此这里不再排除任何边；脚本靠 (谓词, 端点) 去重，可反复执行。
EXCLUDE: set[tuple[str, str]] = set()
RE_SPAN = re.compile(r"\[(S1 [^\]]+)\]\s*$")
RE_ROW = IX.RE_ROW
RE_LINK = IX.RE_LINK
RE_MDLINK = IX.RE_MDLINK


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()

    graph = json.loads(PAIRING.read_text(encoding="utf-8"))
    cards = json.loads(CARDS.read_text(encoding="utf-8"))["cards"]
    by = {c["ku_id"]: c for c in cards}
    idx, _ = IX.build()
    notes = {(e["from"], e["predicate"], e.get("to_ku") or e["to"]): e.get("note", "")
             for e in idx["edges"]}

    plan: dict[Path, list[tuple[str, str]]] = {}
    skipped = 0
    for p in graph["pairing"]:
        if p["status"] != "missing":
            continue
        f = p["from"].replace("units/", "").replace(".md", "")
        inv = p.get("inverse")
        if not inv or (f, p["predicate"]) in EXCLUDE:
            skipped += 1
            continue
        t = (p.get("to") or "").replace("units/", "").replace(".md", "")
        fc = by.get("units/" + f) or by.get(f)
        tc = by.get("units/" + t) or by.get(t)
        if not fc or not tc:
            skipped += 1
            continue
        note = notes.get((p["from"], p["predicate"], t), "")
        m = RE_SPAN.search(note)
        span = m.group(1) if m else ""
        reason = RE_SPAN.sub("", note).strip().replace("|", "／")
        name = fc["title"].split("（")[0].strip()
        line = "| `%s` | %s（`%s.md`） | %s（反向补边）%s |" % (
            inv, name, f, reason, (" [%s]" % span) if span else "")
        plan.setdefault(ROOT / tc["path"], []).append((inv, line))

    written = 0
    for path, adds in sorted(plan.items()):
        text = path.read_text(encoding="utf-8")
        lines = text.splitlines()
        keeps = []
        pending = []
        for inv, line in adds:
            # 已存在同谓词同端点则跳过
            dup = False
            for ln in lines:
                m = RE_ROW.match(ln)
                if not m or m.group(1).strip() != inv:
                    continue
                links = RE_LINK.findall(m.group(2)) or RE_MDLINK.findall(m.group(2))
                if any(f.replace("/", "-") in x for x in links):
                    dup = True
                    break
            if dup:
                skipped += 1
            else:
                pending.append((inv, line))
        if not pending:
            continue
        # 定位关系节
        try:
            s = next(i for i, ln in enumerate(lines) if ln.strip() == "## 关系")
        except StopIteration:
            print("跳过（无关系节）：", path)
            continue
        e = next((i for i in range(s + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
        typ = next((c["type"] for c in cards if (ROOT / c["path"]) == path), "")
        grp = "**%s**" % GROUP.get(typ, "与术语")
        try:
            gi = next(i for i in range(s, e) if lines[i].strip() == grp)
            hi = next(i for i in range(gi, e) if lines[i].strip() == "|---|---|---|")
            at = hi + 1
            block = [ln for _, ln in pending]
        except StopIteration:
            at = e
            block = ["", grp, "", "| 方向与关系 | 关联知识元 | 语境与证据 |",
                     "|---|---|---|"] + [ln for _, ln in pending]
        if a.dry:
            print("[干跑] %s：+%d 行 @ %s" % (path.relative_to(ROOT), len(pending), grp))
            for _, ln in pending:
                print("   ", ln[:150])
            continue
        lines[at:at] = block
        path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
        written += len(pending)
        print("已写 %s：+%d 行" % (path.relative_to(ROOT), len(pending)))
    print("合计写入 %d 行；跳过 %d 条" % (0 if a.dry else written, skipped))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
