#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""运行时第一件：卡片索引。

把 45 张卡压成一份可检索的索引，供后面几件（graph.py／structure_build.py／
check_pipeline.py）与人工查找共用：

    runtime/build/71-index.json    机器索引：卡表／倒排／字段表／关系边
    runtime/build/71-index.md      人读报表：分布、覆盖、孤立

索引只做「找得到」，不做判断：不改卡、不派生状态、不判关系对错。
状态一律取 step6 的派生结果，索引层不另算一套，避免两处数字打架。

用法：
    python index.py                 生成两份产物
    python index.py --check         与磁盘比对，有漂移则非零退出
    python index.py --q 三时代      检索（可给多个词，逐字面 OR 累加）
    python index.py -q 三时代 --top 5 --json
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "step6"))
import yamlite  # noqa: E402

IN_CARDS = ROOT / "step6" / "inputs" / "evidence.json"
IN_STATUS = ROOT / "step6" / "build" / "62b-status.json"
SCHEMA = ROOT / "step2" / "build" / "22-instance.schema.json"
OUT = ROOT / "runtime" / "build"

RE_ROW = re.compile(r"^\|\s*`([^`]+)`\s*\|(.*?)\|\s*(.*?)\s*\|\s*$")
RE_LINK = re.compile(r"`([\w\-]+/[\w\-]+\.md)`")
RE_MDLINK = re.compile(r"\]\(([^)]+\.md)\)")
CJK = "\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff"
RE_CJK_RUN = re.compile(r"[%s]+" % CJK)
RE_TOKEN = re.compile(r"[%s]+|[a-z0-9]+(?:[.\-'][a-z0-9]+)*" % CJK, re.I)

# 只挡最没信息的一批词：中文二元组与英文虚词。词表小是故意的——
# 索引宁可多留噪音，也别把「史前」「石器」这类真正在用的词挡掉。
STOP_ZH2 = {"的是", "一个", "一种", "以及", "这些", "那些", "不是", "没有", "已经",
            "这个", "那个", "并且", "或者", "因为", "所以", "如果", "但是", "可以",
            "我们", "他们", "它们", "其中", "之间", "之后", "之前", "并不", "不能",
            "这一", "那一", "由于", "因此", "然而", "而且", "即不", "也不", "还有"}
STOP_ZH1 = set("的了在是和与及或而就都也很不之其这那有为以及")
STOP_EN = {"the", "a", "an", "of", "and", "or", "to", "in", "on", "at", "for", "by",
           "is", "are", "was", "were", "be", "been", "it", "its", "this", "that",
           "with", "as", "from", "not", "no", "but", "if", "then", "than", "which"}


# ------------------------------------------------------------------ 解析 ---
def tokens(text: str) -> list:
    """中文按二元组切（原串本身也留一个词），英文按词切。

    零依赖、不做分词：中文二元组召回够用，且对 OCR 断字与译名差异不敏感。
    """
    out = []
    for m in RE_TOKEN.finditer(text or ""):
        w = m.group(0).lower()
        if RE_CJK_RUN.fullmatch(w):
            if len(w) == 1:
                if w not in STOP_ZH1:
                    out.append(w)
                continue
            if len(w) <= 8 and w not in STOP_ZH2:
                out.append(w)
            for i in range(len(w) - 1):
                bg = w[i:i + 2]
                if bg not in STOP_ZH2 and not (bg[0] in STOP_ZH1 and bg[1] in STOP_ZH1):
                    out.append(bg)
        else:
            if w not in STOP_EN and (len(w) > 1 or w.isdigit()):
                out.append(w)
    return out


def split_card(text: str):
    """切出 frontmatter 与正文。frontmatter 用 yamlite 解析（卡片形状它认）。"""
    if not text.startswith("---"):
        return {}, text
    end = text.find("\n---", 3)
    if end < 0:
        return {}, text
    fm = yamlite.loads(text[3:end].strip("\n"))
    return fm, text[end + 4:]


def sections(body: str) -> dict:
    out, cur, buf = {}, None, []
    for ln in body.splitlines():
        if ln.startswith("## "):
            if cur is not None:
                out[cur] = "\n".join(buf)
            cur, buf = ln[3:].strip(), []
        else:
            buf.append(ln)
    if cur is not None:
        out[cur] = "\n".join(buf)
    return out


