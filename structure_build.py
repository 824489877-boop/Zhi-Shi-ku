#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""运行时第三件：发现层（KU → Topic → Theme → Dimension → Domain）。

五层里只有第一层是「事实」——KU 就是卡片。上面四层都是**归位**：
按 runtime/inputs/structure.json 的规则把卡分簇、把簇并题、再按分析维度切一刀。
规则是数据、脚本是机械，所以可以重算、可以审、可以回退；改规则即改结构。

脚本不发明内容，只做三件事：
    1. 归位：每张卡恰好进一个 Topic，每个 Topic 恰好进一个 Theme；
    2. 计量：每个（Theme × Dimension）组合有几张卡真的写了该维度的字段；
    3. 报空：哪个组合是 0，哪些字段没进任何维度，哪些簇只有一张卡。

归位不全不阻塞出图：某张卡的子类还没人为它写过规则时，它进 `unplaced`（未挂载），
产物照常生成，图里单列一条带——「不知道放哪」是一个需要被看见的状态，不是一个错误。
真正报错的只有规则本身写坏了：Theme 引用了不存在的 Topic、Dimension 引用了数据里没有的字段。
这两类是配置错，不是内容缺，算出来的是错答案，不能放行。

这条分界是刻意的：加一章新材料时，缺规则是常态（要人判断），配错规则是事故（要立刻停）。

    runtime/build/73-structure.json
    runtime/build/73-structure.md

用法：
    python structure_build.py            生成
    python structure_build.py --check    只比对
    python structure_build.py --topic 岩画  看某簇明细
