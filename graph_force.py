#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""运行时第五件：力导图版本。

`74-graph.html` 是按层级排好的版式（域 › 题 › 簇 › 卡，位置由 Python 算好）。
它清楚，但它把「谁和谁真有关系」这一层藏在了虚线里——115 张卡没有任何关系边，
在层级图里它们照样整齐地排在簇下面，看不出这一点。

这一件换一种读法：只给物理规则，位置自己长出来。

    斥力（所有节点互相推开） + 弹力（有关系的互相拉近） + 微重力（往中心收）

于是——
  · 有关系的一群卡会被拉成一团，团与团之间由「正式关系」的长弹簧牵住；
  · 一条关系都没有的卡，只靠「归到同一个簇」这一根短弹簧留在团里，
    会摊成一层薄环，一眼看得出它是靠归类而不是靠关系聚在这里的；
  · 未挂载的 34 张没有簇可归，重力给得弱，会被挤到外缘成一圈灰点；
  · 13 个对端未建的端点由那 20 条边牵着，贴在提过它的那张卡旁边。

力参数、初始位置、随机种子都固定，所以每次打开长得一样；但它是真物理，
可以拖、可以重排。

    runtime/build/75-force.html

用法：
    python graph_force.py            生成
    python graph_force.py --check    只比对