def parse_claims(body: str) -> list:
    """知识主体下的三列表，一行一个字段值。与 evidence.py 同口径。"""
    rows = []
    for ln in sections(body).get("知识主体", "").splitlines():
        m = RE_ROW.match(ln)
        if not m:
            continue
        f, v = m.group(1).strip(), m.group(2).strip()
        if f == "字段" or set(f) <= {"-"}:
            continue
        rows.append({"field": f, "value": v, "marker": m.group(3).strip()})
    return rows


def parse_relations(body: str) -> list:
    """关系节里的三列表。端点路径取反引号或 markdown 链接，两者都要认。"""
    rows, group = [], ""
    for ln in sections(body).get("关系", "").splitlines():
        s = ln.strip()
        if s.startswith("**") and s.endswith("**") and len(s) > 4:
            group = s.strip("*").strip()
            continue
        m = RE_ROW.match(ln)
        if not m:
            continue
        pred, target, ctx = m.group(1).strip(), m.group(2), m.group(3).strip()
        links = RE_LINK.findall(target) or RE_MDLINK.findall(target)
        name = RE_LINK.sub("", target)
        name = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", name)
        name = name.replace("，待建", "").replace(",待建", "")
        name = name.replace("（待建）", "").replace("(待建)", "")
        name = re.sub(r"[（(]\s*[)）]", "", name).strip(" 　（）()、，")
        rows.append({"predicate": pred, "group": group, "to_name": name,
                     "to_path": links[0] if links else None,
                     "pending": "待建" in target, "note": ctx})
    return rows


# ------------------------------------------------------------------ 组装 ---
def build():
    reg = json.loads(IN_CARDS.read_text(encoding="utf-8"))
    st = json.loads(IN_STATUS.read_text(encoding="utf-8"))
    inv = json.loads(SCHEMA.read_text(encoding="utf-8"))["relations"]["inverse"]
    status = {c["slug"]: c for c in st["cards"]}
    n_ev = Counter(r["card"] if "card" in r else r["slug"] for r in reg["rows"])

    cards, postings, fields = [], defaultdict(dict), defaultdict(list)
    edges = []
    for c in reg["cards"]:
        text = (ROOT / c["path"]).read_text(encoding="utf-8")
        fm, body = split_card(text)
        cl = parse_claims(body)
        rel = parse_relations(body)
        secs = sections(body)

        w = Counter()

        def add(t, boost):
            for x in tokens(t):
                w[x] += boost

        add(fm.get("title") or "", 8)
        add(fm.get("name_en") or "", 4)
        for a in fm.get("aliases") or []:
            add(a, 6)
        for t in fm.get("tags") or []:
            add(t, 3)
        add(fm.get("disambiguation") or "", 1)
        add(secs.get("描述", ""), 1)
        for x in cl:
            add(x["value"], 2)
        for r in rel:
            add(r["to_name"], 2)

        ku = c["ku_id"]
        d = status.get(c["slug"], {})
        cards.append({
            "slug": c["slug"], "ku_id": ku, "path": c["path"],
            "type": c["type"], "sub_type": fm.get("sub_type"),
            "role": fm.get("role"),
            "title": fm.get("title") or c.get("title"),
            "name_en": fm.get("name_en"),
            "aliases": fm.get("aliases") or [],
            "tags": fm.get("tags") or [],
            "doc_id": c.get("doc_id"),
            # 新卡还没跑过 status.py 时，派生表里没有它。若无脑取 None，
            # 下游按状态排序会 TypeError 整包崩掉——加一章内容就白屏，代价太大。
            # 缺派生一律按最保守值落地：没判读过就是 unverified/low。
            "evidence_status": (d.get("derived") or {}).get("evidence_status") or "unverified",
            "confidence": (d.get("derived") or {}).get("confidence") or "low",
            "derived": bool(d.get("derived")),
            "soft_gaps": len(d.get("soft_gaps") or []),
            "claims": len(cl), "evidence": n_ev.get(c["slug"], 0),
            "relations": len(rel), "tokens": len(w),
        })
        for t, k in w.items():
            postings[t][c["slug"]] = k
        for x in cl:
            fields[x["field"]].append({"card": c["slug"], "type": c["type"], "value": x["value"]})
        for r in rel:
            edges.append({"from": ku, "card": c["slug"], "predicate": r["predicate"],
                          "group": r["group"], "to": r["to_path"], "to_name": r["to_name"],
                          "pending": r["pending"], "note": r["note"]})

    # 端点比对的口径：卡片的 ku_id 是 `units/terms/oldowan`，关系表里写的是
    # `terms/oldowan.md`。两边都归一到 `terms/oldowan` 再比，别拿原始串直接对。
    def bare(s: str) -> str:
        return re.sub(r"^units/", "", s or "").replace(".md", "")

    known = {bare(c["ku_id"]) for c in cards}
    # 少数几行用相对链接写端点（`[阿舍利](acheulean.md)`），只给文件名不给目录；
    # 这类按 slug 兜底，别当成未建。
    by_slug = {c["slug"]: bare(c["ku_id"]) for c in cards}
    for e in edges:
        to = e["to"]
        if to and "/" not in bare(to) and bare(to) in by_slug:
            e["to_ku"] = by_slug[bare(to)]
        else:
            e["to_ku"] = bare(to) if to else None
        e["built"] = bool(e["to_ku"] and e["to_ku"] in known)

    index = {
        "note": "生成物：改卡片或 step6 输入后重跑 `python index.py`；本文件不含判读，只做定位。",
        "stats": {
            "cards": len(cards),
            "claims": sum(c["claims"] for c in cards),
            "evidence": sum(c["evidence"] for c in cards),
            "relations": len(edges),
            "terms": len(postings),
            "types": dict(sorted(Counter(c["type"] for c in cards).items())),
        },
        "cards": sorted(cards, key=lambda c: c["slug"]),
        "fields": {k: sorted(v, key=lambda x: x["card"]) for k, v in sorted(fields.items())},
        "edges": edges,
        "postings": {k: dict(sorted(v.items())) for k, v in sorted(postings.items())},
        "inverse": {k: inv[k] for k in sorted(inv)},
    }
    return index, render_md(index)


