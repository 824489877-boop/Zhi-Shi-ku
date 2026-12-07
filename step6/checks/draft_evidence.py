#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""为 E10 欠账生成证据草稿（只读，不改任何产物）。

    python step6/checks/draft_evidence.py                 # 读最新 backlog CSV
    python step6/checks/draft_evidence.py --csv reports/backlog-20261207.csv
    python step6/checks/draft_evidence.py --level core    # 只做 core

做三件事：

1. 把卡内跨度规范化成解析器认的写法：剥掉 `S1 ` 前缀，`¶3、¶5` 收成 `¶3、5`；
   没有段号的（`§著作`）退化为整节取块，再由命中句反推具体段号。
2. 用 `Source.quote_of()` 从对应段落里挑一整句——这一步是机械选句，一定逐字
   来自原文，但**不代表它支持该字段**。
3. 按「值是否逐字出现在句中」分档，供人工先看 A 档、重点看 C 档：

   | 档 | 判据 | 含义 |
   |---|---|---|
   | A | 值的全文逐字出现在引文里 | 引文含该值本身，支持关系最硬 |
   | B | 值的 4 字片段命中 ≥ 0.6 | 是同义改写，需读一遍确认 |
   | C | 其余 | 大概率选错句，必须人工重挑 |

输出 `reports/drafts/core-drafts-<日期>.json` 与 `.md`。JSON 里的 `items`
已经是可合并的形状（card/field/span/quote/scope），但**不要盲合**：C 档的
quote 只是占位，写进去会造出「有证据行却不支持该值」的假账。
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

from span import Source, key_of, norm  # noqa: E402

SRC = ROOT / "step3" / "source" / "chapter-02.md"

# 字段 → scope。判断口径见 evidence.py 的 scopes 说明：
# 命名/身份只支撑「叫什么」；书目事实只支撑出版信息；边界与解释性判断是建卡者的
# 落界说明，原文给的是依据而不是断言。
IDENTITY = {
    "title_original", "term_original", "name_original", "name_en", "term_zh",
    "name_zh", "group_name_zh", "group_name_original", "material_name_zh",
    "material_name_original", "event_zh", "action_name", "modern_name",
}
BIBLIO = {
    "publisher", "publication_place", "publication_year", "volume_issue",
    "bibliographic_boundary", "translation_status",
}
BASIC = {"date", "time_range", "active_period", "publication_year"}
INTERP = {
    "boundary_note", "instance_boundary", "scope_note", "distinctions",
    "significance", "characteristics", "definition", "function_use",
    "relation_to_design", "usage_history",
}


def scope_of(card_type: str, field: str) -> str:
    if field in BIBLIO:
        return "bibliographic_fact"
    if card_type == "publication" and field == "title_original":
        return "bibliographic_fact"
    if field in BASIC:
        return "basic_fact"
    if field in IDENTITY:
        return "entity_identity_only"
    if field in INTERP:
        return "interpretive_claim"
    return "source_claim"


def tidy_span(spec: str) -> str:
    """卡内写法 → 解析器写法。只动分隔符与前缀，不改节名、段号。"""
    sp = re.sub(r"^S\d+\s+", "", (spec or "").strip())
    sp = re.sub(r"[、,]\s*¶", "、", sp)          # ¶3、¶5 → ¶3、5
    sp = re.sub(r"；\s*¶", "；", sp)             # 同上的分号写法
    return sp


def section_of(src: Source, name: str) -> dict | None:
    m = re.fullmatch(r"§(.+?)(?:#(\d+))?", name.strip())
    if not m:
        return None
    key = key_of(m.group(1))
    ordinal = int(m.group(2)) if m.group(2) else 1
    hits = [s for s in src.sections if s["key"] == key]
    return next((s for s in hits if s.get("ordinal", 1) == ordinal), None) or (
        hits[0] if hits else None)


def blocks_for(src: Source, spec: str) -> tuple[list, str, str]:
    """返回 (块, 实际写法模式, 规范化的跨度)。整节取块时模式为 whole。"""
    try:
        return src.resolve(spec), "exact", spec
    except ValueError:
        sec = section_of(src, spec)
        if sec and sec["paras"]:
            return sec["paras"], "whole", spec
        raise


def frag_hit(value: str, quote: str) -> float:
    v = norm(value)
    q = norm(quote)
    if len(v) < 4:
        return 1.0 if v in q else 0.0
    frs = {v[i:i + 4] for i in range(len(v) - 3)}
    return sum(1 for f in frs if f in q) / len(frs)


def front_matter(path: Path) -> dict:
    """只读 title / name_en，用来给选句加「这一段在讲这张卡吗」的锚。"""
    if not path.exists():
        return {}
    txt = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---", txt, re.S)
    if not m:
        return {}
    out = {}
    for line in m.group(1).splitlines():
        mm = re.match(r"^(title|name_en|name_original|term_original):\s*(.+)$", line)
        if mm:
            out[mm.group(1)] = mm.group(2).strip().strip('"')
    return out