"""

from __future__ import annotations

import argparse
import json
import math
import random
import sys
import time
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "step6"))

import graph_html as GH        # noqa: E402   复用整套数据组装，不重算一遍口径

OUT = ROOT / "runtime" / "build"
OUT_HTML = OUT / "75-force.html"
# 力导坐标缓存：graph_view 合并两种读法时直接读它，避免重算一遍 O(ITERS·n²) 布局。
FORCE_CACHE = OUT / "75-force-data.json"

# 类型 → 颜色。12 个类型都在浅底上过一遍，相邻类型不同色系。
TYPE_COLOR = {
    "term":        "#2f6fa8",
    "work":        "#4a90a4",
    "place":       "#5b9e6b",
    "publication": "#8a6fb0",
    "person":      "#c0623f",
    "material":    "#b08a3e",
    "group":       "#b0557f",
    "procedure":   "#6b7f9e",
    "taxon":       "#3d8f8f",
    "institution": "#7a6a55",
    "concept":     "#9a7b2f",
    "event":       "#a04e4e",
}
FALLBACK = "#8d9aa8"

# 四种主题的底色，给「按主题着色」用
THEME_COLOR = ["#2f6fa8", "#4a90a4", "#8a6fb0", "#c0623f", "#5b9e6b", "#b08a3e"]


def radius_of(kind: str, deg: int) -> float:
    if kind == "dom":
        return 30.0
    if kind == "th":
        return 19.0
    if kind == "tp":
        return 12.0
    if kind == "blank":
        return 5.0
    return 4.0 + math.sqrt(deg) * 1.7


# ---- 力参数（Python 与页面里的 JS 用的是同一组数，两边必须一起改） ----------
ITERS = 400          # 收敛步数
GRAV = 0.015         # 向心
VDECAY = 0.4         # 速度衰减：每步乘这个系数
ADECAY = 0.99        # 温度衰减
CH_BASE, CH_K = 30.0, 18.0    # 斥力强度 = CH_BASE + 半径 × CH_K
REST_DOM_TH, W_DOM_TH = 320.0, 0.030   # 域 — 主题
REST_TH_TP, W_TH_TP = 260.0, 0.035     # 主题 — 簇
REST_TP_CARD, W_TP_CARD = 58.0, 0.15   # 簇 — 卡
REST_REL, W_REL = 110.0, 0.05          # 卡 — 卡（正式关系）
REST_BLANK, W_BLANK = 62.0, 0.14       # 卡 — 对端未建
# 环是椭圆的，不是圆的：画布是 16:9，圆环必然左右各空一大块。
R_THEME = (248.0, 124.0)     # 主题环  (x 半径, y 半径)
R_TOPIC = (556.0, 246.0)     # 簇环
R_RIM = (640.0, 322.0)       # 未挂载的卡所在的外环
SPREAD = 27.0        # 同一主题下相邻两簇的夹角（度）
ANCHOR_K = 0.55      # 锚点劲度：层级节点的位置是排版定的，得按得住
RAD_K = 0.22         # 未挂载卡向外环收的劲度
CUT = 340.0          # 斥力截断：超过这个距离不再互相推，簇与簇之间靠锚点分开


def layout(nodes: list[dict], links: list[dict], seed: int) -> dict:
    """在地面上把图揉出来。

    为什么不在浏览器里跑：布图是个数值过程，炸了只会看到「一片糊」，看不出
    炸在第几步、哪两个节点在打架。放在这里算，同一个种子每次给出同一张图，
    `--check` 才有意义，也能在终端里量出收敛程度和重叠数。

    模型是三个力，没有第四个别的东西：
        斥力  ch_i·ch_j / d²        所有节点互相推开（半径大的推得更狠）
        弹力  (d - rest)·w          边把两端拉到 rest 附近
        向心  0.015·alpha           往原点收，防止整团漂走
    """
    n = len(nodes)
    rnd = random.Random(seed)
    ga = math.pi * (3 - math.sqrt(5))          # 黄金角：螺旋撒点，不留空隙也不成行列
    for i, x in enumerate(nodes):
        if x.get("ax") is not None:
            x["x"] = x["ax"] + (rnd.random() - .5) * 8
            x["y"] = x["ay"] + (rnd.random() - .5) * 8
        else:
            rad = 40 + math.sqrt(i) * 26
            a = i * ga
            x["x"] = math.cos(a) * rad + (rnd.random() - .5) * 12
            x["y"] = math.sin(a) * rad + (rnd.random() - .5) * 12
        x["vx"] = x["vy"] = 0.0
        x["ch"] = -(CH_BASE + x["r"] * CH_K)   # 斥力强度：随半径线性放大

    cut = CUT
    CUT2 = cut * cut
    alpha = 1.0
    # 空间网格：斥力在 CUT 之外恒为 0（原循环靠 l2 > CUT2 continue），
    # 所以每帧只需比较同格与相邻格。n 大时把 O(n²) 降到接近 O(n)，
    # 力与结果数学等价（仅遍历顺序不同，不影响收敛后的坐标）。
    for _ in range(ITERS):
        grid: dict[tuple[int, int], list[int]] = {}
        for i, x in enumerate(nodes):
            key = (int(x["x"] // cut), int(x["y"] // cut))
            grid.setdefault(key, []).append(i)
        for i in range(n):
            A = nodes[i]
            ax, ay = A["x"], A["y"]
            va, vb, cha = A["vx"], A["vy"], A["ch"]
            gx, gy = int(ax // cut), int(ay // cut)
            for nx in (gx - 1, gx, gx + 1):
                for ny in (gy - 1, gy, gy + 1):
                    for j in grid.get((nx, ny), ()):
                        if j <= i:      # 每对只算一次，和原来的 i<j 一致
                            continue
                        B = nodes[j]
                        dx = B["x"] - ax
                        dy = B["y"] - ay
                        l2 = dx * dx + dy * dy
                        if l2 > CUT2:
                            continue
                        if l2 < 1.0:
                            l2 = 1.0
                        w = alpha / l2
                        va += dx * cha * w
                        vb += dy * cha * w
                        B["vx"] -= dx * B["ch"] * w
                        B["vy"] -= dy * B["ch"] * w
            A["vx"], A["vy"] = va, vb
        for l in links:
            A, B = nodes[l["s"]], nodes[l["t"]]
            dx, dy = B["x"] - A["x"], B["y"] - A["y"]
            d = math.sqrt(dx * dx + dy * dy)
            if d < 0.01:
                d = 0.01
            k = (d - l["r"]) / d * alpha * l["w"]
            A["vx"] += dx * k
            A["vy"] += dy * k
            B["vx"] -= dx * k
            B["vy"] -= dy * k
        for x in nodes:
            if x.get("ax") is not None:
                # 层级节点与未挂载卡都有锚点：位置是排版定的
                k = (RAD_K if x.get("un") else ANCHOR_K) * alpha
                x["vx"] = (x["vx"] + (x["ax"] - x["x"]) * k) * VDECAY
                x["vy"] = (x["vy"] + (x["ay"] - x["y"]) * k) * VDECAY
            else:
                # 只有卡片没有锚点：它的位置是弹簧与斥力算出来的
                g = GRAV * alpha
                x["vx"] = (x["vx"] - x["x"] * g) * VDECAY
                x["vy"] = (x["vy"] - x["y"] * g) * VDECAY
            x["x"] += x["vx"]
            x["y"] += x["vy"]
        alpha *= ADECAY

    xs = [x["x"] for x in nodes]
    ys = [x["y"] for x in nodes]
    vmax = max(math.hypot(x["vx"], x["vy"]) for x in nodes)
    # 重叠：连圆心距都小于两个半径之和的节点对数。落图前该是 0
    over = 0
    for i in range(n):
        A = nodes[i]
        for j in range(i + 1, n):
            B = nodes[j]
            dx, dy = B["x"] - A["x"], B["y"] - A["y"]
            if dx * dx + dy * dy < (A["r"] + B["r"]) ** 2:
                over += 1
    for x in nodes:
        x["x"] = round(x["x"], 1)
        x["y"] = round(x["y"], 1)
        x.pop("vx", None)
        x.pop("vy", None)
        x.pop("ch", None)
    core = [x for x in nodes if not x.get("un")]
    cxs = [x["x"] for x in core]
    cys = [x["y"] for x in core]
    tps = [x for x in nodes if x["k"] == "tp"]
    tdist = min((math.hypot(a["x"] - b["x"], a["y"] - b["y"])
                 for i, a in enumerate(tps) for b in tps[i + 1:]), default=0)
    return {"w": round(max(xs) - min(xs)), "h": round(max(ys) - min(ys)),
            "core_w": round(max(cxs) - min(cxs)), "core_h": round(max(cys) - min(cys)),
            "tmin": round(tdist),
            "vmax": round(vmax, 2), "overlap": over, "alpha": round(alpha, 4)}


def force_of(p: dict) -> dict:
    nodes: list[dict] = []
    index: dict[str, int] = {}

    def add(nid: str, kind: str, **kw) -> int:
        i = len(nodes)
        index[nid] = i
        nodes.append({"i": i, "id": nid, "k": kind, **kw})
        return i

    # ---- 域 → 题 → 簇 ----
    dom = p["domain"]
    add("domain", "dom", t=dom["zh"], s=dom["zh"], r=radius_of("dom", 0),
        d=dom["question"], sub="", ty="", deg=0)
    for th in p["themes"]:
        add("theme:" + th["id"], "th", t=th["zh"], s=th["zh"], r=radius_of("th", 0),
            d=th.get("note") or "", sub="", ty="", deg=th["n"], zh=th["zh"], n=th["n"])
    for tp in p["topics"]:
        add("topic:" + tp["id"], "tp", t=tp["zh"], s=tp["zh"].split("（")[0],
            r=radius_of("tp", 0), d=tp.get("note") or "", sub="", ty="", deg=tp["n"],
            zh=tp["zh"], n=tp["n"], th=tp["theme"])

    # ---- 卡 ----
    for c in p["cards"]:
        add(c["id"], "card", t=c["t"], s=c["s"], r=radius_of("card", c["deg"]),
            ty=c["type"], sub=c.get("sub") or "", st=c.get("st") or "",
            cf=c.get("cf") or "", deg=c["deg"], inn=c["in"], out=c["out"],
            comp=c.get("comp") or "", tp=c.get("topic"), th=c.get("theme"),
            un=bool(c.get("un")), en=c.get("en") or "", al=c.get("aliases") or [],
            tags=c.get("tags") or [], d=c.get("desc") or "", dis=c.get("dis") or "",
            why=c.get("why") or "")

    # ---- 对端未建卡 ----
    for b in p["blanks"]:
        add("blank:" + b["id"], "blank", t=b["t"], s=b["s"], r=radius_of("blank", 0),
            ty="", sub="", deg=0, ku=b.get("ku") or "", d="", froms=b.get("froms") or [])

    # ---- 锚点：域在中心，主题四等分，簇在自己主题的角度上摊开 ----
    # 卡片没有锚点——它们的位置完全由弹簧与斥力决定，这是这张图「算出来的」那部分；
    # 层级节点的位置是排版决定，写清楚比假装是算出来的诚实。
    nodes[index["domain"]]["ax"], nodes[index["domain"]]["ay"] = 0.0, 0.0
    for i, th in enumerate(p["themes"]):
        ang = math.radians(-90 + i * (360.0 / max(1, len(p["themes"]))))
        ni = index["theme:" + th["id"]]
        nodes[ni]["ax"] = math.cos(ang) * R_THEME[0]
        nodes[ni]["ay"] = math.sin(ang) * R_THEME[1]
        tps = [t["id"] for t in p["topics"] if t["theme"] == th["id"]]
        for j, tid in enumerate(tps):
            off = (j - (len(tps) - 1) / 2.0) * SPREAD * (1.0 if len(tps) > 1 else 0)
            a2 = ang + math.radians(off)
            nj = index["topic:" + tid]
            nodes[nj]["ax"] = math.cos(a2) * R_TOPIC[0]
            nodes[nj]["ay"] = math.sin(a2) * R_TOPIC[1]

    # 未挂载的卡：外环上按角度摊匀，位置由角度算，不靠斥力碰运气
    un_all = [n for n in nodes if n["k"] == "card" and n["un"]]
    for i, n in enumerate(un_all):
        a = math.radians(-90 + i * (360.0 / max(1, len(un_all))))
        n["ax"] = math.cos(a) * R_RIM[0]
        n["ay"] = math.sin(a) * R_RIM[1]

    for n in nodes:
        n.setdefault("tp", None)
        n.setdefault("th", None)
        n.setdefault("un", False)
        n.setdefault("comp", "")
        n.setdefault("st", "")
        n.setdefault("cf", "")
        n["color"] = TYPE_COLOR.get(n.get("ty") or "", FALLBACK)

    # ---- 边 ----
    links: list[dict] = []
    for s in p["struct"]:
        a, b = index.get(s["s"]), index.get(s["t"])
        if a is None or b is None:
            continue
        kind = "struct"
        if nodes[a]["k"] == "dom":
            rest, strg = REST_DOM_TH, W_DOM_TH
        elif nodes[a]["k"] == "th":
            rest, strg = REST_TH_TP, W_TH_TP
        else:
            rest, strg = REST_TP_CARD, W_TP_CARD
        links.append({"s": a, "t": b, "k": kind, "r": rest, "w": strg, "p": ""})

    for e in p["edges"]:
        a, b = index.get(e["s"]), index.get(e["t"])
        if a is None or b is None:
            continue
        if e["k"] == "rel":
            links.append({"s": a, "t": b, "k": "rel", "r": REST_REL, "w": W_REL, "p": e["p"],
                          "br": bool(e.get("br"))})
        else:
            links.append({"s": a, "t": b, "k": "blank", "r": REST_BLANK, "w": W_BLANK, "p": e["p"]})

    # ---- 面板要用的索引 ----
    rel_of: dict[int, list] = {}
    for li, l in enumerate(links):
        rel_of.setdefault(l["s"], []).append(li)
        rel_of.setdefault(l["t"], []).append(li)

    type_stats = Counter(n["ty"] for n in nodes if n["k"] == "card")
    theme_order = [th["id"] for th in p["themes"]]
    for n in nodes:
        if n["k"] == "card" and n["th"] in theme_order:
            n["tc"] = THEME_COLOR[theme_order.index(n["th"]) % len(THEME_COLOR)]
        elif n["k"] == "card":
            n["tc"] = "#9aa8b6"
        else:
            n["tc"] = ""

    lg = layout(nodes, links, 20261130)
    return {"nodes": nodes, "links": links, "layout": lg, "rel_of": rel_of,
            "type_stats": type_stats}


def build_doc() -> dict:
    p = GH.build_doc()
    f = force_of(p)
    nodes = f["nodes"]
    links = f["links"]
    lg = f["layout"]
    rel_of = f["rel_of"]
    type_stats = f["type_stats"]
    dom = p["domain"]

    return {
        "meta": p["meta"],
        "domain": {"zh": dom["zh"], "chapter": dom.get("chapter") or ""},
        "nodes": nodes,
        "links": links,
        "layout": lg,
        # 力参数随数据一起下发：页面里的「重新排布」用的就是这一组，
        # 从此只有一处可改，不存在「Python 改了 JS 忘了改」这种分叉
        "force": {"ITERS": ITERS, "GRAV": GRAV, "VDECAY": VDECAY, "ADECAY": ADECAY,
                  "ANCHOR_K": ANCHOR_K, "RAD_K": RAD_K, "CUT": CUT,
                  "CH_BASE": CH_BASE, "CH_K": CH_K},
        "relOf": {str(k): v for k, v in rel_of.items()},
        "types": [{"id": t, "zh": p["types"].get(t) or t, "n": c, "c": TYPE_COLOR.get(t, FALLBACK)}
                  for t, c in type_stats.most_common()],
        "themes": [{"id": th["id"], "zh": th["zh"], "n": th["n"],
                    "c": THEME_COLOR[i % len(THEME_COLOR)]}
                   for i, th in enumerate(p["themes"])],
        "stats": {
            "ku": sum(1 for n in nodes if n["k"] == "card" and not n["un"]),
            "un": sum(1 for n in nodes if n["k"] == "card" and n["un"]),
            "topic": sum(1 for n in nodes if n["k"] == "tp"),
            "theme": sum(1 for n in nodes if n["k"] == "th"),
            "blank": sum(1 for n in nodes if n["k"] == "blank"),
            "rel": sum(1 for l in links if l["k"] == "rel"),
            "iso": sum(1 for n in nodes if n["k"] == "card" and n["deg"] == 0),
        },
        "seed": 20261130,
    }


def render_html(d: dict) -> str:
    return (TEMPLATE
            .replace("__DATA__", json.dumps(d, ensure_ascii=False, separators=(",", ":")))
            .replace("__TITLE__", d["meta"]["title"])
            .replace("__SUB__", d["meta"]["sub"]))


TEMPLATE = r"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>__TITLE__ · 力导图</title>
<style>
:root{
  --ink:#1f2d3d; --muted:#6b7c8f; --faint:#9aa8b6; --line:#ccd8e4;
  --blue-d:#1f3a5f; --blue:#2f6fa8; --blue-l:#4b8fc4;
  --amber:#c07a1e; --bg:#fbfcfd; --panel:#fff;
}
*{box-sizing:border-box}
html,body{margin:0;height:100%;font:14px/1.6 -apple-system,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif;color:var(--ink);background:var(--bg)}
#app{display:flex;flex-direction:column;height:100%}
header{padding:12px 20px 8px;background:#fff;border-bottom:1px solid #e6edf4;flex:0 0 auto}
h1{margin:0;font-size:18px;letter-spacing:.3px}
.sub{margin:3px 0 8px;color:var(--muted);font-size:12px}
.tools{display:flex;align-items:center;gap:12px;flex-wrap:wrap}
input[type=search]{width:210px;padding:6px 10px;border:1px solid #d5e0ea;border-radius:6px;font-size:12.5px;outline:none}
input[type=search]:focus{border-color:var(--blue-l);box-shadow:0 0 0 3px rgba(75,143,196,.12)}
label.chk{display:inline-flex;align-items:center;gap:5px;font-size:12.5px;color:#41546a;cursor:pointer;user-select:none}
label.chk input{accent-color:var(--blue);margin:0}
button{padding:6px 11px;border:1px solid #d5e0ea;border-radius:6px;background:#fff;font-size:12.5px;color:#33475b;cursor:pointer}
button:hover{border-color:var(--blue-l);color:var(--blue)}
button.on{background:#eef4f9;border-color:var(--blue-l);color:var(--blue)}
a.switch{padding:6px 11px;border:1px solid #d5e0ea;border-radius:6px;font-size:12.5px;color:#33475b;text-decoration:none}
a.switch:hover{border-color:var(--blue-l);color:var(--blue)}
.legend{margin-top:8px;display:flex;gap:10px;font-size:12px;color:var(--muted);align-items:center;
  flex-wrap:nowrap;overflow-x:auto;overflow-y:hidden;padding-bottom:2px;scrollbar-width:thin}
.legend::-webkit-scrollbar{height:5px}
.legend::-webkit-scrollbar-thumb{background:#d5e0ea;border-radius:3px}
.legend>*{flex:0 0 auto}
.chip{display:inline-flex;align-items:center;gap:5px;padding:1px 7px;border-radius:10px;border:1px solid transparent;cursor:pointer;font-size:11.5px;color:#3a4c60}
.chip:hover{border-color:#d5e0ea;background:#f6fafd}
.chip.off{opacity:.32}
.chip i{width:8px;height:8px;border-radius:50%;display:inline-block}
main{flex:1 1 auto;display:flex;min-height:0;overflow:hidden}
#stage{flex:1 1 auto;min-width:0;position:relative;overflow:hidden;background:
  radial-gradient(circle at 1px 1px #e8eef5 1px,transparent 0) 0 0/22px 22px,var(--bg)}
svg{width:100%;height:100%;display:block;cursor:grab;touch-action:none}
svg.drag{cursor:grabbing}
aside{flex:0 0 336px;background:var(--panel);border-left:1px solid #e6edf4;overflow:auto;padding:18px}
aside h2{margin:0 0 6px;font-size:14.5px}
aside p{margin:0 0 10px;font-size:12.5px;color:#4a5c70;line-height:1.75}
aside .hint{font-size:12px;color:var(--faint);line-height:1.8}
.kv{display:grid;grid-template-columns:74px 1fr;gap:3px 8px;font-size:12.5px;margin:10px 0 14px}
.kv dt{color:var(--muted)}
.kv dd{margin:0;color:var(--ink);word-break:break-word}
.tag{display:inline-block;padding:1px 7px;margin:0 4px 4px 0;border-radius:10px;background:#eef4f9;color:#3a628a;font-size:11.5px}
.rels{border-top:1px solid #eef2f7;margin-top:6px;padding-top:8px}
.rels h3{font-size:12.5px;margin:10px 0 6px;color:var(--muted);font-weight:600}
.rel{display:block;width:100%;text-align:left;border:0;background:none;padding:4px 6px;border-radius:5px;font-size:12px;color:#33475b;cursor:pointer;line-height:1.5}
.rel:hover{background:#f2f7fb;color:var(--blue)}
.rel .p{color:var(--blue);font-family:ui-monospace,Consolas,monospace;font-size:11.5px}
.warn{color:#8a5a12;font-weight:600}
/* —— 图 —— */
.edge{fill:none;stroke-linecap:round}
.e-struct{stroke:#ccd8e4;stroke-width:.9;opacity:.85}
.e-rel{stroke:#8fa9c1;stroke-width:1;opacity:.5}
.e-blank{stroke:#bcc7d3;stroke-width:.9;stroke-dasharray:2 3;opacity:.8}
.e-brg{stroke:var(--amber)}
.node{cursor:pointer}
.node text{pointer-events:none;user-select:none;paint-order:stroke;stroke:#fbfcfd;stroke-width:2.6px;stroke-linejoin:round}
.dom .dot{fill:var(--blue-d)}
.dom text{fill:#fff;font-size:13px;font-weight:600;stroke:none}
.th .dot{fill:var(--blue)}
.th text{fill:#1f3a5f;font-size:12.5px;font-weight:600}
.tp .dot{fill:var(--blue-l)}
.tp text{fill:#2c5a86;font-size:10.5px;font-weight:600}
.card text{fill:#3a4c60;font-size:10.5px;opacity:0}
.card.un .dot{fill:#dde6ee;stroke:#7f93a6;stroke-width:1.2;stroke-dasharray:2.4 1.8}
.blank .dot{fill:#fff;stroke:var(--faint);stroke-width:1.2;stroke-dasharray:2 1.6}
.blank text{fill:var(--faint);font-size:10px;font-style:italic;opacity:0}
.blank .dot{stroke-dasharray:2 1.6}
svg.lab .card text,svg.lab .blank text{opacity:1}
svg.zoomed .card text,svg.zoomed .blank text{opacity:1}
svg.focus .node{opacity:.12}
svg.focus .node.lit{opacity:1}
svg.focus .edge{opacity:.05}
svg.focus .edge.lit{opacity:.95;stroke:var(--blue);stroke-width:1.3}
svg.focus .e-brg.lit{stroke:var(--amber)}
.node.sel .dot{stroke:#1f2d3d;stroke-width:2.2;stroke-opacity:.7}
.node.sel text{opacity:1;font-weight:600;fill:#1f2d3d}
.node.lit text{opacity:1}
.node.hit .dot{stroke:var(--amber);stroke-width:2.6}
.node.hit text{opacity:1;fill:#8a5a12;font-weight:600}
.hide-struct .e-struct,.hide-rel .e-rel,.hide-blank .e-blank,.hide-un .card.un{display:none}
@media (max-width:1440px){
  header{padding:10px 14px 6px}
  input[type=search]{width:170px}
  .tools{gap:9px}
  button,a.switch{padding:5px 9px}
  h1{font-size:17px}
}
#tip{position:absolute;pointer-events:none;background:#1f2d3d;color:#fff;padding:3px 8px;border-radius:5px;font-size:11.5px;opacity:0;transition:opacity .12s;white-space:nowrap;z-index:5}
</style>
</head>
<body>
<div id="app">
  <header>
    <h1>__TITLE__</h1>
    <div class="sub">__SUB__</div>
    <div class="tools">
      <input type="search" id="q" placeholder="搜索知识元／谓词／英文名">
      <label class="chk"><input type="checkbox" id="c-struct" checked>层级</label>
      <label class="chk"><input type="checkbox" id="c-rel" checked>正式关系</label>
      <label class="chk"><input type="checkbox" id="c-blank" checked>对端未建</label>
      <label class="chk"><input type="checkbox" id="c-un" checked>未挂载</label>
      <label class="chk"><input type="checkbox" id="c-lab">全部标签</label>
      <button id="b-color">按类型着色</button>
      <button id="b-reset">重置视图</button>
      <button id="b-shake">重新排布</button>
      <a class="switch" href="76-view.html" title="同一页里切换层级／力导">一页切换 →</a>
      <span class="sub" id="count" style="margin:0"></span>
    </div>
    <div class="legend" id="legend"></div>
  </header>
  <main>
    <div id="stage">
      <svg id="svg">
        <g id="vp">
          <g id="g-edge"></g>
          <g id="g-node"></g>
        </g>
      </svg>
      <div id="tip"></div>
    </div>
    <aside id="panel"></aside>
  </main>
</div>
<script>
const D = __DATA__;
const S = D.stats;

// ---------- 小工具 ----------
function mulberry32(a){return function(){a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
const rnd = mulberry32(D.seed);
const el = (tag, at, parent) => { const e = document.createElementNS('http://www.w3.org/2000/svg', tag);
  for (const k in at) e.setAttribute(k, at[k]); if (parent) parent.appendChild(e); return e; };
const byI = i => D.nodes[i];

// ---------- 力 ----------
// 位置是 Python 那边揉好的（graph_force.py 的 layout()），页面打开就是定局，
// 不会一进来先抖三秒。只有拖拽与「重新排布」才在这里重算，两边用的是同一组
// 常数与同一套公式，改一边必须改另一边。
const GA = Math.PI * (3 - Math.sqrt(5));
const F = D.force, ITERS = F.ITERS, GRAV = F.GRAV, VDECAY = F.VDECAY, ADECAY = F.ADECAY;
const CUT2 = F.CUT * F.CUT;
let alpha = 0;
D.nodes.forEach(n => { n.vx = 0; n.vy = 0; n.ch = -(F.CH_BASE + n.r * F.CH_K); });

function simulate(steps) {
  const N = D.nodes.length;
  for (let s = 0; s < steps; s++) {
    for (let i = 0; i < N; i++) {
      const A = D.nodes[i];
      const ax = A.x, ay = A.y, cha = A.ch;
      let va = A.vx, vb = A.vy;
      for (let j = i + 1; j < N; j++) {
        const B = D.nodes[j];
        const dx = B.x - ax, dy = B.y - ay;
        let l2 = dx * dx + dy * dy;
        if (l2 > CUT2) continue;
        if (l2 < 1) l2 = 1;
        const w = alpha / l2;
        va += dx * cha * w; vb += dy * cha * w;
        B.vx -= dx * B.ch * w; B.vy -= dy * B.ch * w;
      }
      A.vx = va; A.vy = vb;
    }
    for (const l of D.links) {
      const A = byI(l.s), B = byI(l.t);
      const dx = B.x - A.x, dy = B.y - A.y;
      let d = Math.sqrt(dx * dx + dy * dy);
      if (d < 0.01) d = 0.01;
      const k = (d - l.r) / d * alpha * l.w;
      A.vx += dx * k; A.vy += dy * k;
      B.vx -= dx * k; B.vy -= dy * k;
    }
    for (const n of D.nodes) {
      if (n.ax !== undefined && n.ax !== null) {
        const k = (n.un ? F.RAD_K : F.ANCHOR_K) * alpha;   // 层级节点与未挂载卡：按在锚点上
        n.vx = (n.vx + (n.ax - n.x) * k) * VDECAY;
        n.vy = (n.vy + (n.ay - n.y) * k) * VDECAY;
      } else {
        const g = GRAV * alpha;                            // 只有卡片没有锚点
        n.vx = (n.vx - n.x * g) * VDECAY;
        n.vy = (n.vy - n.y * g) * VDECAY;
      }
      n.x += n.vx; n.y += n.vy;
    }
    alpha *= ADECAY;
  }
}

// ---------- 建元素 ----------
const gEdge = document.getElementById('g-edge'), gNode = document.getElementById('g-node');
const svg = document.getElementById('svg');
const paths = D.links.map(l => el('path', {class: 'edge e-' + l.k + (l.br ? ' e-brg' : '')}, gEdge));
const groups = D.nodes.map((n, i) => {
  const g = el('g', {class: 'node ' + n.k + (n.un ? ' un' : '')}, gNode);
  const dot = el('circle', {class: 'dot', r: n.r, cx: 0, cy: 0}, g);
  if (n.k === 'card' && !n.un) dot.setAttribute('fill', n.color);
  // 域的标签写在圆里（白字压深蓝）；簇的标签上下错开——十二个簇挨得近，
  // 全部朝上排必然互相压字，一上一下能少一半碰撞
  let ty = -(n.r + 4);
  if (n.k === 'dom') ty = 4.5;
  if (n.k === 'tp' && (i % 2)) ty = n.r + 11;
  const t = el('text', {x: 0, y: ty, 'text-anchor': 'middle'}, g);
  t.textContent = n.s;
  return g;
});

// ---------- 画一帧 ----------
let view = {k: 1, x: 0, y: 0};
let userMoved = false;   // 用户自己拖过／缩过，就别再替他重新构图
function draw() {
  for (let i = 0; i < D.links.length; i++) {
    const l = D.links[i], A = byI(l.s), B = byI(l.t);
    paths[i].setAttribute('d', 'M' + A.x.toFixed(1) + ',' + A.y.toFixed(1) + 'L' + B.x.toFixed(1) + ',' + B.y.toFixed(1));
  }
  for (let i = 0; i < D.nodes.length; i++) {
    const n = D.nodes[i];
    groups[i].setAttribute('transform', 'translate(' + n.x.toFixed(1) + ',' + n.y.toFixed(1) + ')');
  }
  apply();
}
function apply() {
  document.getElementById('vp').setAttribute('transform',
    'translate(' + view.x + ',' + view.y + ') scale(' + view.k + ')');
  svg.classList.toggle('zoomed', view.k > 1.45);
}
let raf = 0;
function run(steps, then) {
  cancelAnimationFrame(raf);
  let left = steps;
  const step = () => {
    const chunk = Math.min(18, left);
    simulate(chunk); left -= chunk; draw();
    if (left > 0) raf = requestAnimationFrame(step); else if (then) then();
  };
  step();
}

// ---------- 缩放与平移 ----------
const stage = document.getElementById('stage');
function fit(pad) {
  pad = pad === undefined ? 0.97 : pad;
  let x0 = Infinity, y0 = Infinity, x1 = -Infinity, y1 = -Infinity;
  for (const n of D.nodes) { x0 = Math.min(x0, n.x - n.r); y0 = Math.min(y0, n.y - n.r);
    x1 = Math.max(x1, n.x + n.r); y1 = Math.max(y1, n.y + n.r); }
  const w = x1 - x0, h = y1 - y0;
  const r = stage.getBoundingClientRect();
  view.k = Math.min(r.width / (w + 80), r.height / (h + 80)) * pad;
  view.k = Math.max(0.06, Math.min(2.2, view.k));
  view.x = r.width / 2 - (x0 + w / 2) * view.k;
  view.y = r.height / 2 - (y0 + h / 2) * view.k;
  apply();
}
function toWorld(px, py) {
  const r = svg.getBoundingClientRect();
  return {x: (px - r.left - view.x) / view.k, y: (py - r.top - view.y) / view.k};
}
// 拖动
let dragNode = null, panning = null, moved = 0;
svg.addEventListener('pointerdown', e => {
  const gEl = e.target.closest('.node');
  moved = 0;
  panning = {px: e.clientX, py: e.clientY, vx: view.x, vy: view.y};
  svg.classList.add('drag');
  svg.setPointerCapture(e.pointerId);
  if (gEl) {
    const i = +groups.indexOf(gEl);
    dragNode = D.nodes[i];
    dragNode.fx = dragNode.x; dragNode.fy = dragNode.y;
  }
});
svg.addEventListener('pointermove', e => {
  if (!panning) { hover(e); return; }
  const dx = e.clientX - panning.px, dy = e.clientY - panning.py;
  moved = Math.max(moved, Math.hypot(dx, dy));
  if (dragNode) {
    const w = toWorld(e.clientX, e.clientY);
    dragNode.x = dragNode.fx = w.x; dragNode.y = dragNode.fy = w.y;
    alpha = Math.max(alpha, 0.3); draw();
  } else {
    userMoved = true;
    view.x = panning.vx + dx; view.y = panning.vy + dy; apply();
  }
});
svg.addEventListener('pointerup', e => {
  svg.classList.remove('drag');
  if (dragNode && moved < 4) { select(dragNode.i); }
  dragNode = null; panning = null;
  if (moved > 0) { alpha = Math.max(alpha, 0.2); run(90); }
});
svg.addEventListener('wheel', e => {
  e.preventDefault();
  const w = toWorld(e.clientX, e.clientY);
  const k2 = Math.max(0.06, Math.min(6, view.k * (e.deltaY < 0 ? 1.12 : 0.89)));
  view.x = e.clientX - svg.getBoundingClientRect().left - w.x * k2;
  view.y = e.clientY - svg.getBoundingClientRect().top - w.y * k2;
  userMoved = true; view.k = k2; apply();
}, {passive: false});

// ---------- 高亮 ----------
function clearLit() {
  svg.classList.remove('focus');
  D.nodes.forEach((n, i) => {
    groups[i].classList.remove('lit', 'sel');
    groups[i].querySelector('.dot').setAttribute('r', n.r);   // 选中的放大要还回去
  });
  paths.forEach(p => p.classList.remove('lit'));
}
function light(i) {
  clearLit();
  const near = new Set([i]);
  D.links.forEach((l, li) => {
    if (l.s === i || l.t === i) { near.add(l.s); near.add(l.t); paths[li].classList.add('lit'); }
  });
  svg.classList.add('focus');
  near.forEach(j => groups[j].classList.add('lit'));
  groups[i].classList.add('sel');
  groups[i].querySelector('.dot').setAttribute('r', byI(i).r * 1.8);
}
function select(i) {
  light(i);
  const n = byI(i);
  panel(n);
  history.replaceState(null, '', '#' + encodeURIComponent(n.id));
}

// ---------- 悬停提示 ----------
const tip = document.getElementById('tip');
function hover(e) {
  const gEl = e.target.closest('.node');
  if (!gEl) { tip.style.opacity = 0; return; }
  const n = D.nodes[groups.indexOf(gEl)];
  tip.textContent = n.t;
  tip.style.opacity = 1;
  const r = stage.getBoundingClientRect();
  tip.style.left = (e.clientX - r.left + 14) + 'px';
  tip.style.top = (e.clientY - r.top - 10) + 'px';
}

// ---------- 右栏 ----------
const KIND = {dom: '域', th: '主题层', tp: '研究簇', card: '知识元', blank: '对端未建'};
function panel(n) {
  const P = document.getElementById('panel');
  if (!n) {
    P.innerHTML = `<h2>选择一个节点</h2>
      <p>点任一节点看它是什么、归在哪、连着谁。</p>
      <p class="hint">这张图与 <code>74-graph.html</code> 是同一份数据的两种读法：
      那边按层级排好，这边只给物理规则，位置是<b>力算出来的</b>——
      一团密不等于关系密，也可能是归到同一个簇而已。
      判断依据看右栏的「关系」一节，那里面每一条都能点。</p>
      <p class="hint">统计：${S.ku} 个已挂载知识元 · ${S.un} 个未挂载 · ${S.topic} 个簇 ·
      ${S.rel} 条正式关系 · 其中 <b>${S.iso}</b> 个知识元一条关系也没有。</p>`;
    return;
  }
  if (n.k === 'blank') {
    P.innerHTML = `<h2>${n.t}</h2>
      <div class="kv">
        <dt>种类</dt><dd>${KIND[n.k]}</dd>
        <dt>逻辑路径</dt><dd><code>${n.ku}</code></dd>
        <dt>提出处</dt><dd>${(n.froms || []).length} 条关系指到这里</dd>
      </div>
      <p class="hint">卡片里写到了这个名字，库里还没有它的一张卡。它不是错误，
      是「这里该有一张卡」的待办：虚线连着谁，就从谁那边补。</p>`;
    return;
  }
  if (n.k !== 'card') {
    const rel = D.links.filter(l => l.s === n.i || l.t === n.i).length;
    P.innerHTML = `<h2>${n.t}</h2>
      <div class="kv">
        <dt>种类</dt><dd>${KIND[n.k]}</dd>
        <dt>下辖</dt><dd>${n.deg} ${n.k === 'th' ? '个簇' : '个知识元'}</dd>
        <dt>连线</dt><dd>${rel}</dd>
      </div>
      ${n.d ? `<p>${n.d}</p>` : ''}
      <p class="hint">这一层是<b>归位结果</b>，不是源内断言：规则写在
      <code>runtime/inputs/structure.json</code>，改规则这里的成员就变。</p>
      <div class="rels"><h3>成员（按度数）</h3>${members(n)}</div>`;
    return;
  }
  const th = D.themes.find(t => t.id === n.th);
  const tp = D.nodes.find(m => m.k === 'tp' && m.id === 'topic:' + n.tp);
  const rows = D.links.map((l, li) => ({l, li})).filter(o => o.l.s === n.i || o.l.t === n.i)
    .filter(o => o.l.k !== 'struct');
  const rels = rows.map(({l}) => {
    const out = l.s === n.i;
    const other = byI(out ? l.t : l.s);
    return `<button class="rel" data-go="${other.i}">
      ${out ? '→' : '←'} <span class="p">${l.p || ''}</span> ${other.t}</button>`;
  }).join('') || '<p class="hint">没有任何正式关系。它在这张图上是被「归到同一个簇」牵住的。</p>';

  P.innerHTML = `<h2>${n.t}</h2>
    <div class="kv">
      <dt>类型</dt><dd>${(D.types.find(t => t.id === n.ty) || {zh: n.ty}).zh}${n.sub ? ' · ' + n.sub : ''}</dd>
      ${n.en ? `<dt>原名</dt><dd>${n.en}</dd>` : ''}
      <dt>归位</dt><dd>${n.un ? '<span class="warn">未挂载</span> — 没有簇规则命中它的类型／子类'
        : (th ? th.zh : '') + ' › ' + (tp ? tp.zh : '')}</dd>
      <dt>证据</dt><dd>${n.st} / ${n.cf}</dd>
      <dt>度数</dt><dd>入 ${n.inn} · 出 ${n.out} · 合计 ${n.deg}</dd>
      <dt>连通块</dt><dd>${n.comp || '—'}</dd>
    </div>
    ${n.d ? `<p>${n.d}</p>` : ''}
    ${n.tags.length ? `<div>${n.tags.map(t => `<span class="tag">${t}</span>`).join('')}</div>` : ''}
    <div class="rels"><h3>关系（${rows.length}）</h3>${rels}</div>`;
  P.querySelectorAll('[data-go]').forEach(b => b.addEventListener('click', ev => {
    ev.stopPropagation(); const i = +b.dataset.go; select(i);
    const m = byI(i); view.x = stage.clientWidth / 2 - m.x * view.k;
    view.y = stage.clientHeight / 2 - m.y * view.k; apply();
  }));
}
function members(n) {
  const ms = n.k === 'th' ? D.nodes.filter(m => m.k === 'tp' && m.th === n.id)
                          : D.nodes.filter(m => m.k === 'card' && 'topic:' + m.tp === n.id);
  return ms.sort((a, b) => b.deg - a.deg)
    .map(m => `<button class="rel" data-go="${m.i}">${m.t}</button>`).join('');
}

// ---------- 控件 ----------
document.getElementById('c-struct').onchange = e => document.body.classList.toggle('hide-struct', !e.target.checked);
document.getElementById('c-rel').onchange = e => document.body.classList.toggle('hide-rel', !e.target.checked);
document.getElementById('c-blank').onchange = e => document.body.classList.toggle('hide-blank', !e.target.checked);
document.getElementById('c-un').onchange = e => document.body.classList.toggle('hide-un', !e.target.checked);
document.getElementById('c-lab').onchange = e => svg.classList.toggle('lab', e.target.checked);
document.getElementById('b-reset').onclick = () => { clearLit(); userMoved = false; fit(); panel(null);
  try { history.replaceState(null, '', location.pathname); } catch (err) {} };
document.getElementById('b-shake').onclick = () => {
  // 重新排布：撒点重来一次，与 Python 那边同一套公式，所以收敛结果也是同一类图
  D.nodes.forEach((n, i) => {
    n.vx = n.vy = 0;
    if (n.ax !== undefined && n.ax !== null) {
      n.x = n.ax + (rnd() - .5) * 8; n.y = n.ay + (rnd() - .5) * 8;
    } else {
      const a = (i * GA) + 1.7, rad = 40 + Math.sqrt(i) * 26;
      n.x = Math.cos(a) * rad; n.y = Math.sin(a) * rad;
    }
  });
  alpha = 1; clearLit(); userMoved = false; run(ITERS, () => fit());
};
const bColor = document.getElementById('b-color');
let byTheme = false;
bColor.onclick = () => {
  byTheme = !byTheme;
  bColor.classList.toggle('on', byTheme);
  bColor.textContent = byTheme ? '按主题着色' : '按类型着色';
  D.nodes.forEach((n, i) => {
    if (n.k !== 'card') return;
    groups[i].querySelector('.dot').style.fill = byTheme ? (n.tc || '#9aa8b6') : n.color;
  });
};

// 类型图例：点一下把这一类关掉，方便看剩下的
const LEG = document.getElementById('legend');
const offTypes = new Set();
LEG.innerHTML = D.types.map(t =>
  `<span class="chip" data-ty="${t.id}"><i style="background:${t.c}"></i>${t.zh} ${t.n}</span>`).join('')
  + `<span class="chip" data-ty="__un"><i style="background:#fff;border:1px dashed #93a3b4"></i>未挂载 ${S.un}</span>`
  + `<span class="chip" data-ty="__blank"><i style="background:#fff;border:1.2px dashed #9aa8b6"></i>对端未建 ${S.blank}</span>`
  + `<span style="color:#9aa8b6">· 点图例可隐藏一类</span>`;
LEG.querySelectorAll('.chip').forEach(c => c.addEventListener('click', () => {
  const t = c.dataset.ty;
  if (offTypes.has(t)) offTypes.delete(t); else offTypes.add(t);
  c.classList.toggle('off', offTypes.has(t));
  D.nodes.forEach((n, i) => {
    const hide = (t === '__un' && n.k === 'card' && n.un) || (t === '__blank' && n.k === 'blank')
      || (n.k === 'card' && !n.un && n.ty === t);
    if (hide) groups[i].style.display = offTypes.has(t) ? 'none' : '';
  });
  D.links.forEach((l, li) => {
    const hidden = groups[l.s].style.display === 'none' || groups[l.t].style.display === 'none';
    paths[li].style.display = hidden ? 'none' : '';
  });
}));

// 搜索
const q = document.getElementById('q');
q.addEventListener('input', () => {
  const s = q.value.trim().toLowerCase();
  document.querySelectorAll('.node.hit').forEach(g => g.classList.remove('hit'));
  document.getElementById('count').textContent = '';
  if (!s) { clearLit(); panel(null); return; }
  let hit = 0;
  D.nodes.forEach((n, i) => {
    let yes = (n.t + ' ' + (n.en || '') + ' ' + (n.al || []).join(' ') + ' ' + (n.tags || []).join(' ')
      + ' ' + (n.ty || '') + ' ' + (n.sub || '')).toLowerCase().includes(s);
    if (!yes) {
      yes = D.links.some(l => (l.s === i || l.t === i) && (l.p || '').toLowerCase().includes(s));
    }
    if (yes) { groups[i].classList.add('hit'); hit++; }
  });
  document.getElementById('count').textContent = hit ? `命中 ${hit} 个节点` : '没命中';
});

// ---------- 起 ----------
draw(); fit();
panel(null);
// 深链：#节点 id 直接打开
(function () {
  const h = decodeURIComponent(location.hash.slice(1));
  if (!h) return;
  const i = D.nodes.findIndex(n => n.id === h);
  if (i >= 0) { select(i); view.x = stage.clientWidth / 2 - D.nodes[i].x * view.k;
    view.y = stage.clientHeight / 2 - D.nodes[i].y * view.k; apply(); }
})();
// 首帧的容器尺寸未必已经定下来（字体、图例换行、滚动条都会改），等 load 再校一次；
// 之后交给 ResizeObserver——窗口变窄时图例换行会让容器矮一截，只看 window.resize 抓不到
window.addEventListener('load', () => fit(0.97));
if (window.ResizeObserver) new ResizeObserver(() => { if (!userMoved) fit(0.97); }).observe(stage);
</script>
</body>
</html>
"""