# ------------------------------------------------------------------ 报表 ---
def render_md(idx: dict) -> str:
    s, cards = idx["stats"], idx["cards"]
    L = []
    L.append("# 71 索引报表（第 1 章 · 45 张卡）\n")
    L.append("生成物：改卡片或 `step6` 输入后重跑 `python index.py`。这份报表只回答"
             "「库里有什么、在哪、覆盖到哪」，不判断内容对错。\n")

    L.append("## 规模\n")
    L.append("| 项 | 数 |\n|---|---|")
    L.append("| 卡片 | %d |" % s["cards"])
    L.append("| 陈述 | %d |" % s["claims"])
    L.append("| 证据行 | %d |" % s["evidence"])
    L.append("| 关系边 | %d |" % s["relations"])
    L.append("| 索引词 | %d |" % s["terms"])
    L.append("")

    L.append("## 类型分布\n")
    L.append("| 类型 | 卡 | 陈述 | 证据 | 关系边 | 状态 |\n|---|---|---|---|---|---|")
    for t in sorted({c["type"] for c in cards}):
        sub = [c for c in cards if c["type"] == t]
        stt = Counter(c["evidence_status"] for c in sub)
        stt_s = "、".join("%s %d" % (k, v) for k, v in sorted(stt.items()))
        L.append("| %s | %d | %d | %d | %d | %s |" % (
            t, len(sub), sum(c["claims"] for c in sub), sum(c["evidence"] for c in sub),
            sum(c["relations"] for c in sub), stt_s))
    L.append("")

    L.append("## 状态分布\n")
    conf = Counter(c["confidence"] for c in cards)
    ev = Counter(c["evidence_status"] for c in cards)
    L.append("| confidence | 卡 |\n|---|---|")
    for k in ("high", "medium", "low"):
        if conf.get(k):
            L.append("| `%s` | %d |" % (k, conf[k]))
    L.append("")
    L.append("| evidence_status | 卡 |\n|---|---|")
    for k, v in sorted(ev.items()):
        L.append("| `%s` | %d |" % (k, v))
    L.append("")
    gaps = sorted(cards, key=lambda c: (-c["soft_gaps"], c["slug"]))
    L.append("软缺口最多的 8 张（缺口只降 confidence，不是错误）：\n")
    L.append("| 卡 | 类型 | 软缺口 | confidence |\n|---|---|---|---|")
    for c in gaps[:8]:
        L.append("| `%s` | %s | %d | `%s` |" % (c["slug"], c["type"], c["soft_gaps"], c["confidence"]))
    L.append("")

    L.append("## 字段覆盖\n")
    L.append("同一字段出现在几张卡上——跨类型共用的字段（如 `time_range`）越多，"
             "后面的对照就越省事；只出现一次的字段是这一章的特产。\n")
    L.append("| 字段 | 卡 | 类型 |\n|---|---|---|")
    for f, rows in sorted(idx["fields"].items(), key=lambda kv: (-len(kv[1]), kv[0])):
        ts = sorted({r["type"] for r in rows})
        L.append("| `%s` | %d | %s |" % (f, len(rows), "、".join(ts)))
    L.append("")

    L.append("## 关系谓词\n")
    pc = Counter(e["predicate"] for e in idx["edges"])
    L.append("| 谓词 | 出边 | 逆谓词 |\n|---|---|---|")
    for p, n in sorted(pc.items(), key=lambda kv: (-kv[1], kv[0])):
        L.append("| `%s` | %d | %s |" % (p, n, ("`%s`" % idx["inverse"][p]) if p in idx["inverse"] else "**无**"))
    L.append("")

    lonely = [c for c in cards if c["relations"] == 0]
    unbuilt = [e for e in idx["edges"] if not e["built"]]
    pend = [e for e in unbuilt if e["pending"]]
    silent = [e for e in unbuilt if not e["pending"]]
    L.append("## 连接状况\n")
    L.append("- 出边为 0 的卡：%d 张%s" % (
        len(lonely), ("（" + "、".join("`%s`" % c["slug"] for c in lonely) + "）") if lonely else ""))
    L.append("- 指向已建卡：%d 条" % (len(idx["edges"]) - len(unbuilt)))
    L.append("- 指向未建卡：%d 条（标「待建」%d 条，未标但无卡 **%d 条**）" % (
        len(unbuilt), len(pend), len(silent)))
    if silent:
        L.append("  - 未标却无卡的端点（要么补卡、要么补标记）：%s"
                 % "、".join(sorted({e["to_name"] for e in silent})))
    miss = Counter(e["to_name"] for e in unbuilt)
    L.append("- 未建端点的提及次数：%s" % "、".join(
        "%s×%d" % (k, v) for k, v in sorted(miss.items(), key=lambda kv: (-kv[1], kv[0]))))
    L.append("")

    L.append("## 查法\n")
    L.append("```")
    L.append("python index.py -q 三时代")
    L.append("python index.py -q 手斧 打磨 --top 5")
    L.append("python index.py -q \"Lewis Mumford\" --json")
    L.append("```")
    return "\n".join(L) + "\n"


