#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""运行时第四件：把图变成能看的东西。

`graph.py` 出的是账（谁连谁、几块、哪条是桥），这一件出的是图：单文件 HTML，
内嵌数据、零依赖、离线可开。四层压在一条竖直轴上——

    Domain（1）  ›  Theme（4）  ›  Topic（12）  ›  KU 卡（45）
    事实？       都不是事实，是 runtime/inputs/structure.json 的规则归位的

所以图里只有最下一层是「源内确有」，上面三层是**归位结果**。这不是免责声明，
是这张图最容易骗人的地方：一根线不等于一句断言。判据写在右栏，谁点谁看得到。

视觉口径照 2026-11-27 的参照稿：浅底、深蓝领域、蓝色主题、小圆叶节点、虚线关系、
右栏详情、左上一个搜索框和四个图层开关。位置全部在 Python 里算好再嵌进去，
JS 只做渲染与交互——布局可复现，`--check` 才有意义。

    runtime/build/74-graph.html

用法：
    python graph_html.py            生成
    python graph_html.py --check    只比对
"""

from __future__ import annotations

import argparse
import json
import math
import re
import shutil
import subprocess
import sys
import tempfile
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "step6"))

import graph as G              # noqa: E402
import index as IX             # noqa: E402
import structure_build as SB   # noqa: E402
import graph_force as GF      # noqa: E402

OUT = ROOT / "runtime" / "build"
OUT_HTML = OUT / "74-graph.html"

# ---- 画布几何（单位 px，全部在虚拟坐标里算，JS 只负责 fit 与缩放） ----------
TW = 92            # 一个主题列宽
TPAD = 14          # 主题框内左右留白
GAP = 60           # 主题框间距
MARGIN = 40
Y_DOMAIN = 10
Y_THEME = 118
Y_TOPIC = 214
Y_CARD = 292
CARD_PITCH = 42
BLANK_GAP = 96
# 一簇里的卡超过 PER 张就折列。161 张卡挤在 12 条 92px 的窄列里时，最长一列 27 张，
# 整图被拉成 1700px 高的长条，缩放到底只剩 35%，卡名 3px——折列把高度换宽度，
# 才回到「一屏能看清结构」的尺度。
PER = 13
SUB = 46           # 折列后每列宽（一张卡名约 5 字 × 10.5px）


def wrap(s: str, n: int, max_lines: int) -> list[str]:
    """按字数硬折行。中文标签不需要智能断词，只要别撑破列宽。"""
    lines = [s[i:i + n] for i in range(0, len(s), n)]
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        lines[-1] = lines[-1][:max(0, n - 1)] + "…"
    return lines


def short(title: str) -> str:
    """去括注，留主名。「阿舍利（Acheulean）」→「阿舍利」。"""
    return title.split("（")[0].strip() or title


def read_card_summary(path: str) -> tuple[str, str]:
    """读卡文件取「描述」中文段与 frontmatter 的 disambiguation，供详情栏展示。

    index 只抽元数据（标题、状态、计数），不抽正文；这里补一段正文摘要，
    让点开卡片能看到它到底蒸馏出了什么，而不是只有统计数。
    用 index 给的 `path`（真实文件位置），不用 ku_id——样张卡的 ku_id 是
    逻辑位置（units/…），物理文件却在 samples/，靠 ku_id 拼路径会扑空。
    """
    if not path:
        return "", ""
    p = ROOT / path
    if not p.exists():
        return "", ""
    txt = p.read_text(encoding="utf-8")
    dis = ""
    m = re.search(r"^disambiguation:\s*(.+?)\s*$", txt, re.M)
    if m:
        dis = m.group(1).strip().strip("\"'")
    desc = ""
    m = re.search(r"\*\*中文：\*\*\s*(.*?)(?:\n\s*\n|\n\*\*English|\Z)", txt, re.S)
    if m:
        desc = re.sub(r"\s+", " ", m.group(1)).strip()
    return desc, dis


def build_doc() -> dict:
    g, _ = G.build()
    st, _ = SB.build()

    nodes = {n["slug"]: n for n in g["nodes"]}
    themes = {t["id"]: t for t in st["themes"]}
    topics = {t["id"]: t for t in st["topics"]}

    # 主题层顺序：按卡数从多到少，和 73-structure.md 的排法一致
    order = sorted(st["themes"], key=lambda t: (-t["n"], t["id"]))

    def cols_of(n: int) -> int:
        return max(1, math.ceil(n / PER))

    def topic_w(n: int) -> float:
        c = cols_of(n)
        return (TW - 8) if c == 1 else c * SUB + 4

    def theme_w(th: dict) -> float:
        return (sum(topic_w(len(topics[t]["cards"])) for t in th["topics"])
                + 6 * (len(th["topics"]) - 1) + 2 * TPAD)

    # 先把宽度全部算出来：总宽要用来压中域框、铺两条带，不能边排边算
    widths = {th["id"]: theme_w(th) for th in order}
    total_w = sum(widths[t["id"]] for t in order) + GAP * (len(order) - 1)

    payload: dict = {"domain": None, "themes": [], "topics": [], "cards": [],
                     "blanks": [], "edges": [], "struct": [], "types": {}}

    x0 = MARGIN
    theme_boxes = []
    for th in order:
        w = widths[th["id"]]
        theme_boxes.append({"id": th["id"], "zh": th["zh"], "note": th["note"], "n": th["n"],
                            "x": x0 + w / 2, "y": Y_THEME, "w": w, "h": 34})
        # 主题下的列；一簇的卡多于 PER 张就折成多列，列宽固定 SUB
        cur = x0 + TPAD
        for tid in th["topics"]:
            tp = topics[tid]
            n = len(tp["cards"])
            ncol, tw = cols_of(n), topic_w(n)
            cx = cur + tw / 2
            payload["topics"].append({
                "id": tid, "zh": tp["zh"], "n": tp["n"], "theme": th["id"],
                "x": cx, "y": Y_TOPIC, "w": tw, "h": 40,
                "lines": wrap(tp["zh"].split("（")[0], 6, 2),
                "note": tp["note"],
            })
            for k, slug in enumerate(tp["cards"]):
                col, row = divmod(k, PER)
                payload["cards"].append({
                    "id": slug, "x": cx + (col - (ncol - 1) / 2) * SUB,
                    "y": Y_CARD + row * CARD_PITCH,
                    "topic": tid, "theme": th["id"],
                })
            cur += tw + 6
        x0 += w + GAP

    # ---- 未挂载：卡已建、也在图里，但没有 Topic 可去 ----
    # 单独排一条带，压在「对端未建」之上。两者性质不同：这些是实体
    # （有正文、有证据、能点开看），空端点只是有人提过这个名字。
    # 混在一条带里会把「该补规则」和「该补卡」两件事糊成一件事。
    max_y = max((c["y"] for c in payload["cards"]), default=Y_CARD)
    un_raw = st.get("unplaced") or []
    if un_raw:
        avail = total_w - 2 * MARGIN
        per = max(64.0, avail / 24)
        un_cols = max(1, int(avail // per))
        per = avail / un_cols
        band_un = max_y + 96
        for i, u in enumerate(un_raw):
            r, q = divmod(i, un_cols)
            payload["cards"].append({
                "id": u["slug"], "x": MARGIN + q * per + per / 2,
                "y": band_un + r * 66, "topic": None, "theme": None, "un": True,
                "doc_id": u.get("doc_id"), "why": u.get("reason"),
                "wide": True,     # 这条带每格比主题列宽，标签可以多给几个字
            })
        band_after = band_un + ((len(un_raw) - 1) // un_cols) * 66 + 104
    else:
        band_after = max_y + BLANK_GAP
    payload["un"] = {"n": len(un_raw), "y": max_y + 96 if un_raw else 0}

    # 卡明细：标题、类型、状态、规模，从 graph 的节点与 index 的统计合并
    idx, _ = IX.build()          # 直接重算，不读 71-index.json：少一个时序依赖
    meta = {c["slug"]: c for c in idx["cards"]}
    for c in payload["cards"]:
        m = meta[c["id"]]
        nd = nodes[c["id"]]
        c.update({
            "t": m["title"], "s": short(m["title"]),
            "lines": wrap(short(m["title"]), 11 if c.get("un") else 5, 2),
            "type": m["type"], "sub": m["sub_type"] or "",
            "st": m["evidence_status"], "cf": m["confidence"],
            "cl": m["claims"], "ev": m["evidence"],
            "deg": nd["in"] + nd["out"], "in": nd["in"], "out": nd["out"],
            "comp": nd.get("component") or "",
            "tags": m["tags"], "en": m.get("name_en") or "",
            "aliases": m.get("aliases") or [],
        })
        c["desc"], c["dis"] = read_card_summary(m.get("path") or "")

    # 领域框：压在全宽正中
    dom = st["domain"]
    label = st.get("domain_label") or dom.get("chapter") or dom["zh"]
    w_dom = 190
    payload["domain"] = {"id": dom["id"], "zh": dom["zh"], "chapter": label,
                         "question": dom["question"],
                         "x": MARGIN + total_w / 2, "y": Y_DOMAIN,
                         "w": w_dom, "h": 40}
    payload["chapters"] = st.get("chapters") or []
    payload["themes"] = theme_boxes

    # ---- 结构边：域→题→簇→卡（未挂载的卡没有簇，不连）
    for tb in theme_boxes:
        payload["struct"].append({"s": "domain", "t": "theme:" + tb["id"]})
        for tid in themes[tb["id"]]["topics"]:
            payload["struct"].append({"s": "theme:" + tb["id"], "t": "topic:" + tid})
    for c in payload["cards"]:
        if c["topic"]:
            payload["struct"].append({"s": "topic:" + c["topic"], "t": c["id"]})

    # ---- 正式关系边（卡 ↔ 卡），桥边单独标
    bridge = {(b["from"], b["to"], b["predicate"]) for b in g["bridges"]}
    for e in g["edges"]:
        s = nodes_by_ku(g, e["from"])
        t = nodes_by_ku(g, e["to"]) if e["to"] else None
        if not s or not t:
            continue
        if t not in nodes or not nodes[t]["built"]:
            payload["edges"].append({"s": s, "t": t, "p": e["predicate"], "k": "blank"})
        else:
            payload["edges"].append({"s": s, "t": t, "p": e["predicate"], "k": "rel",
                                     "br": (s, t, e["predicate"]) in bridge})

    # ---- 空节点：排在底部一条带上，由指向它的那条边带着看
    blanks = sorted([n for n in g["nodes"] if not n["built"]], key=lambda n: n["slug"])
    by_blank = defaultdict(list)
    for e in payload["edges"]:
        if e["k"] == "blank":
            by_blank[e["t"]].append(e["s"])
    band = band_after
    step = (total_w - 40) / max(1, len(blanks) - 1)
    for i, b in enumerate(blanks):
        payload["blanks"].append({
            "id": b["ku"].split("/", 1)[1] if "/" in b["ku"] else b["slug"],
            "ku": b["ku"], "t": b["title"], "s": b["title"],
            "lines": wrap(b["title"], 6, 2),
            "x": MARGIN + 20 + i * step, "y": band,
            "froms": sorted(set(by_blank.get(b["slug"], []))),
        })
    # 卡 id 与空节点 id 可能撞车（都是 slug 形态），空节点前缀区分
    for e in payload["edges"]:
        if e["k"] == "blank":
            e["t"] = "blank:" + e["t"]

    payload["types"] = {t["id"]: t.get("zh") or t["id"]
                        for t in json.loads((ROOT / "catalog" / "types.json")
                                            .read_text(encoding="utf-8"))["types"]}
    # 过滤下拉：类型（按卡数降序）与谓词（按出现次数降序）
    payload["type_filter"] = sorted(
        Counter(c["type"] for c in payload["cards"]).items(),
        key=lambda kv: (-kv[1], kv[0]))
    payload["predicates"] = sorted(
        Counter(e["p"] for e in payload["edges"] if e["k"] == "rel").items(),
        key=lambda kv: (-kv[1], kv[0]))
    payload["size"] = {"w": total_w + 2 * MARGIN, "h": band + 60}
    n_un = len(un_raw)
    payload["meta"] = {
        "title": "知识图谱 · " + label,
        "sub": ("%d 个知识元%s · %d 个研究主题 · %d 个主题层 · %d 条正式关系 · %d 个连通块 · %d 个对端未建"
                % (len(payload["cards"]) - n_un,
                   ("（另有 %d 个未挂载）" % n_un) if n_un else "",
                   len(payload["topics"]), len(payload["themes"]),
                   sum(1 for e in payload["edges"] if e["k"] == "rel"),
                   g["stats"]["components"], len(blanks))),
        "bridges": ["%s —%s→ %s" % (b["from"], b["predicate"], b["to"]) for b in g["bridges"]],
        "pairing": g["stats"]["pairing"],
    }

    # —— 力导坐标：与 graph_force 同源，挂 fx/fy/fr，两套布局并存 ——
    fd = GF.force_of(payload)
    fn = {n["id"]: n for n in fd["nodes"]}

    def _put(obj, key):
        n = fn.get(key)
        if n:
            obj["fx"], obj["fy"], obj["fr"] = n["x"], n["y"], n["r"]

    _put(payload["domain"], "domain")
    for t in payload["themes"]:
        _put(t, "theme:" + t["id"])
    for t in payload["topics"]:
        _put(t, "topic:" + t["id"])
    for c in payload["cards"]:
        _put(c, c["id"])
    for b in payload["blanks"]:
        _put(b, "blank:" + b["id"])

    xs0 = min(n["x"] - n["r"] for n in fd["nodes"])
    ys0 = min(n["y"] - n["r"] for n in fd["nodes"])
    xs1 = max(n["x"] + n["r"] for n in fd["nodes"])
    ys1 = max(n["y"] + n["r"] for n in fd["nodes"])
    payload["force_bbox"] = {"x0": round(xs0, 1), "y0": round(ys0, 1),
                             "w": round(xs1 - xs0, 1), "h": round(ys1 - ys0, 1)}
    payload["force_layout"] = fd["layout"]
    payload["type_color"] = dict(GF.TYPE_COLOR)
    payload["type_color"]["__fallback__"] = GF.FALLBACK
    payload["meta"]["sub"] = payload["meta"]["sub"] + " · 一页两种读法：层级／力导"
    return payload



def nodes_by_ku(g: dict, ku: str) -> str:
    for n in g["nodes"]:
        if n["ku"] == ku:
            return n["slug"]
    return ""


def render_html(p: dict) -> str:
    return TEMPLATE.replace("__DATA__", json.dumps(p, ensure_ascii=False, separators=(",", ":"))) \
                   .replace("__TITLE__", p["meta"]["title"]) \
                   .replace("__SUB__", p["meta"]["sub"])


def js_syntax_ok(html: str) -> tuple[bool | None, str]:
    """用 node 过一遍内联脚本的语法。

    白屏是最难查的故障：HTML 打不开时不报错，只画布空白。
    装没装 node 都不影响生成（没装就跳过），装了就在落盘前拦一次。
    """
    node = shutil.which("node")
    if not node:
        return None, "未装 node，跳过脚本语法检查"
    m = re.search(r"<script>(.*)</script>", html, re.S)
    if not m:
        return False, "找不到内联脚本"
    fd, tmp = tempfile.mkstemp(suffix=".js")
    try:
        with open(fd, "w", encoding="utf-8") as fh:
            fh.write(m.group(1))
        r = subprocess.run([node, "--check", tmp], capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=60)
        return (r.returncode == 0,
                "语法通过" if r.returncode == 0 else (r.stderr or "").strip().splitlines()[-6:])
    finally:
        Path(tmp).unlink(missing_ok=True)


def write(html: str) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    OUT_HTML.write_text(html, encoding="utf-8", newline="\n")
    print("写出 %s  %s 字符" % (OUT_HTML.relative_to(ROOT), f"{len(html):,}"))


def check(html: str) -> int:
    if not OUT_HTML.exists():
        print("  ! 缺文件：%s" % OUT_HTML.relative_to(ROOT))
        return 1
    if OUT_HTML.read_text(encoding="utf-8") != html:
        print("  ! 内容不符：%s" % OUT_HTML.relative_to(ROOT))
        print("重跑 python graph_html.py")
        return 1
    print("1 个文件与图数据一致")
    return 0


TEMPLATE = r"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>__TITLE__</title>
<style>
:root{
  --ink:#1f2d3d; --muted:#6b7c8f; --faint:#9aa8b6; --line:#ccd8e4;
  --blue-d:#1f3a5f; --blue:#2f6fa8; --blue-l:#4b8fc4; --leaf:#4a90a4;
  --amber:#c07a1e; --bg:#fbfcfd; --panel:#fff;
}
*{box-sizing:border-box}
html,body{margin:0;height:100%;font:14px/1.6 -apple-system,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif;color:var(--ink);background:var(--bg)}
#app{display:flex;flex-direction:column;height:100%}
header{padding:14px 20px 10px;background:#fff;border-bottom:1px solid #e6edf4;flex:0 0 auto}
h1{margin:0;font-size:19px;letter-spacing:.3px}
.sub{margin:4px 0 10px;color:var(--muted);font-size:12px}
.tools{display:flex;align-items:center;gap:14px;flex-wrap:wrap}
input[type=search]{width:250px;padding:6px 10px;border:1px solid #d5e0ea;border-radius:6px;font-size:12.5px;outline:none;background:#fff}
input[type=search]:focus{border-color:var(--blue-l);box-shadow:0 0 0 3px rgba(75,143,196,.12)}
label.chk{display:inline-flex;align-items:center;gap:5px;font-size:12.5px;color:#41546a;cursor:pointer;user-select:none}
label.chk input{accent-color:var(--blue);margin:0}
button{padding:6px 12px;border:1px solid #d5e0ea;border-radius:6px;background:#fff;font-size:12.5px;color:#33475b;cursor:pointer}
button:hover{border-color:var(--blue-l);color:var(--blue)}
/* 一个开关两种读法：分段控件比两个链接更像「同一个东西的两种看法」 */
.seg{display:inline-flex;border:1px solid #d5e0ea;border-radius:6px;overflow:hidden;background:#fff}
.seg button{border:0;border-radius:0;padding:6px 13px;background:transparent;font-size:12.5px;color:#5d7085}
.seg button+button{border-left:1px solid #e3ebf3}
.seg button.on{background:var(--blue-d);color:#fff;font-weight:600}
.seg button.on:hover{color:#fff}
.seg button:hover{color:var(--blue)}
.legend{margin-top:9px;display:flex;gap:18px;flex-wrap:wrap;font-size:12px;color:var(--muted);align-items:center}
.legend i{display:inline-block;width:26px;height:0;border-top:1.5px solid #a9bccd;vertical-align:middle;margin-right:6px}
.legend i.rel{border-top:1.5px dashed #9db6cc}
.legend i.blank{border-top:1.5px dotted #c3ccd6}
.legend i.brg{border-top:1.5px solid var(--amber)}
.legend i.un{border-top:1.5px dotted #93a3b4}
main{flex:1 1 auto;display:flex;min-height:0;overflow:hidden}
#stage{flex:1 1 auto;min-width:0;position:relative;overflow:hidden;background:
  radial-gradient(circle at 1px 1px, #e8eef5 1px, transparent 0) 0 0/22px 22px, var(--bg)}
svg{width:100%;height:100%;display:block;cursor:grab}
svg.drag{cursor:grabbing}
aside{flex:0 0 330px;background:var(--panel);border-left:1px solid #e6edf4;overflow:auto;padding:18px}
aside h2{margin:0 0 8px;font-size:14.5px}
aside p{margin:0 0 10px;font-size:12.5px;color:#4a5c70;line-height:1.75}
aside .hint{font-size:12px;color:var(--faint);line-height:1.7}
.kv{display:grid;grid-template-columns:76px 1fr;gap:3px 8px;font-size:12.5px;margin:10px 0 14px}
.kv dt{color:var(--muted)}
.kv dd{margin:0;color:var(--ink);word-break:break-all}
.tag{display:inline-block;padding:1px 7px;margin:0 4px 4px 0;border-radius:10px;background:#eef4f9;color:#3a628a;font-size:11.5px}
.rels{border-top:1px solid #eef2f7;margin-top:6px;padding-top:8px}
.rels h3{font-size:12.5px;margin:8px 0 6px;color:var(--muted);font-weight:600}
.rel{display:block;width:100%;text-align:left;border:0;background:none;padding:4px 6px;border-radius:5px;font-size:12px;color:#33475b;cursor:pointer;line-height:1.5}
.rel:hover{background:#f2f7fb;color:var(--blue)}
.rel .p{color:var(--blue);font-family:ui-monospace,Consolas,monospace;font-size:11.5px}
/* —— 图形元素 —— */
.edge-struct{stroke:#c9d6e2;stroke-width:1;fill:none}
.edge-rel{stroke:#a8bfd3;stroke-width:.85;stroke-dasharray:3 3;fill:none;opacity:.34}
.edge-blank{stroke:#c3ccd6;stroke-width:.9;stroke-dasharray:1.5 3;fill:none;opacity:.65}
.edge-brg{stroke:var(--amber);stroke-width:1.1;stroke-dasharray:none;fill:none;opacity:.55}
.node{cursor:pointer}
.node text{pointer-events:none;user-select:none}
.box{stroke-width:0}
.dom .box{fill:var(--blue-d)}
.th .box{fill:var(--blue)}
.tp .box{fill:var(--blue-l)}
.dom text{fill:#fff;font-size:14.5px;font-weight:600}
.th text{fill:#fff;font-size:13px;font-weight:600}
.tp text{fill:#fff;font-size:11.5px}
.card .dot{fill:var(--leaf);stroke:#fff;stroke-width:1.2}
.card text{fill:#3a4c60;font-size:10.5px}
/* 161 张卡挤在一屏里，缩到底时卡名只有 3px——不是信息，是噪点。
   所以两种读法统一：缩够近了才画卡名；勾「卡片标签」可以强制全开。 */
svg:not(.zoomed) .card text,svg:not(.zoomed) .blank text{opacity:0;transition:opacity .12s}
svg.zoomed .card text,svg.zoomed .blank text,
svg.lab .card text,svg.lab .blank text,
.node.lit text,.node.sel text,.node.hit text{opacity:1}
.blank .dot{fill:#fff;stroke:var(--faint);stroke-width:1.2;stroke-dasharray:2 1.6}
.blank text{fill:var(--faint);font-size:10px;font-style:italic}
.band{fill:none;stroke:#e2eaf2;stroke-width:1;stroke-dasharray:6 5}
.bandlab{fill:#8695a6;font-size:12px;font-weight:600}
.hide-struct .edge-struct,.hide-rel .edge-rel,.hide-blank .edge-blank,.hide-brg .edge-brg{display:none}
svg.focus .node{opacity:.14}
svg.focus .node.lit{opacity:1}
svg.focus .edge-struct,svg.focus .edge-rel{opacity:.05}
svg.focus .edge-rel.lit,svg.focus .edge-struct.lit{opacity:.95;stroke:var(--blue);stroke-width:1.2}
svg.focus .edge-brg.lit{opacity:1}
.node.sel .box{stroke:#1f2d3d;stroke-width:2.5;stroke-opacity:.6}
.node.sel .dot{r:6;stroke:#1f2d3d;stroke-width:2.4}
.node.un .dot{fill:#fff;stroke:#93a3b4;stroke-width:1.3}
.node.un text{fill:#7c8b9c;font-style:italic}
.warn{color:#8a5a12;font-weight:600}
.node.sel .dot{stroke:#1f2d3d;stroke-width:2;stroke-opacity:.6}
.node.hit .box{stroke:var(--amber);stroke-width:3;stroke-opacity:1}
.card.hit .dot,.blank.hit .dot{fill:var(--amber);stroke:#fff}
.card.hit text{fill:#8a5a12;font-weight:600}
.count{font-size:11.5px;color:var(--faint)}
select{padding:6px 8px;border:1px solid #d5e0ea;border-radius:6px;font-size:12.5px;background:#fff;color:#33475b;outline:none;cursor:pointer}
select:focus{border-color:var(--blue-l)}
button.active{border-color:var(--amber);color:var(--amber);background:#fdf6ec}
/* 过滤／路径高亮用 display 而非 opacity，避免与 svg.focus 的淡化规则抢优先级 */
.node.off{display:none}
.edge-struct.off,.edge-rel.off,.edge-blank.off,.edge-brg.off{display:none}
.node.path .dot{fill:var(--amber);stroke:#8a5a12}
.card.path text,.blank.path text{fill:#8a5a12;font-weight:600}
.edge-rel.path{stroke:var(--amber);stroke-width:1.6;stroke-dasharray:none;opacity:.85}
.desc{margin:2px 0 10px;font-size:12.5px;color:#3c4f63;line-height:1.72}
.dis{margin:0 0 10px;font-size:12px;color:var(--muted);line-height:1.6}
/* —— 力导读法（svg.force）：同一批节点换成圆点排布 —— */
.modehint{margin:6px 0 0;font-size:12px;color:#7b8b9c}
svg.force .node text{paint-order:stroke;stroke:#fbfcfd;stroke-width:2.6px;stroke-linejoin:round}
svg.force .dom .dot{fill:var(--blue-d)}
svg.force .th .dot{fill:var(--blue)}
svg.force .tp .dot{fill:var(--blue-l)}
svg.force .dom text{fill:#fff;font-size:13px;font-weight:600;stroke:none}
svg.force .th text{fill:#1f3a5f;font-size:12.5px;font-weight:600}
svg.force .tp text{fill:#2c5a86;font-size:10.5px;font-weight:600}
svg.force .card text{fill:#3a4c60;font-size:10px}
svg.force .blank text{fill:var(--faint);font-size:10px;font-style:italic}
svg.force .node.sel .dot{stroke:#1f2d3d;stroke-width:2.2;stroke-opacity:.7}
svg.force .node.sel text{fill:#1f2d3d;font-weight:600}
svg.force .node.un .dot{fill:#dde6ee;stroke:#7f93a6;stroke-width:1.2;stroke-dasharray:2.4 1.8}
svg.force .blank .dot{fill:#fff;stroke:var(--faint);stroke-width:1.2;stroke-dasharray:2 1.6}
svg.force .edge-rel{opacity:.4}
</style>
</head>
<body>
<div id="app">
  <header>
    <h1>__TITLE__</h1>
    <p class="sub">__SUB__</p>
    <div class="tools">
      <input id="q" type="search" placeholder="搜索知识元、主题、类型或谓词">
      <label class="chk"><input type="checkbox" data-layer="struct" checked>主题层级</label>
      <label class="chk"><input type="checkbox" data-layer="rel" checked>正式关系</label>
      <label class="chk"><input type="checkbox" data-layer="blank" checked>对端未建</label>
      <label class="chk"><input type="checkbox" data-layer="brg" checked>桥边</label>
      <label class="chk" title="力导模式下卡片标签默认隐藏，缩放或勾选后显示"><input type="checkbox" id="lab">卡片标签</label>
      <select id="ftype" title="按类型过滤知识元"><option value="">全部类型</option></select>
      <select id="fpred" title="按谓词过滤关系"><option value="">全部谓词</option></select>
      <button id="pathbtn" title="点两个知识元，找最短关系链">最短路径</button>
      <button id="reset">重置视图</button>
      <div class="seg" id="seg" role="group" aria-label="布局读法">
        <button data-mode="tree" class="on" title="按归属排：域 › 题 › 簇 › 卡">层级</button>
        <button data-mode="force" title="按关系排：有什么关系就被拉成什么样">力导</button>
      </div>
      <span class="count" id="count"></span>
    </div>
    <div class="legend">
      <span><i></i>主题层级（域 › 题 › 簇 › 卡）</span>
      <span><i class="rel"></i>正式关系（卡片写的谓词）</span>
      <span><i class="blank"></i>对端未建</span>
      <span><i class="brg"></i>桥边（拆掉就断）</span>
      <span><i class="un"></i>未挂载（还没归簇）</span>
      <span>拖动平移 · 滚轮缩放 · 点击节点看判据</span>
    </div>
    <p class="modehint" id="modehint"></p>
  </header>
  <main>
    <div id="stage">
      <svg id="canvas">
        <g id="vp">
          <g id="g-struct"></g>
          <g id="g-rel"></g>
          <g id="g-blank"></g>
          <g id="g-nodes"></g>
        </g>
      </svg>
    </div>
    <aside id="panel"></aside>
  </main>
</div>
<script>
const D = __DATA__;
const SVG = document.getElementById('canvas'), VP = document.getElementById('vp');
const NS = 'http://www.w3.org/2000/svg';
const el = (t, a, p) => { const n = document.createElementNS(NS, t);
  for (const k in (a || {})) n.setAttribute(k, a[k]); if (p) p.appendChild(n); return n; };
const box = (n, g) => {
  const r = el('rect', {x: n.x - n.w / 2, y: n.y - n.h / 2, width: n.w, height: n.h, rx: n.h / 2.6, class: 'box'}, g);
  r.dataset.node = 1; return r;
};
const texts = (n, g, root) => {
  const ls = n.lines || [n.zh];
  const y0 = n.y - (ls.length - 1) * 6.2 + 4;
  ls.forEach((s, i) => el('text', {x: n.x, y: y0 + i * 12.4, 'text-anchor': 'middle'}, g).textContent = s);
};

const pos = {};                       // id -> 画边用的当前坐标
const byId = {};
const E = {struct: [], rel: [], blank: []};
let MODE = 'tree';                    // 'tree' 层级 / 'force' 力导
let lastSel = null;

// 同一份数据两套坐标：层级是排出来的（x/y），力导是算出来的（fx/fy）。
// 取哪套只看 MODE——所以筛选、搜索、面板、深链在两种读法下走的是同一条路。
const at = n => (MODE === 'force' && n.fx !== undefined) ? {x: n.fx, y: n.fy} : {x: n.x, y: n.y};

function clearStage() {
  ['g-struct', 'g-rel', 'g-blank', 'g-nodes'].forEach(id => {
    const g = document.getElementById(id);
    while (g.firstChild) g.removeChild(g.firstChild);
  });
  E.struct.length = E.rel.length = E.blank.length = 0;
  Object.keys(pos).forEach(k => delete pos[k]);
  Object.keys(byId).forEach(k => delete byId[k]);
}

function draw() {
  clearStage();
  const gS = document.getElementById('g-struct'),
        gR = document.getElementById('g-rel'),
        gB = document.getElementById('g-blank'),
        gN = document.getElementById('g-nodes');
  const F = MODE === 'force';
  SVG.classList.toggle('force', F);

  // 领域
  D.domain.lines = [D.domain.zh];
  const dp = at(D.domain);
  pos.domain = Object.assign({}, D.domain, {x: dp.x, y: dp.y});
  const gd = el('g', {class: 'node dom', 'data-id': 'domain'}, gN);
  if (F) {
    el('circle', {cx: dp.x, cy: dp.y, r: D.domain.fr || 30, class: 'dot'}, gd);
    el('text', {x: dp.x, y: dp.y + 4.5, 'text-anchor': 'middle'}, gd).textContent = D.domain.zh;
  } else { box(D.domain, gd); texts(D.domain, gd); }
  byId.domain = {kind: 'domain', d: D.domain};

  // 主题
  D.themes.forEach(t => {
    t.lines = [t.zh];
    const p = at(t);
    pos['theme:' + t.id] = Object.assign({}, t, {x: p.x, y: p.y});
    const g = el('g', {class: 'node th', 'data-id': 'theme:' + t.id}, gN);
    if (F) {
      el('circle', {cx: p.x, cy: p.y, r: t.fr || 19, class: 'dot'}, g);
      el('text', {x: p.x, y: p.y - (t.fr || 19) - 6, 'text-anchor': 'middle'}, g).textContent = t.zh;
    } else { box(t, g); texts(t, g); }
    byId['theme:' + t.id] = {kind: 'theme', d: t};
  });
  // 簇
  D.topics.forEach((t, i) => {
    const p = at(t);
    pos['topic:' + t.id] = Object.assign({}, t, {x: p.x, y: p.y});
    const g = el('g', {class: 'node tp', 'data-id': 'topic:' + t.id}, gN);
    if (F) {
      el('circle', {cx: p.x, cy: p.y, r: t.fr || 12, class: 'dot'}, g);
      // 簇挨得近，标签一上一下错开，能少一半压字
      const r0 = t.fr || 12, dy = (i % 2 ? r0 + 13 : -(r0 + 5));
      el('text', {x: p.x, y: p.y + dy, 'text-anchor': 'middle'}, g).textContent = t.zh;
    } else { box(t, g); texts(t, g); }
    byId['topic:' + t.id] = {kind: 'topic', d: t};
  });
  // 卡
  D.cards.forEach(c => {
    const p = at(c);
    pos[c.id] = Object.assign({}, c, {x: p.x, y: p.y});
    const g = el('g', {class: 'node card' + (c.un ? ' un' : ''), 'data-id': c.id}, gN);
    if (F) {
      // 圆点大小和颜色是这张卡的「类型 × 连接数」，圆点本身就是读数，别统一成小球
      const dot = el('circle', {cx: p.x, cy: p.y, r: c.fr || 5, class: 'dot'}, g);
      if (!c.un) dot.setAttribute('style', 'fill:' + (D.type_color[c.type] || '#8d9aa8'));
      el('text', {x: p.x, y: p.y - (c.fr || 5) - 4, 'text-anchor': 'middle'}, g).textContent = c.s;
    } else {
      el('circle', {cx: c.x, cy: c.y, r: 4.2, class: 'dot'}, g);
      const y0 = c.y + 15.5;
      c.lines.forEach((s, i) => el('text', {x: c.x, y: y0 + i * 12, 'text-anchor': 'middle'}, g).textContent = s);
    }
    byId[c.id] = {kind: 'card', d: c};
  });
  // 空节点（对端未建卡）
  D.blanks.forEach(b => {
    const p = at(b);
    pos['blank:' + b.id] = Object.assign({}, b, {x: p.x, y: p.y});
    const g = el('g', {class: 'node blank', 'data-id': 'blank:' + b.id}, gN);
    if (F) {
      el('circle', {cx: p.x, cy: p.y, r: b.fr || 5, class: 'dot'}, g);
      el('text', {x: p.x, y: p.y - (b.fr || 5) - 4, 'text-anchor': 'middle'}, g).textContent = b.s;
    } else {
      el('circle', {cx: b.x, cy: b.y, r: 3.4, class: 'dot'}, g);
      b.lines.forEach((s, i) => el('text', {x: b.x, y: b.y + 14 + i * 10.5, 'text-anchor': 'middle'}, g).textContent = s);
    }
    byId['blank:' + b.id] = {kind: 'blank', d: b};
  });

  // 图例带：层级图才有这两条带；力导里「未挂载」是被挤到外圈，不是排在末尾
  if (!F) {
    if (D.un && D.un.n) {
      const yu = D.un.y - 34;
      el('line', {x1: D.size.w * .02, y1: yu + 18, x2: D.size.w * .98, y2: yu + 18, class: 'band'}, gB);
      el('text', {x: D.size.w * .02, y: yu, class: 'bandlab'}, gB)
        .textContent = '尚未挂载主题（' + D.un.n + '）——卡在库里，还没有归到任何簇';
    }
    if (D.blanks.length) {
      const yb = D.blanks[0].y - 34;
      el('line', {x1: D.size.w * .02, y1: yb + 18, x2: D.size.w * .98, y2: yb + 18, class: 'band'}, gB);
      el('text', {x: D.size.w * .02, y: yb, class: 'bandlab'}, gB)
        .textContent = '对端未建卡（' + D.blanks.length + '）——卡片里写了，库里还没有这张';
    }
  }

  // 边
  const link = (p, s, t) => { p.dataset.s = s; p.dataset.t = t; return p; };
  if (F) {
    // 力导里两点之间就是一条线：位置本身已经表达了关系，再画曲线是装饰
    D.struct.forEach(s => {
      const a = pos[s.s], b = pos[s.t];
      if (!a || !b) return;
      const p = link(el('path', {d: `M${a.x},${a.y} L${b.x},${b.y}`, class: 'edge-struct'}, null), s.s, s.t);
      gS.appendChild(p); E.struct.push(p);
    });
    D.edges.forEach(e => {
      const a = pos[e.s], b = pos[e.t];
      if (!a || !b) return;
      const cls = 'edge-' + (e.k === 'blank' ? 'blank' : (e.br ? 'brg' : 'rel'));
      const p = link(el('path', {d: `M${a.x},${a.y} L${b.x},${b.y}`, class: cls, 'data-p': e.p}, null), e.s, e.t);
      (e.k === 'blank' ? gB : gR).appendChild(p);
      (e.k === 'blank' ? E.blank : E.rel).push(p);
    });
  } else {
    const edge = (a, b, cls) => {
      if (!a || !b) return null;
      const y1 = a.y + (a.h ? a.h / 2 : 6), y2 = b.y - (b.h ? b.h / 2 : 6);
      if (y1 >= y2) return null;
      return el('path', {d: `M${a.x},${y1} L${b.x},${y2}`, class: cls}, null);
    };
    D.struct.forEach(s => {
      const p = edge(pos[s.s], pos[s.t], 'edge-struct');
      if (p) { link(p, s.s, s.t); gS.appendChild(p); E.struct.push(p); }
    });
    D.edges.forEach(e => {
      const a = pos[e.s], b = pos[e.t];
      if (!a || !b) return;
      const cls = 'edge-' + (e.k === 'blank' ? 'blank' : (e.br ? 'brg' : 'rel'));
      const dx = b.x - a.x, dy = b.y - a.y;
      const sag = Math.abs(dx) * .12 + 26;
      const p = link(el('path', {d: `M${a.x},${a.y + 5} C${a.x + dx * .15},${a.y + sag} ${b.x - dx * .15},${b.y - sag} ${b.x},${b.y - 5}`,
        class: cls, 'data-p': e.p}, null), e.s, e.t);
      (e.k === 'blank' ? gB : gR).appendChild(p);
      (e.k === 'blank' ? E.blank : E.rel).push(p);
    });
  }

  fit();
}

// —— 平移缩放 ——
let K = 1, TX = 0, TY = 0;
const apply = () => {
  VP.setAttribute('transform', `translate(${TX},${TY}) scale(${K})`);
  // 层级图缩到底也有 10.5px 的字，但 161 张卡铺下来实际只有 3px——所以门槛比力导低，
  // 放大约一倍就把卡名放出来；力导里节点更散，要放到 1.45 倍才不互相压字。
  SVG.classList.toggle('zoomed', K > (MODE === 'force' ? 1.45 : .85));
};
function fit() {
  const r = SVG.getBoundingClientRect();
  const pad = 18;
  const b = MODE === 'force' ? D.force_bbox : {x0: 0, y0: 0, w: D.size.w, h: D.size.h};
  K = Math.min((r.width - pad * 2) / b.w, (r.height - pad * 2) / b.h);
  K = Math.max(MODE === 'force' ? .1 : .28, Math.min(1, K));
  TX = (r.width - b.w * K) / 2 - b.x0 * K;
  TY = (r.height - b.h * K) * (MODE === 'force' ? .5 : .4) - b.y0 * K;
  apply();
}

let drag = null;
SVG.addEventListener('mousedown', e => { drag = {x: e.clientX - TX, y: e.clientY - TY}; SVG.classList.add('drag'); });
window.addEventListener('mousemove', e => { if (!drag) return; TX = e.clientX - drag.x; TY = e.clientY - drag.y; apply(); });
window.addEventListener('mouseup', () => { drag = null; SVG.classList.remove('drag'); });
SVG.addEventListener('wheel', e => {
  e.preventDefault();
  const r = SVG.getBoundingClientRect();
  const mx = e.clientX - r.left, my = e.clientY - r.top;
  const k2 = Math.max(.25, Math.min(3.2, K * (e.deltaY < 0 ? 1.12 : .89)));
  TX = mx - (mx - TX) * (k2 / K); TY = my - (my - TY) * (k2 / K); K = k2; apply();
}, {passive: false});

// —— 高亮 ——
function clearLit() {
  SVG.classList.remove('focus');
  document.querySelectorAll('.node').forEach(n => n.classList.remove('lit'));
  [...E.struct, ...E.rel, ...E.blank].forEach(p => p.classList.remove('lit'));
}
function light(id) {
  clearLit(); SVG.classList.add('focus');
  const n = document.querySelector(`.node[data-id="${CSS.escape(id)}"]`);
  if (n) n.classList.add('lit');
  [...E.struct, ...E.rel, ...E.blank].forEach(p => {
    if (p.dataset.s === id || p.dataset.t === id) {
      p.classList.add('lit');
      const other = p.dataset.s === id ? p.dataset.t : p.dataset.s;
      const on = document.querySelector(`.node[data-id="${CSS.escape(other)}"]`);
      if (on) on.classList.add('lit');
    }
  });
  // 结构上父级也要亮，否则点一张卡看不到它归在哪
  const parent = {topic: null};
  const n2 = byId[id];
  if (n2 && n2.kind === 'card') { addLit('topic:' + n2.d.topic); addLit('theme:' + n2.d.theme); addLit('domain'); }
  if (n2 && n2.kind === 'topic') { addLit('theme:' + n2.d.theme); addLit('domain'); }
  if (n2 && n2.kind === 'theme') addLit('domain');
  function addLit(k) {
    const e = document.querySelector(`.node[data-id="${CSS.escape(k)}"]`);
    if (e) e.classList.add('lit');
    [...E.struct].forEach(p => { if (p.dataset.t === k) p.classList.add('lit'); });
  }
}

// —— 右栏 ——
const P = document.getElementById('panel');
const ST = {unverified: '未核实', source_backed: '单源有据', partially_verified: '多源印证', externally_verified: '人工核实'};
const CF = {low: '低', medium: '中', high: '高'};
function home() {
  P.innerHTML = `<h2>选择一个节点</h2>
  <p>这张图有四层，只有最下一层是事实：<b>知识元</b>是卡片，源内确有；上面三层是把卡片按规则归位得到的
  （<code>runtime/inputs/structure.json</code>），换规则就换结构，它们不代表作者说过什么。</p>
  <p>实线是层级，虚线是卡片自己写的关系谓词。虚线不对应主张，也不保证双向——一条边只说明
  某张卡的「## 关系」表里有这一行。</p>
  <p class="hint">共 ${D.cards.length} 张卡、${D.edges.filter(e => e.k === 'rel').length} 条正式关系、
  ${D.blanks.length} 个对端未建。点任一节点看它的判据；滚轮缩放，拖动平移。</p>
  <p class="hint">右上角「层级／力导」是同一份数据的两种排法：左边按归属排，右边按关系排。
  换读法时，选中的卡、搜过的词、筛过的类型都跟着走。</p>`;
}
function relRows(id) {
  const out = D.edges.filter(e => e.s === id), inn = D.edges.filter(e => e.t === id);
  const row = (e, dir) => {
    const other = dir === 'out' ? e.t : e.s;
    const nm = (byId[other] && (byId[other].d.s || byId[other].d.zh || byId[other].d.title)) || other;
    return `<button class="rel" data-go="${other}"><span class="p">${dir === 'out' ? '→' : '←'} ${e.p}</span>
      ${dir === 'out' ? '' : '来自 '}${nm}${e.k === 'blank' ? '（未建卡）' : ''}</button>`;
  };
  return out.map(e => row(e, 'out')).join('') + inn.map(e => row(e, 'in')).join('');
}
function show(id) {
  const n = byId[id]; if (!n) return home();
  lastSel = id;
  document.querySelectorAll('.node.sel').forEach(x => x.classList.remove('sel'));
  const g = document.querySelector(`.node[data-id="${CSS.escape(id)}"]`); if (g) g.classList.add('sel');
  const d = n.d;
  let h = '';
  if (n.kind === 'card') {
    const tp = D.topics.find(t => t.id === d.topic), th = D.themes.find(t => t.id === d.theme);
    h = `<h2>${d.t}</h2>
    <div class="kv">
      <dt>标识</dt><dd>${d.id}</dd>
      <dt>类型</dt><dd>${D.types[d.type] || d.type}${d.sub ? ' · ' + d.sub : ''}</dd>${d.en ? `<dt>原名</dt><dd>${d.en}</dd>` : ''}${d.aliases && d.aliases.length ? `<dt>别名</dt><dd>${d.aliases.join('、')}</dd>` : ''}
      <dt>归位</dt><dd>${d.un ? '<span class="warn">未挂载</span> — 没有 Topic 规则命中它的类型／子类' : (th ? th.zh : '') + ' › ' + (tp ? tp.zh : '')}</dd>
      <dt>证据</dt><dd>${ST[d.st] || d.st}（confidence ${CF[d.cf] || d.cf}）</dd>
      <dt>规模</dt><dd>${d.cl} 条陈述 · ${d.ev} 条证据</dd>
      <dt>连接</dt><dd>${d.in} 入 · ${d.out} 出 · 连通块 ${d.comp || '—'}</dd>
    </div>
    ${d.desc ? `<p class="desc">${d.desc}</p>` : ''}${d.dis ? `<p class="dis">消歧 · ${d.dis}</p>` : ''}
    ${d.tags && d.tags.length ? '<div>' + d.tags.map(t => `<span class="tag">${t}</span>`).join('') + '</div>' : ''}
    <div class="rels"><h3>关系（卡片自己写的）</h3>${relRows(d.id) || '<p class="hint">未写关系。</p>'}</div>`;
  } else if (n.kind === 'topic') {
    const th = D.themes.find(t => t.id === d.theme);
    h = `<h2>${d.zh}</h2>
    <div class="kv">
      <dt>层级</dt><dd>${th ? th.zh : ''} › 本簇</dd>
      <dt>卡数</dt><dd>${d.n}</dd>
      <dt>规则</dt><dd>类型 + 子类 + 标签的合取（见 structure.json）</dd>
    </div>
    <p>${d.note || ''}</p>
    <p class="hint">这一层是归位，不是断言：同一批卡换了规则就会换簇。</p>`;
  } else if (n.kind === 'theme') {
    h = `<h2>${d.zh}</h2>
    <div class="kv"><dt>卡数</dt><dd>${d.n}</dd><dt>下辖</dt><dd>${d.topics.map(t => (D.topics.find(x => x.id === t) || {}).zh).filter(Boolean).join('、')}</dd></div>
    <p>${d.note || ''}</p>`;
  } else if (n.kind === 'blank') {
    h = `<h2>${d.t}</h2>
    <div class="kv">
      <dt>标识</dt><dd>${d.ku}</dd>
      <dt>状态</dt><dd>对端未建卡：卡片写了这个端点，库里还没有它</dd>
      <dt>来自</dt><dd>${d.froms.join('、') || '—'}</dd>
    </div>
    <p>不是内容缺口，是建卡缺口。补卡之前，这条边的另一端是空的，图的连通性也因此断开。</p>`;
  } else {
    h = `<h2>${d.zh} · ${d.chapter}</h2>
    <div class="kv"><dt>问题</dt><dd>${d.question}</dd>
    <dt>规模</dt><dd>${D.cards.length} 卡 · ${D.topics.length} 簇 · ${D.themes.length} 题</dd></div>
    <p class="hint">域层是这份语料的范围声明，不是知识本身。</p>`;
  }
  P.innerHTML = h;
  P.querySelectorAll('[data-go]').forEach(b => b.onclick = () => { show(b.dataset.go); light(b.dataset.go); });
}
P.onclick = e => { const b = e.target.closest('[data-go]'); if (b) { show(b.dataset.go); light(b.dataset.go); } };

SVG.addEventListener('click', e => { if (e.target === SVG) { clearLit(); document.querySelectorAll('.node.sel').forEach(x => x.classList.remove('sel')); home(); } });

document.querySelectorAll('[data-layer]').forEach(c => {
  c.onchange = () => SVG.classList.toggle('hide-' + c.dataset.layer, !c.checked);
});
document.getElementById('reset').onclick = () => {
  document.getElementById('q').value = '';
  FT.value = ''; FP.value = ''; applyFilters();
  pathMode = false; pathFrom = null; clearPath();
  document.getElementById('pathbtn').classList.remove('active');
  document.querySelectorAll('[data-layer]').forEach(c => { c.checked = true; SVG.classList.remove('hide-' + c.dataset.layer); });
  document.querySelectorAll('.node').forEach(n => n.classList.remove('hit', 'sel'));
  clearLit(); fit(); home(); document.getElementById('count').textContent = '';
  try { history.replaceState(null, '', location.pathname); } catch (e) {}
};

const Q = document.getElementById('q');
Q.addEventListener('input', () => {
  const q = Q.value.trim().toLowerCase();
  document.querySelectorAll('.node').forEach(n => n.classList.remove('hit'));
  if (!q) { document.getElementById('count').textContent = ''; return; }
  const hit = new Set();
  const add = id => { const g = document.querySelector(`.node[data-id="${CSS.escape(id)}"]`); if (g) { g.classList.add('hit'); hit.add(id); } };
  D.cards.forEach(c => {
    const hay = [c.id, c.t, c.type, c.sub, (c.tags || []).join(' '), (c.aliases || []).join(' '), c.desc].join(' ').toLowerCase();
    if (hay.includes(q)) add(c.id);
  });
  D.topics.forEach(t => { if ((t.zh + t.note).toLowerCase().includes(q)) add('topic:' + t.id); });
  D.themes.forEach(t => { if ((t.zh + (t.note || '')).toLowerCase().includes(q)) add('theme:' + t.id); });
  D.blanks.forEach(b => { if ((b.t + b.ku).toLowerCase().includes(q)) add('blank:' + b.id); });
  D.edges.forEach(e => { if (e.p.includes(q)) { add(e.s); add(e.t); } });
  document.getElementById('count').textContent = '匹配 ' + hit.size + ' 个节点';
});
Q.addEventListener('keydown', e => { if (e.key === 'Escape') { Q.value = ''; Q.dispatchEvent(new Event('input')); } });

// —— 类型 / 谓词过滤 ——
const FT = document.getElementById('ftype'), FP = document.getElementById('fpred');
D.type_filter.forEach(([t, n]) => FT.appendChild(new Option((D.types[t] || t) + ' · ' + n, t)));
D.predicates.forEach(([p, n]) => FP.appendChild(new Option(p + ' · ' + n, p)));
function nodeOff(id) {
  const n = document.querySelector(`.node[data-id="${CSS.escape(id)}"]`);
  return !!(n && n.classList.contains('off'));
}
function applyFilters() {
  const ty = FT.value, pr = FP.value;
  document.querySelectorAll('.node').forEach(n => n.classList.remove('off'));
  [...E.struct, ...E.rel, ...E.blank].forEach(p => p.classList.remove('off'));
  if (ty) {
    D.cards.forEach(c => { if (c.type !== ty) { const n = document.querySelector(`.node[data-id="${CSS.escape(c.id)}"]`); if (n) n.classList.add('off'); } });
    D.blanks.forEach(b => { const n = document.querySelector(`.node[data-id="blank:${CSS.escape(b.id)}"]`); if (n) n.classList.add('off'); });
  }
  [...E.rel, ...E.blank].forEach(p => {
    if (pr && p.dataset.p !== pr) p.classList.add('off');
    else if (ty && (nodeOff(p.dataset.s) || nodeOff(p.dataset.t))) p.classList.add('off');
  });
  [...E.struct].forEach(p => { if (ty && nodeOff(p.dataset.t)) p.classList.add('off'); });
}
FT.onchange = applyFilters;
FP.onchange = applyFilters;

// —— 最短路径 ——
let pathMode = false, pathFrom = null;
document.getElementById('pathbtn').onclick = function () {
  pathMode = !pathMode; pathFrom = null;
  this.classList.toggle('active', pathMode);
  clearPath();
  if (pathMode) P.innerHTML = '<h2>最短路径</h2><p>点一个知识元作起点，再点一个作终点，看两者之间最短的正式关系链（未建卡的端点不计入）。</p>';
};
function clearPath() {
  document.querySelectorAll('.node.path').forEach(n => n.classList.remove('path'));
  [...E.rel].forEach(p => p.classList.remove('path'));
  SVG.classList.remove('focus');
}
function pathClick(id) {
  if (!byId[id] || byId[id].kind !== 'card') return;
  if (!pathFrom) { pathFrom = id; clearPath(); litPathNode(id); return; }
  if (pathFrom === id) { clearPath(); pathFrom = null; P.innerHTML = '<h2>最短路径</h2><p>已取消。</p>'; return; }
  renderPath(shortestPath(pathFrom, id), pathFrom, id);
  pathFrom = null;
}
function shortestPath(a, b) {
  const adj = {};
  D.edges.forEach(e => { if (e.k !== 'rel') return;
    (adj[e.s] = adj[e.s] || []).push({to: e.t, p: e.p});
    (adj[e.t] = adj[e.t] || []).push({to: e.s, p: e.p}); });
  const prev = {[a]: null}, q = [a];
  while (q.length) {
    const u = q.shift();
    if (u === b) break;
    (adj[u] || []).forEach(v => { if (!(v.to in prev)) { prev[v.to] = {from: u, p: v.p}; q.push(v.to); } });
  }
  if (!(b in prev)) return null;
  const nodes = [b]; let cur = b;
  while (cur !== a) { cur = prev[cur].from; nodes.unshift(cur); }
  const steps = [];
  for (let i = 0; i < nodes.length - 1; i++) steps.push({s: nodes[i], t: nodes[i + 1], p: prev[nodes[i + 1]].p});
  return {nodes, steps};
}
function litPathNode(id) {
  const n = document.querySelector(`.node[data-id="${CSS.escape(id)}"]`);
  if (n) n.classList.add('path');
}
function renderPath(res, a, b) {
  clearPath();
  const name = id => byId[id] && byId[id].d ? (byId[id].d.t || byId[id].d.zh || id) : id;
  if (!res) { P.innerHTML = `<h2>无路径</h2><p>${name(a)} 与 ${name(b)} 之间没有正式关系相连（可能隔着未建卡的端点）。</p>`; return; }
  SVG.classList.add('focus');
  res.nodes.forEach(litPathNode);
  res.steps.forEach(st => {
    const e = [...E.rel].find(p => p.dataset.s === st.s && p.dataset.t === st.t && p.dataset.p === st.p);
    if (e) e.classList.add('path');
  });
  const rows = res.steps.map(st => `${name(st.s)} <span class="p">—${st.p}→</span> ${name(st.t)}`).join('<br>');
  P.innerHTML = `<h2>最短路径 · ${res.steps.length} 步</h2><p style="line-height:1.9">${rows}</p><p class="hint">${res.nodes.length} 个节点。琥珀色为路径边。</p>`;
}

// —— 交互绑定（每次 draw() 之后都要绑一遍：节点是重建的，旧监听随旧元素一起没了）——
function bindNodes() {
  document.querySelectorAll('.node').forEach(n => {
    const id = n.dataset.id;
    n.addEventListener('mouseenter', () => light(id));
    n.addEventListener('mouseleave', () => { const s = document.querySelector('.node.sel');
      if (s) light(s.dataset.id); else clearLit(); });
    n.addEventListener('click', ev => { ev.stopPropagation(); if (pathMode) return pathClick(id); go(id, true); });
  });
}

// —— 一个开关，两种读法 ——
const SEG = document.getElementById('seg');
const HINT = document.getElementById('modehint');
const HINTS = {
  tree: '层级：按归属排——域 › 题 › 簇 › 卡，位置是排版定的 · 滚轮放大显示卡名',
  force: '力导：按关系排——被关系拉住的靠得近，没关系自己飘在外圈 · 滚轮放大显示卡名',
};
function syncSeg() {
  SEG.querySelectorAll('button').forEach(b => b.classList.toggle('on', b.dataset.mode === MODE));
  HINT.textContent = HINTS[MODE];
}
function setMode(m) {
  if (m === MODE) return;
  MODE = m;
  // 切换前抓住「当前看的是哪张卡、搜的什么、筛了什么」，切换后原样恢复——
  // 否则一按按钮结论就丢了，人只会把它当成两个页面。
  const q = Q.value, ty = FT.value, pr = FP.value;
  pathMode = false; pathFrom = null;
  document.getElementById('pathbtn').classList.remove('active');
  draw();
  bindNodes();
  FT.value = ty; FP.value = pr; applyFilters();
  if (q) { Q.value = q; Q.dispatchEvent(new Event('input')); }
  if (lastSel && byId[lastSel]) { show(lastSel); light(lastSel); } else clearLit();
  syncSeg();
  try {
    history.replaceState(null, '', lastSel ? '#' + (m === 'force' ? 'force/' : '') + encodeURIComponent(lastSel) : location.pathname);
  } catch (e) {}
}
SEG.onclick = e => { const b = e.target.closest('button[data-mode]'); if (b) setMode(b.dataset.mode); };
document.getElementById('lab').onchange = e => SVG.classList.toggle('lab', e.target.checked);

// 深链：#卡 id，或 #force/卡 id（带模式的链接可以直接发人）
function go(id, push) {
  if (!byId[id]) return;
  lastSel = id;
  show(id); light(id);
  if (push) history.replaceState(null, '', '#' + (MODE === 'force' ? 'force/' : '') + encodeURIComponent(id));
}
const H0 = decodeURIComponent(location.hash.slice(1));
const H0force = H0.startsWith('force/');
if (H0force) MODE = 'force';
draw(); bindNodes(); syncSeg(); home();
if (H0) go(H0force ? H0.slice(6) : H0, false);
</script>
</body>
</html>
"""


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    payload = build_doc()
    html = render_html(payload)
    ok, msg = js_syntax_ok(html)
    if ok is False:
        print("  ! 内联脚本语法错误，未写文件：")
        for ln in (msg if isinstance(msg, list) else [msg]):
            print("    " + str(ln))
        return 1
    if a.check:
        return check(html)
    write(html)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