"""

from __future__ import annotations

import argparse
import json
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "step6"))
import index as IX  # noqa: E402

INP = ROOT / "runtime" / "inputs" / "structure.json"
OUT = ROOT / "runtime" / "build"


def pad(s: str, n: int) -> str:
    """按显示宽度补空格：中文算两格，否则表格对不齐。"""
    w = sum(2 if unicodedata.east_asian_width(ch) in "WF" else 1 for ch in s)
    return s + " " * max(0, n - w)


def match(rule: dict, card: dict) -> bool:
    if rule.get("types") and card["type"] not in rule["types"]:
        return False
    if rule.get("sub_types") and card["sub_type"] not in rule["sub_types"]:
        return False
    if rule.get("tags_any") and not (set(rule["tags_any"]) & set(card["tags"])):
        return False
    # 旧章规则不该抢新章的卡：ch03 卡带 ch03 标签，用 tags_none 显式让开。
    if rule.get("tags_none") and (set(rule["tags_none"]) & set(card["tags"])):
        return False
    if rule.get("slugs") and card["slug"] not in rule["slugs"]:
        return False
    return True


def build():
    cfg = json.loads(INP.read_text(encoding="utf-8"))
    idx, _ = IX.build()
    cards = {c["slug"]: c for c in idx["cards"]}
    fields = idx["fields"]

    # ---------- 归位 ----------
    # 无处可去 = 进 unplaced，不进 topics，也不计入任何 Theme 的 n。
    # 这样「五层的计数对不上总量」这个差额本身成了信号：差多少就是多少张没归位。
    topic_of, unplaced, warns, errs = {}, [], [], []
    for c in idx["cards"]:
        hits = [t for t in cfg["topics"] if match(t["rule"], c)]
        if not hits:
            unplaced.append({"slug": c["slug"], "title": c.get("title") or c["slug"],
                             "type": c["type"], "sub_type": c["sub_type"],
                             "doc_id": c.get("doc_id"),
                             "reason": "没有 Topic 规则的（类型／子类／标签）组合命中"})
        else:
            topic_of[c["slug"]] = hits[0]["id"]
            if len(hits) > 1:
                warns.append("卡片命中多个 Topic（按先到先得归位）：%s → %s"
                             % (c["slug"], "、".join(h["id"] for h in hits)))
    theme_of = {}
    for th in cfg["themes"]:
        for tid in th["topics"]:
            if tid not in {t["id"] for t in cfg["topics"]}:
                errs.append("Theme 引用了不存在的 Topic：%s → %s" % (th["id"], tid))
            theme_of[tid] = th["id"]

    topics = []
    for t in cfg["topics"]:
        members = sorted(s for s, v in topic_of.items() if v == t["id"])
        if not members:
            # 空簇不是配置错（规则可能对、只是这一章没材料），但要报出来：
            # 它意味着图上会长出一个没有叶子的空框。
            warns.append("Topic 命中 0 张卡：%s %s" % (t["id"], t["zh"]))
        topics.append({"id": t["id"], "zh": t["zh"], "theme": theme_of.get(t["id"]),
                       "note": t.get("note"), "cards": members, "n": len(members),
                       "types": dict(sorted(Counter(cards[s]["type"] for s in members).items()))})

    themes = []
    for th in cfg["themes"]:
        mine = [t for t in topics if t["theme"] == th["id"]]
        if not mine:
            errs.append("Theme 命中 0 个 Topic：%s" % th["id"])
        themes.append({"id": th["id"], "zh": th["zh"], "note": th.get("note"),
                       "topics": [t["id"] for t in mine],
                       "cards": sorted(s for t in mine for s in t["cards"]),
                       "n": sum(t["n"] for t in mine)})

    # ---------- 维度 ----------
    known = set(fields)
    dims = []
    covered_fields = set()
    for d in cfg["dimensions"]:
        bad = [f for f in d["fields"] if f not in known]
        if bad:
            errs.append("维度引用了数据里不存在的字段：%s → %s" % (d["id"], "、".join(bad)))
        have = [f for f in d["fields"] if f in known]
        covered_fields |= set(have)
        n_cards = len({r["card"] for f in have for r in fields[f]})
        if not n_cards:
            warns.append("维度命中 0 张卡：%s %s" % (d["id"], d["zh"]))
        dims.append({"id": d["id"], "zh": d["zh"], "question": d.get("question"),
                     "fields": have, "cards": n_cards})

    # ---------- Theme × Dimension 矩阵 ----------
    matrix = {}
    for th in themes:
        row = {}
        for d in dims:
            hit = {r["card"] for f in d["fields"] for r in fields[f]} & set(th["cards"])
            row[d["id"]] = len(hit)
        matrix[th["id"]] = row

    topic_matrix = {}
    for t in topics:
        topic_matrix[t["id"]] = {
            d["id"]: len({r["card"] for f in d["fields"] for r in fields[f]} & set(t["cards"]))
            for d in dims}

    uncovered = sorted(known - covered_fields)

    # ---------- 章节 ----------
    # 图是叠加的（一章一图还是总图由调用方决定，这里只负责把来源算清楚）。
    # 章节名从 structure.json 的 domain.chapters 读，卡数从 doc_id 数——两边都要，
    # 因为「配了章但还没卡」和「有卡但没配章名」都得能被看见。
    declared = cfg["domain"].get("chapters") or []
    if not declared and cfg["domain"].get("chapter"):
        declared = [{"id": "*", "zh": cfg["domain"]["chapter"]}]
    by_doc = Counter(c.get("doc_id") or "*" for c in idx["cards"])
    chapters = []
    for ch in declared:
        ids = [k for k in by_doc if k == ch["id"] or ch["id"] == "*"]
        chapters.append({"id": ch["id"], "zh": ch["zh"], "declared": True,
                         "n": sum(by_doc[k] for k in ids),
                         "docs": sorted(ids)})
    known_ids = {c["id"] for c in chapters}
    for doc_id, n in sorted(by_doc.items()):
        if doc_id not in known_ids:
            chapters.append({"id": doc_id, "zh": doc_id + "（未配章名）", "declared": False,
                             "n": n, "docs": [doc_id]})
            warns.append("卡片 doc_id 未在 structure.json 的 domain.chapters 里登记：%s（%d 张）"
                         % (doc_id, n))

    stat = {"ku": len(cards), "placed": len(topic_of), "unplaced": len(unplaced),
            "topics": len(topics), "themes": len(themes), "dimensions": len(dims),
            "topics_single": [t["id"] for t in topics if t["n"] == 1],
            "uncovered_fields": len(uncovered)}

    if errs:
        for e in errs:
            print("  ! " + e)
        raise SystemExit("发现层规则写错了，未生成产物（规则见 runtime/inputs/structure.json）。")
    for w in warns:
        print("  · " + w)

    doc = {"note": "生成物：改卡片或 runtime/inputs/structure.json 后重跑 `python structure_build.py`。"
                   "除 KU 外，其余四层都是归位结果，不是源内断言。",
           "domain": cfg["domain"], "stats": stat, "chapters": chapters,
           "domain_label": "%s · %s" % (cfg["domain"]["zh"], chapter_label({"chapters": chapters})),
           "themes": themes, "topics": topics, "dimensions": dims,
           "matrix": matrix, "topic_matrix": topic_matrix,
           "unplaced": sorted(unplaced, key=lambda x: (x["type"], x["sub_type"] or "", x["slug"])),
           "warnings": warns,
           "uncovered_fields": uncovered}
    return doc, render_md(doc)


def chapter_label(d: dict) -> str:
    """标题上只写已声明的章：混进「（未配章名）」会让标题变成一条报错信息。

    未配名的章不藏，它进 md 的章节表并记 warning，但那属于要修的事，不属于标题。
    """
    chs = [c for c in (d.get("chapters") or []) if c.get("declared", True)]
    if chs:
        return "、".join(c["zh"] for c in chs)
    return (d.get("domain") or {}).get("chapter") or ""


def render_md(d: dict) -> str:
    s, dom = d["stats"], d["domain"]
    chs, unp = d.get("chapters") or [], d.get("unplaced") or []
    L = ["# 73 发现层：KU → Topic → Theme → Dimension → Domain\n",
         "生成物：改卡片或 `runtime/inputs/structure.json` 后重跑 `python structure_build.py`。\n",
         "这一层只做归位与计量。**KU 是事实（卡片本身），上面四层是规则算出来的分组**，"
         "规则写在 `structure.json` 里，改规则即改结构。任何一条都不该被当成源内断言引用。\n"]

    L.append("## 五层\n")
    L.append("| 层 | 单位 | 数 | 说明 |\n|---|---|---|---|")
    L.append("| L1 KU | 卡片 | %d | 知识元，事实层 |" % s["ku"])
    L.append("| L2 Topic | 同质对象簇 | %d | 按对象类型与子类归位，每卡恰好一簇 |" % s["topics"])
    L.append("| L3 Theme | 研究面向 | %d | 若干 Topic 的上位并合 |" % s["themes"])
    L.append("| L4 Dimension | 分析维度 | %d | 跨主题横切：形态／材料／技术／功能／时间／语境／意义 |" % s["dimensions"])
    L.append("| L5 Domain | 域 | 1 | %s · %s |" % (dom["zh"], chapter_label(d)))
    L.append("")
    if s["unplaced"]:
        L.append("归位率 %d/%d：**%d 张卡尚未挂载到任何 Topic**，不参与上三层计数（明细见文末）。\n"
                 % (s["placed"], s["ku"], s["unplaced"]))
    else:
        L.append("归位率 %d/%d：全部已挂载。\n" % (s["placed"], s["ku"]))

    L.append("## 域\n")
    L.append("> %s\n" % dom["question"])

    L.append("## 章节\n")
    L.append("图是叠加的：各章的卡进同一张图，按 `doc_id` 分开计数。章多了以后，"
             "「哪几张卡来自哪一章」只看这一节，不靠记忆。\n")
    L.append("| 章节 | doc_id | 卡 |\n|---|---|---|")
    for c in chs:
        mark = "" if c.get("declared", True) else " **（未配章名，去 structure.json 补）**"
        L.append("| %s%s | `%s` | %d |" % (c["zh"], mark, c["id"], c["n"]))
    L.append("| **合计** | | %d |" % s["ku"])
    L.append("")

    L.append("## 树\n")
    L.append("```")
    L.append("%s · %s（%d KU，其中 %d 未挂载）"
             % (dom["zh"], chapter_label(d), s["ku"], s["unplaced"]))
    for i, th in enumerate(d["themes"]):
        last_th = i == len(d["themes"]) - 1
        L.append("%s %s %s（%d）" % ("└─" if last_th else "├─", th["id"], th["zh"], th["n"]))
        mine = [t for t in d["topics"] if t["theme"] == th["id"]]
        for j, t in enumerate(mine):
            last_t = j == len(mine) - 1
            pre = "   " if last_th else "│  "
            L.append("%s%s %s %s（%d）：%s" % (pre, "└─" if last_t else "├─", t["id"], t["zh"],
                                              t["n"], "、".join(t["cards"])))
    L.append("```")
    L.append("")

    L.append("## 维度覆盖（Theme × Dimension）\n")
    L.append("单元格是「该主题下写过此维度至少一个字段的卡数／该主题卡数」。"
             "`—` 是零覆盖：那一面在这一题里完全没有材料。\n")
    head = "| Theme | " + " | ".join("%s" % x["zh"] for x in d["dimensions"]) + " |"
    L.append(head)
    L.append("|" + "---|" * (len(d["dimensions"]) + 1))
    for th in d["themes"]:
        row = d["matrix"][th["id"]]
        cells = []
        for x in d["dimensions"]:
            n = row[x["id"]]
            cells.append("—" if n == 0 else "%d/%d" % (n, th["n"]))
        L.append("| %s（%d） | %s |" % (th["zh"], th["n"], " | ".join(cells)))
    L.append("| **全库** | %s |" % " | ".join("%d/%d" % (x["cards"], s["ku"]) for x in d["dimensions"]))
    L.append("")

    L.append("## 空在哪\n")
    total_zero = 0
    for x in d["dimensions"]:
        gaps = [th["zh"] for th in d["themes"] if d["matrix"][th["id"]][x["id"]] == 0]
        total_zero += len(gaps)
        thin = "薄" if x["cards"] * 2 < s["ku"] else "够"
        if gaps:
            L.append("- **%s**（全库 %d/%d，%s）：%d/%d 个主题完全没有——缺 %s" % (
                x["zh"], x["cards"], s["ku"], thin, len(gaps), len(d["themes"]), "、".join(gaps)))
        else:
            L.append("- **%s**（全库 %d/%d，%s）：四个主题都有材料" % (x["zh"], x["cards"], s["ku"], thin))
    L.append("")
    L.append("零覆盖组合共 %d 个（共 %d 个格）。空格有两种来源，别混为一谈："
             "「空间与地点」缺形态／材料／技术／功能，是因为地点卡本来就不承担器物层面的字段；"
             "「时间与主体」缺材料与功能，才是这一章真的没说。" % (total_zero, len(d["themes"]) * len(d["dimensions"])))
    L.append("")

    L.append("## 单卡成簇\n")
    if s["topics_single"]:
        L.append("这些簇只有一张卡——不是错，是本章只给了一个成员，攒够同类才谈得上簇：\n")
        for tid in s["topics_single"]:
            t = next(x for x in d["topics"] if x["id"] == tid)
            L.append("- `%s` %s：%s" % (t["id"], t["zh"], "、".join(t["cards"])))
    else:
        L.append("无。")
    L.append("")

    L.append("## 未挂载（%d 张）\n" % s["unplaced"])
    if unp:
        L.append("这些卡在库里、在图里，但还没有归到任何 Topic——因为 `structure.json` 里"
                 "没有一条规则能命中它们的（类型／子类／标签）组合。**这是缺口，不是错误**："
                 "补一条规则或改一下卡的子类，重跑即可；不补就一直留在这里被看见。\n")
        L.append("| 卡 | 类型／子类 | 章 | 原因 |\n|---|---|---|---|")
        for u in unp:
            L.append("| `%s` %s | %s/%s | %s | %s |"
                     % (u["slug"], u["title"], u["type"], u["sub_type"] or "—",
                        u.get("doc_id") or "—", u["reason"]))
        L.append("")
        L.append("最常见的成因是「新章节带来了新的子类」——第一章全是石器与陶器，"
                 "第二章一讲建筑与平面，`work/building`、`work/poster` 就没有归处。"
                 "此时该动的是规则，不是内容。\n")
    else:
        L.append("无：每张卡都挂上了 Topic。")
    L.append("")

    L.append("## 没进维度的字段（%d 个）\n" % s["uncovered_fields"])
    L.append("以下是名称、身份、边界说明一类，不承担分析维度的角色：\n")
    L.append("`" + "`、`".join(d["uncovered_fields"]) + "`")
    L.append("")

    L.append("## 口径\n")
    L.append("- Topic 的规则是「类型 + 子类 + 标签」的合取，按 `structure.json` 里的顺序先到先得；")
    L.append("- 一张卡进两个簇会被报出来（本版 %d 例）；没有规则命中则进「未挂载」，"
             "不阻塞出图——加新章时缺规则是常态，配错规则才是事故；"
             % sum(1 for w in (d.get("warnings") or []) if "命中多个" in w))
    L.append("- 规则本身写坏了（Theme 指向不存在的 Topic、Dimension 指向不存在的字段）仍然直接报错，不出产物；")
    L.append("- Dimension 按字段归组，字段名拼错会被当场抓住；")
    L.append("- 覆盖只计「字段有值」，不计值的对错——对错在第四、六步。")
    return "\n".join(L) + "\n"


def write(doc: dict, md: str) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "73-structure.json").write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n",
                                           encoding="utf-8", newline="\n")
    (OUT / "73-structure.md").write_text(md, encoding="utf-8", newline="\n")
    s = doc["stats"]
    print("已生成 2 个文件：KU %d（已归位 %d／未挂载 %d）／Topic %d／Theme %d／Dimension %d" %
          (s["ku"], s["placed"], s["unplaced"], s["topics"], s["themes"], s["dimensions"]))


def check(doc: dict, md: str) -> int:
    bad = []
    for name, text in (("73-structure.json", json.dumps(doc, ensure_ascii=False, indent=1) + "\n"),
                       ("73-structure.md", md)):
        p = OUT / name
        if not p.exists() or p.read_text(encoding="utf-8") != text:
            bad.append(name)
    if bad:
        print("漂移：%s，重跑 `python structure_build.py`。" % "、".join(bad))
        return 1
    print("发现层产物与重算一致（2 个文件）。")
    return 0


def show_topic(doc: dict, key: str) -> int:
    hit = [t for t in doc["topics"] if key == t["id"] or key in t["zh"]]
    if not hit:
        print("没有这个 Topic。现有：%s" % "、".join(t["id"] for t in doc["topics"]))
        return 1
    t = hit[0]
    th = next(x for x in doc["themes"] if x["id"] == t["theme"])
    print("%s %s（%d 张）｜Theme：%s %s\n" % (t["id"], t["zh"], t["n"], th["id"], th["zh"]))
    print("成员：")
    for s in t["cards"]:
        print("  - %s" % s)
    print("\n维度覆盖：")
    for d in doc["dimensions"]:
        print("  %s %d/%d" % (pad(d["zh"], 12), doc["topic_matrix"][t["id"]][d["id"]], t["n"]))
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="发现层：生成／校验／看簇")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--topic", metavar="簇名")
    a = ap.parse_args()
    doc, md = build()
    if a.topic:
        return show_topic(doc, a.topic)
    if a.check:
        return check(doc, md)
    write(doc, md)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