# ------------------------------------------------------------------ 检索 ---
def search(idx: dict, qs: list, top: int = 8) -> list:
    post = idx["postings"]
    n = len(idx["cards"])
    score, hit = defaultdict(float), defaultdict(set)
    for q in qs:
        ts = set(tokens(q))
        for t in ts:
            pl = post.get(t)
            if not pl:
                continue
            idf = math.log((n + 1) / (len(pl) + 0.5))
            for slug, w in pl.items():
                score[slug] += idf * math.sqrt(w)
                hit[slug].add(t)
    by_slug = {c["slug"]: c for c in idx["cards"]}
    # 字面整串命中加权重排：二元组能召回，整串才能排对
    for slug in list(score):
        c = by_slug[slug]
        text = (ROOT / c["path"]).read_text(encoding="utf-8")
        _, body = split_card(text)
        for q in qs:
            q = q.strip()
            if not q:
                continue
            if q in (c["title"] or ""):
                score[slug] += 40
            if any(q in a for a in c["aliases"]):
                score[slug] += 30
            if q in (c["name_en"] or "").lower() or q in (c["title"] or "").lower():
                score[slug] += 20
            for f, rows in idx["fields"].items():
                if any(r["card"] == slug and q in r["value"] for r in rows):
                    score[slug] += 12
                    break
            if q in body:
                score[slug] += 6
        score[slug] /= math.sqrt(1 + c["tokens"] / 200.0)
    return sorted(score.items(), key=lambda kv: (-kv[1], kv[0]))[:top]


def clean_prose(text: str) -> str:
    """把一节正文压成可读的一段：去掉表格行、小节标题、证据标记与强调符号。

    检索结果里露出来的应该是人话，不是三列表的竖线。
    """
    out = []
    for ln in text.splitlines():
        s = ln.strip()
        if not s or s.startswith("|") or s.startswith("---") or s.startswith("#"):
            continue
        s = re.sub(r"\[S\d+[^\]]*\]", "", s)
        s = re.sub(r"\*\*([^*]*)\*\*", r"\1", s)
        s = s.replace("`", "").replace("*", "")
        out.append(s)
    flat = re.sub(r"\s+", " ", " ".join(out)).strip()
    flat = re.sub(r"^中文[：:]\s*", "", flat)
    # 描述节是「中文 + English」两段，片段只要中文那半。
    cut = flat.find("English")
    if cut > 20:
        flat = flat[:cut].strip()
    return flat


