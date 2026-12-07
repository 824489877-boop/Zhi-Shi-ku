#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""列出证据层欠账（E10 有值无证据行），按卡聚合，并带上卡内已记的跨度。

    python step6/checks/list_backlog.py                 # 写 reports/ 下 md + csv
    python step6/checks/list_backlog.py --stdout        # 只打印汇总

判定与 validate_evidence.py 的 E10 一致：claim 是 fact 型、值不是
未核/未载/不适用、且该 (卡, 字段) 没有证据行。跨度取自卡片「知识主体」表
第三列，方便直接回原文取逐字引文。本脚本只读，不改任何产物。
"""

from __future__ import annotations

import argparse
import collections
import csv
import json
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "step6"))

import evidence as EV  # noqa: E402

UNKNOWN = ("未核", "未载", "不适用")
RE_ROW = re.compile(r"^\|\s*`([a-z0-9_]+)`\s*\|(.*?)\|(.*?)\|\s*$")
SCHEMA = ROOT / "step2" / "build" / "22-instance.schema.json"


def levels() -> dict[tuple[str, str], str]:
    """(类型, 字段) → core / conditional / optional，用来区分硬缺口与软缺口。"""
    if not SCHEMA.exists():
        return {}
    types = json.loads(SCHEMA.read_text(encoding="utf-8")).get("types", {})
    out: dict[tuple[str, str], str] = {}
    for tname, t in types.items():
        for group in t.get("content_groups", []):
            for f in group.get("fields", []):
                out[(tname, f["id"])] = f.get("level", "")
    return out



def spans_of(path: Path) -> dict[str, str]:
    """卡内「知识主体」表：字段 → 证据列跨度写法。"""
    if not path.exists():
        return {}
    out: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        m = RE_ROW.match(line)
        if not m:
            continue
        field, _value, ev = m.group(1), m.group(2).strip(), m.group(3).strip()
        out.setdefault(field, ev)
    return out


def collect() -> list[dict]:
    ctx = EV.compute(strict=False)
    ev_rows = ctx["ev_rows"]
    cards = ctx["cards"]
    lvl = levels()
    have = {(e["slug"], e["field"]) for e in ev_rows}
    rows: list[dict] = []
    for slug, claims in ctx["claims_by_slug"].items():
        path = ROOT / cards[slug]["path"]
        spans = spans_of(path)
        for c in claims:
            if c["kind"] != "fact":
                continue
            if c["value"].strip() in UNKNOWN:
                continue
            if (slug, c["field"]) in have:
                continue
            rows.append({
                "slug": slug,
                "field": c["field"],
                "level": lvl.get((cards[slug]["type"], c["field"]), ""),
                "value": c["value"].replace("\n", " ").strip(),
                "span": spans.get(c["field"], ""),
                "doc_id": cards[slug]["doc_id"],
                "title": cards[slug]["title"],
                "type": cards[slug]["type"],
                "path": cards[slug]["path"],
            })
    rank = {"core": 0, "conditional": 1, "optional": 2}
    rows.sort(key=lambda r: (rank.get(r["level"], 3), r["doc_id"], r["slug"], r["field"]))
    return rows


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--stdout", action="store_true")
    args = ap.parse_args()

    rows = collect()
    by_card: dict[str, list[dict]] = collections.OrderedDict()
    for r in rows:
        by_card.setdefault(r["slug"], []).append(r)
    by_doc = collections.Counter(r["doc_id"] for r in rows)
    by_field = collections.Counter(r["field"] for r in rows)
    by_level = collections.Counter(r["level"] for r in rows)

    print(f"E10 欠账 {len(rows)} 条，涉及 {len(by_card)} 张卡，章节分布 {dict(by_doc)}")
    print(f"字段级别：{dict(by_level)}（core 才卡住 source_backed）")
    print("字段频次 top10：" + "，".join(f"{k} {v}" for k, v in by_field.most_common(10)))
    if args.stdout:
        for slug, items in by_card.items():
            fields = "、".join(i["field"] for i in items)
            print(f"  {items[0]['doc_id']} {slug}（{len(items)}）{fields}")
        return 0

    out_dir = ROOT / "reports"
    out_dir.mkdir(parents=True, exist_ok=True)
    stamp = date.today().strftime("%Y%m%d")

    csv_path = out_dir / f"backlog-{stamp}.csv"
    with csv_path.open("w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["序号", "章", "卡 slug", "标题", "类型", "待补字段", "级别",
                    "卡内已记跨度", "当前值", "卡文件", "状态"])
        for i, r in enumerate(rows, 1):
            w.writerow([i, r["doc_id"], r["slug"], r["title"], r["type"],
                        r["field"], r["level"], r["span"], r["value"], r["path"], "待补"])

    md = [f"# 证据层欠账清单（{date.today().isoformat()}）", ""]
    md += [f"- E10「有值无证据行」：**{len(rows)} 条**，涉及 **{len(by_card)} 张卡**，"
           f"全部集中在 {dict(by_doc)}。", "",
           f"- 按字段级别：**core {by_level.get('core', 0)} 条**（卡住 `source_backed`）、"
           f"conditional {by_level.get('conditional', 0)} 条、"
           f"optional {by_level.get('optional', 0)} 条。先把 core 补完，状态就能转正；"
           "conditional/optional 补不补只影响这两类提示是否消失。", "",
           "- 另 1 条实例层提示：`publications/kaogongji.md` 的 `role: subject` "
           "与 `type: publication` 非常见搭配（常见应为 work / concept / term）。", ""]
    md += ["## 字段频次", "", "| 字段 | 条数 | core 条数 |", "|---|---:|---:|"]
    core_by_field = collections.Counter(r["field"] for r in rows if r["level"] == "core")
    for k, v in by_field.most_common():
        md.append(f"| `{k}` | {v} | {core_by_field.get(k, 0)} |")
    md += ["", "## 逐卡清单", "",
           "按 core 条数降序。跨度列取自卡内「知识主体」表，可直接回 "
           "`step3/source/chapter-02.md` 取逐字引文。", ""]
    ordered = sorted(by_card.items(),
                     key=lambda kv: (-sum(1 for r in kv[1] if r["level"] == "core"), -len(kv[1])))
    for n, (slug, items) in enumerate(ordered, 1):
        head = items[0]
        ncore = sum(1 for r in items if r["level"] == "core")
        md += [f"### {n}. {head['title']}（`{slug}`，{head['doc_id']}，"
               f"{len(items)} 条／core {ncore}）", "",
               f"卡文件：`{head['path']}`", "",
               "| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |", "|---:|---|---|---|---|"]
        for i, r in enumerate(items, 1):
            val = r["value"] if len(r["value"]) <= 40 else r["value"][:40] + "…"
            md.append(f"| {i} | `{r['field']}` | {r['level'] or '—'} | "
                      f"{r['span'] or '（表内未记）'} | {val} |")
        md.append("")
    md += ["## 补齐方法（每张卡两条记录）", "",
           "**一、证据行** —— `step6/inputs/evidence.json` 的 `rows` 数组：", "",
           "```json",
           '{"card": "mesopotamia", "field": "modern_name",',
           ' "span": "S1 §美索不达米亚 ¶2",',
           ' "quote": "（该跨度内逐字引文，须含支撑该值的那句）",',
           ' "scope": "entity_identity_only"}',
           "```", "",
           "`scope` 取值：命名/身份用 `entity_identity_only`；年代、数量等基本事实用 "
           "`basic_fact`；出版信息用 `bibliographic_fact`；原文断言用 `source_claim`；"
           "解释性判断用 `interpretive_claim`。", "",
           "**二、判读快照** —— `step6/inputs/reviews.json`，两处都要写：", "",
           "```json",
           '// evidence 数组：一条引文一条',
           '{"card": "mesopotamia", "field": "modern_name",',
           ' "claim": "（该字段当前值，逐字）", "span": "S1 §美索不达米亚 ¶2",',
           ' "stance": "supports", "support_review": "confirmed", "reviewed": true,',
           ' "method": "quote_verbatim+semantic_reading", "note": "（为何这条引文支持该值）"}',
           "",
           '// claims 数组：一个字段一条',
           '{"card": "mesopotamia", "field": "modern_name",',
           ' "claim": "（同上值快照）", "outcome": "supported",',
           ' "source_reviews": [{"source_id": "ch02", "verdict": "supported",',
           '                     "reason": "（逐字直述/可直接推出）"}],',
           ' "reason": "单源直接陈述，逐字可回查"}',
           "```", "",
           "`claim` 必须与卡片字段值**一字不差**，否则 E13 判为失效（改了卡值就要同步改快照）。", "",
           "**三、重算与自检**（补完一张或一批后跑）：", "",
           "```bash",
           "python step6/evidence.py && python step6/status.py --fix",
           "python step6/checks/validate_evidence.py   # 看剩余 E10 条数",
           "python step6/checks/list_backlog.py        # 重新生成这份清单，确认已划掉",
           "```", "",
           "卡内 core 字段全部有证据后，该卡由 `unverified` 转 `source_backed`；"
           "最后再跑一遍 `python rebuild.py` 让索引、关系与三张图跟上。", "",
           "> 提示：这些卡的「知识主体」表里已经写着跨度，补证据主要是回原文取逐字引文，"
           "不需要重新判断对象边界。",
           "",
           "## 示例：美索不达米亚 / `modern_name`（已用 span 解析器验过逐字可回查）",
           "",
           "卡内值：`美索不达米亚，位于底格里斯河和幼发拉底河附近`；跨度 `S1 §美索不达米亚 ¶2`；"
           "该段首句即支撑句。", "",
           "```json",
           '// step6/inputs/evidence.json → rows',
           '{"card": "mesopotamia", "field": "modern_name",',
           ' "span": "S1 §美索不达米亚 ¶2",',
           ' "quote": "归于“文明”概念下的生活方式首次出现于底格里斯河和幼发拉底河附近的美索不达米亚，'
           '即现今叙利亚和土耳其的一部分以及伊拉克的大部分地区。",',
           ' "scope": "entity_identity_only"}',
           "",
           '// step6/inputs/reviews.json → evidence',
           '{"card": "mesopotamia", "field": "modern_name",',
           ' "claim": "美索不达米亚，位于底格里斯河和幼发拉底河附近",',
           ' "span": "S1 §美索不达米亚 ¶2", "stance": "supports",',
           ' "support_review": "confirmed", "reviewed": true,',
           ' "method": "quote_verbatim+semantic_reading",',
           ' "note": "¶2 首句直接给出区域名与两条河的位置关系"}',
           "",
           '// step6/inputs/reviews.json → claims',
           '{"card": "mesopotamia", "field": "modern_name",',
           ' "claim": "美索不达米亚，位于底格里斯河和幼发拉底河附近",',
           ' "outcome": "supported",',
           ' "source_reviews": [{"source_id": "ch02", "verdict": "supported",',
           '                     "reason": "逐字直述"}],',
           ' "reason": "单源直接陈述，逐字可回查"}',
           "```", "",
           "注意 `claims` 的 `claim` 是**值快照**，必须与卡内值一字不差；`quote` 是原文，"
           "可以与值写法不同（这里值压缩成了「位于…附近」）。",
           ""]
    md_path = out_dir / f"backlog-{stamp}.md"
    md_path.write_text("\n".join(md), encoding="utf-8", newline="\n")
    print(f"已写 {md_path.relative_to(ROOT)} 与 {csv_path.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