def anchors_of(fm: dict) -> list[str]:
    """卡的身份锚：英文名优先（书目/人名靠它定位），中文题名去掉书名号括号。"""
    out = []
    for k in ("name_en", "name_original", "term_original"):
        if fm.get(k):
            out.append(fm[k])
    t = re.sub(r"[《》〈〉（）()\[\]“”\"]", "", fm.get("title", ""))
    t = re.sub(r"\s+", "", t)
    if t:
        out.append(t)
    return out


def anchor_hit(anchors: list[str], sent: str) -> bool:
    ns = norm(sent)
    return any(a and norm(a) in ns for a in anchors)


def sent_spans(text: str) -> list[tuple[int, int]]:
    """按句末标点切句，返回原文字符区间——切片回来仍是逐字子串。"""
    out, start = [], 0
    for idx, ch in enumerate(text):
        if ch in "。！？":
            if text[start:idx + 1].strip():
                out.append((start, idx + 1))
            start = idx + 1
    if text[start:].strip():
        out.append((start, len(text)))
    return out


def pick_sentence(src: Source, blocks: list, value: str, anchors: list[str]
                  ) -> tuple[str, object]:
    """在跨度内的原文里挑一段连续文字作引文。

    只挑单句会在「值含分号并列多项」时只覆盖其中一项——双排桨快艇的
    「桨手数／船首尖钉／桅帆」三项分在三句里，单句引文只证实了「它叫双排桨」。
    所以取 1–3 句的连续窗口，用原文切片保证逐字；句数作轻微惩罚，
    因为能一句说清时不该拖三句。

    整值命中的窗口优先返回（最短的那个），其次按「片段覆盖 65% + 讲的是这张卡 35%」
    排序。实体锚让同节讲旁支对象的长段不至于被选走。
    """
    v = norm(value)
    exact, best, best_score = None, "", (-1.0, -99)
    for b in blocks:
        if not b.text.strip():
            continue
        spans = sent_spans(b.text)
        for i in range(len(spans)):
            for j in range(i, min(i + 3, len(spans))):
                q = b.text[spans[i][0]:spans[j][1]].strip()
                if not q:
                    continue
                if v and v in norm(q) and (exact is None or len(q) < len(exact)):
                    exact = q
                score = (0.65 * frag_hit(value, q)
                         + (0.35 if anchor_hit(anchors, q) else 0.0)
                         - 0.02 * (j - i))
                if score > best_score[0]:
                    best, best_score = q, (score, len(q))
    quote = exact or best
    if not quote:
        return "", None
    hit = next((b for b in blocks if norm(quote) in norm(b.text)), None)
    return quote, hit


def grade_of(value: str, quote: str) -> tuple[str, str]:
    if not quote:
        return "C", "没有可用句"
    if norm(value) and norm(value) in norm(quote):
        return "A", "整值逐字命中"
    r = frag_hit(value, quote)
    if r >= 0.6:
        return "B", f"片段命中 {r:.0%}"
    return "C", f"片段命中 {r:.0%}"


BIB_PREFIX = ("§著作", "§论文", "§网络资料", "§参考文献")


def choose(src: Source, spec: str, value: str, fm: dict) -> dict:
    blocks, mode, sp = blocks_for(src, spec)
    anchors = anchors_of(fm)

    # 书目节整节取块时，先把「这是哪一条」锁死：书目条目本身没有可比的措辞，
    # 靠片段重叠会随机落到同一节里的别的书（《非洲简史》引成 Hodges）。
    if mode == "whole" and sp.startswith(BIB_PREFIX):
        locked = [b for b in blocks if anchor_hit(anchors, b.text)]
        if locked:
            b = locked[0]
            return {"span": f"{sp} ¶{b.index}", "span_card": spec,
                    "quote": b.text.strip(), "line": b.line, "mode": "bib-anchor",
                    "verbatim": src.has_verbatim(b.text.strip())}

    quote, hit = pick_sentence(src, blocks, value, anchors)
    if hit is None and quote:
        hit = next((b for b in blocks if norm(quote) in norm(b.text)), None)
    out_span = sp
    if mode == "whole" and hit is not None:
        out_span = f"{sp} ¶{hit.index}"
    return {
        "span": out_span,
        "span_card": spec,
        "quote": quote,
        "line": hit.line if hit else None,
        "mode": "bib-anchor" if mode == "whole" and sp.startswith(BIB_PREFIX) else mode,
        "verbatim": src.has_verbatim(quote) if quote else False,
    }