def snippet(path: Path, qs: list, width: int = 44) -> str:
    text = path.read_text(encoding="utf-8")
    _, body = split_card(text)
    secs = sections(body)
    cands = [clean_prose(secs.get(k, "")) for k in ("描述", "来源语境")]
    # 知识主体是表格，clean_prose 会把行丢掉，所以字段值单独抽出来当候选。
    vals = [x["value"] for x in parse_claims(body) if x["value"]]
    if vals:
        cands.append("；".join(vals))
    # 验证状态与参考文献不进片段：那里是自查与出处，不是内容。
    for k, v in secs.items():
        if k in ("描述", "来源语境", "知识主体", "关系", "验证状态", "参考文献"):
            continue
        p = clean_prose(v)
        if p:
            cands.append(p)
    cands = [c for c in cands if c]

    def window(flat: str, i: int, n: int) -> str:
        a, b = max(0, i - width), min(len(flat), i + n + width)
        return ("…" if a else "") + flat[a:b] + ("…" if b < len(flat) else "")

    for q in qs:
        q = q.strip()
        if not q:
            continue
        for flat in cands:
            i = flat.find(q)
            if i >= 0:
                return window(flat, i, len(q))
    for q in qs:
        for t in tokens(q):
            for flat in cands:
                i = flat.find(t)
                if i >= 0:
                    return window(flat, i, len(t))
    return cands[0][: width * 2]


def run_query(idx: dict, qs: list, top: int, as_json: bool) -> int:
    res_all = search(idx, qs, top=10 ** 6)
    res = res_all[:max(1, top)]
    if as_json:
        out = [{"slug": s, "score": round(v, 2), "card": {k: c[k] for k in
                ("title", "type", "sub_type", "evidence_status", "confidence", "ku_id", "path")}}
               for s, v in res]
        print(json.dumps({"query": qs, "results": out}, ensure_ascii=False, indent=1))
        return 0
    if not res:
        print("没有命中。索引词 %d 个，试试更短的词。" % idx["stats"]["terms"])
        return 1
    print("查询「%s」命中 %d 张%s：\n" % (
        "＋".join(qs), len(res_all),
        ("，列前 %d 张" % len(res)) if len(res_all) > len(res) else ""))
    by_slug = {c["slug"]: c for c in idx["cards"]}
    for i, (slug, v) in enumerate(res, 1):
        c = by_slug[slug]
        print("%d. %-34s %-18s %s/%s  分数 %.1f" % (
            i, slug, "%s/%s" % (c["type"], c["sub_type"]), c["evidence_status"], c["confidence"], v))
        print("   %s" % c["title"])
        print("   %s" % snippet(ROOT / c["path"], qs))
        print()
    return 0


# ------------------------------------------------------------------ 出口 ---
def write(idx: dict, md: str) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "71-index.json").write_text(json.dumps(idx, ensure_ascii=False, indent=1) + "\n",
                                       encoding="utf-8", newline="\n")
    (OUT / "71-index.md").write_text(md, encoding="utf-8", newline="\n")
    s = idx["stats"]
    print("已生成 2 个文件：卡 %d／陈述 %d／证据 %d／关系边 %d／索引词 %d"
          % (s["cards"], s["claims"], s["evidence"], s["relations"], s["terms"]))


def check(idx: dict, md: str) -> int:
    bad = []
    for name, text in (("71-index.json", json.dumps(idx, ensure_ascii=False, indent=1) + "\n"),
                       ("71-index.md", md)):
        p = OUT / name
        if not p.exists() or p.read_text(encoding="utf-8") != text:
            bad.append(name)
    if bad:
        print("漂移：%s 与重算结果不一致，重跑 `python index.py`。" % "、".join(bad))
        return 1
    print("索引产物与重算一致（2 个文件）。")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(add_help=True, description="卡片索引：生成／校验／检索")
    ap.add_argument("--check", action="store_true", help="只比对产物，不写盘")
    ap.add_argument("-q", "--query", nargs="+", metavar="词", help="检索词，可多个")
    ap.add_argument("--top", type=int, default=8, help="检索返回条数，默认 8")
    ap.add_argument("--json", action="store_true", help="检索结果以 JSON 输出")
    a = ap.parse_args()

    idx, md = build()
    if a.query:
        return run_query(idx, a.query, a.top, a.json)
    if a.check:
        return check(idx, md)
    write(idx, md)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