def write(html: str) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    OUT_HTML.write_text(html, encoding="utf-8", newline="\n")
    print("已写出 %s（%.0f KB）" % (OUT_HTML.relative_to(ROOT), len(html.encode("utf-8")) / 1024))


def check(html: str) -> int:
    if not OUT_HTML.exists():
        print("  ! 产物不存在，先跑一次 python graph_force.py")
        return 1
    disk = OUT_HTML.read_text(encoding="utf-8")
    if disk == html:
        print("  ✓ 与磁盘一致")
        return 0
    print("  ! 与磁盘不一致：重跑 python graph_force.py")
    return 1


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    doc = build_doc()
    html = render_html(doc)
    ok, msg = GH.js_syntax_ok(html)
    if ok is False:
        print("  ! 内联脚本语法错误，未写文件：")
        for ln in (msg if isinstance(msg, list) else [msg]):
            print("    " + str(ln))
        return 1
    if a.check:
        return check(html)
    write(html)
    # 把合并视图需要的力导坐标单独落盘；graph_view 直接读，省去重复布局。
    cache = {
        "nodes": [{"id": n["id"], "x": n["x"], "y": n["y"], "r": n["r"]}
                  for n in doc["nodes"]],
        "layout": doc["layout"],
        "type_color": dict(TYPE_COLOR),
        "fallback": FALLBACK,
    }
    FORCE_CACHE.write_text(
        json.dumps(cache, ensure_ascii=False, separators=(",", ":")), encoding="utf-8",
        newline="\n")
    s = doc["stats"]
    print("知识元 %d（未挂载 %d）／簇 %d／主题 %d／正式关系 %d／零关系 %d／对端未建 %d"
          % (s["ku"], s["un"], s["topic"], s["theme"], s["rel"], s["iso"], s["blank"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