def read_backlog(path: Path, level: str) -> list[dict]:
    rows = list(csv.DictReader(path.open(encoding="utf-8")))
    if level != "all":
        rows = [r for r in rows if r["级别"] == level]
    return rows


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", default="", help="默认取 reports/ 下最新 backlog-*.csv")
    ap.add_argument("--level", default="core", choices=["core", "conditional", "optional", "all"])
    args = ap.parse_args()

    cand = sorted((ROOT / "reports").glob("backlog-*.csv"))
    csv_path = ROOT / args.csv if args.csv else (cand[-1] if cand else None)
    if not csv_path or not Path(csv_path).exists():
        print("找不到 backlog CSV；先跑 step6/checks/list_backlog.py")
        return 1

    rows = read_backlog(Path(csv_path), args.level)
    src = Source(SRC)
    items, fails = [], []
    for r in rows:
        spec = tidy_span(r["卡内已记跨度"])
        fm = front_matter(ROOT / r["卡文件"])
        try:
            got = choose(src, spec, r["当前值"], fm)
        except Exception as e:  # noqa: BLE001
            fails.append({"card": r["卡 slug"], "field": r["待补字段"],
                          "span": r["卡内已记跨度"], "error": str(e)})
            continue
        grade, reason = grade_of(r["当前值"], got["quote"])
        if got["mode"] == "bib-anchor" and grade == "C":
            # 书目条目不写「本卡是X这一著作」这种措辞，字面命中必然为空；
            # 但条目已按卡名锁死，书名/出版社/地点/年份可逐项核对，算硬证据。
            grade, reason = "A", "书目条目按卡名锁定，可逐项核对"
        items.append({
            "card": r["卡 slug"],
            "field": r["待补字段"],
            "level": r["级别"],
            "type": r["类型"],
            "value": r["当前值"],
            "scope": scope_of(r["类型"], r["待补字段"]),
            **got,
            "grade": grade,
            "reason": reason,
        })

    by_grade = collections.Counter(i["grade"] for i in items)
    by_field = collections.Counter(i["field"] for i in items)
    by_mode = collections.Counter(i["mode"] for i in items)
    bad_verbatim = [i for i in items if not i["verbatim"]]

    out_dir = ROOT / "reports" / "drafts"
    out_dir.mkdir(parents=True, exist_ok=True)
    stamp = date.today().strftime("%Y%m%d")
    js = out_dir / f"{args.level}-drafts-{stamp}.json"
    js.write_text(json.dumps({
        "from": str(csv_path.relative_to(ROOT)) if Path(csv_path).is_absolute() is False
        else str(Path(csv_path)),
        "level": args.level,
        "count": len(items),
        "grades": dict(by_grade),
        "modes": dict(by_mode),
        "fails": fails,
        "items": items,
    }, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")

    md = [f"# 证据草稿（{args.level}，{date.today().isoformat()}）", "",
          f"- 来源清单：`{csv_path}`" if isinstance(csv_path, str) else f"- 来源清单：`{csv_path}`",
          f"- 生成 **{len(items)}** 条，解析失败 **{len(fails)}** 条。",
          f"- 分档：**A {by_grade.get('A', 0)}**（整值逐字命中）、"
          f"B {by_grade.get('B', 0)}（同义改写）、C {by_grade.get('C', 0)}（需重挑）。",
          f"- 跨度模式：精确 {by_mode.get('exact', 0)} 条，整节取块 {by_mode.get('whole', 0)} 条。",
          f"- 逐字回查失败：{len(bad_verbatim)} 条"
          + ("（应为 0，若有说明选句逻辑出错）" if bad_verbatim else "。"), "",
          "## 字段分布", "", "| 字段 | 条数 |", "|---|---:|"]
    for k, v in by_field.most_common():
        md.append(f"| `{k}` | {v} |")
    for grade in ("A", "B", "C"):
        sub = [i for i in items if i["grade"] == grade]
        if not sub:
            continue
        md += ["", f"## {grade} 档（{len(sub)} 条）", ""]
        if grade == "A":
            md += ["整值就在引文中，抽查即可。", ""]
        elif grade == "B":
            md += ["同义改写，读一遍确认语义是否等价。", ""]
        else:
            md += ["机械选句命中不足，**逐条重挑**；不要直接合并。", ""]
        md += ["| 卡 | 字段 | 跨度 | 值 → 引文 |", "|---|---|---|---|"]
        for i in sub:
            val = i["value"][:28] + ("…" if len(i["value"]) > 28 else "")
            quo = (i["quote"] or "（空）")[:60] + ("…" if len(i["quote"]) > 60 else "")
            md.append(f"| `{i['card']}` | `{i['field']}` | `{i['span']}` | {val} → {quo} |")
    if fails:
        md += ["", "## 解析失败", "", "| 卡 | 字段 | 跨度 | 原因 |", "|---|---|---|---|"]
        for f in fails:
            md.append(f"| `{f['card']}` | `{f['field']}` | `{f['span']}` | {f['error']} |")
    md_path = out_dir / f"{args.level}-drafts-{stamp}.md"
    md_path.write_text("\n".join(md), encoding="utf-8", newline="\n")

    print(f"{len(items)} 条草稿；A {by_grade.get('A',0)} / B {by_grade.get('B',0)} / "
          f"C {by_grade.get('C',0)}；解析失败 {len(fails)}；逐字失败 {len(bad_verbatim)}")
    print(f"已写 {js.relative_to(ROOT)}")
    print(f"已写 {md_path.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
