#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""专题力导图：把 专题数据.json 的节点与关系揉成一张力导向图。

为什么单独做一份而不是直接截 75-force.html：全库力导图有 1552 个节点，
放大了是糊、缩小了是尘。报告要用的是"本专题这 15 个知识元怎么凭关系聚起来"，
所以只取专题数据，力参数与配色沿用 graph_force.py 的那一套（斥力 + 弹力 + 微重力），
种子固定，同一份数据每次给出同一张图。

排版五步，缺一步就糊：
    ① 三个力把节点揉开（种子固定，可复现）
    ② 硬分离：圆心距不足「两半径 + 22」就沿连线各退一半
    ③ 整体缩放平移进画布（按预估的标签边距留白，不是只留圆点）
    ④ 节点标签：四个方位，按「压到别的东西」的面积挑最干净的
    ⑤ 边标签：沿边 5 个位置 × 5 个法向偏移，同样按压到的面积挑
    ⑥ 若标签仍出界，扩大边距重排，最多三轮

文字框一律由 (锚点, 对齐方式, 字号) 直接算出来，画的时候用的是同一套数——
早一版标签出界、压圆，就是因为框和文字各算一套。

用法：
    python build_force_view.py                 生成三张视图
    python build_force_view.py --check         只比对已生成文件是否与当前数据一致
"""

from __future__ import annotations

import argparse
import json
import math
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / "专题数据.json"
OUT = HERE / "图谱"

TYPE_COLOR = {
    "term": "#2f6fa8", "work": "#4a90a4", "place": "#5b9e6b",
    "publication": "#8a6fb0", "person": "#c0623f", "material": "#b08a3e",
    "group": "#b0557f", "procedure": "#6b7f9e", "taxon": "#3d8f8f",
    "institution": "#7a6a55", "concept": "#9a7b2f", "event": "#a04e4e",
}
FALLBACK = "#8d9aa8"
TYPE_NAME = {
    "person": "人物", "work": "作品", "institution": "机构",
    "movement": "流派", "publication": "文献",
}

ITERS = 1800
GRAV = 0.0065
VDECAY = 0.42
ADECAY = 0.993
CH_BASE, CH_K = 340.0, 72.0
REST, W_REL = 470.0, 0.038

W, H = 1440, 900
HEAD = 124            # 标题区高度
FOOT = 58             # 图例区高度
FS_NODE, FS_EDGE = 25.0, 14.5

VIEWS = {
    "overview": {
        "file": "03-专题力导图-全局",
        "title": "专题力导图　全部知识元与关系",
        "sub": "15 个知识元 · 18 条定向关系 · 位置由斥力、弹力与微重力生成，非人工排布",
        "nodes": None,
    },
    "morris": {
        "file": "04-专题力导图-思想与住宅",
        "title": "专题力导图　思想来源、住宅与公司",
        "sub": "拉斯金 → 莫里斯 → 红屋与莫里斯公司：思想如何落到一栋房子和一家公司",
        "nodes": ["arts-and-crafts-movement", "john-ruskin", "william-morris",
                  "art-of-the-people-1879", "philip-webb", "red-house-1860",
                  "morris-marshall-faulkner", "charles-robert-ashbee"],
    },
    "vienna": {
        "file": "05-专题力导图-组织与器物",
        "title": "专题力导图　工坊组织与具体器物",
        "sub": "手工艺行会 → 维也纳工坊 → 托盘茶具：组织范本沿三条设计线落到一件器物",
        "nodes": ["charles-robert-ashbee", "guild-of-handicraft", "ashbee-peacock-brooch-1900",
                  "wiener-werkstatte", "josef-hoffmann", "koloman-moser",
                  "carl-otto-czeschka", "wiener-tea-service-1906"],
    },
}


# 图内简称：全名在正文 4.1 的分类表里都有，图上用全名会把中心挤成一团糊字。
# 图注里会写明"标签为简称，完整名称见 4.1 节"。
SHORT = {
    "arts-and-crafts-movement": "工艺美术运动",
    "john-ruskin": "拉斯金",
    "william-morris": "莫里斯",
    "art-of-the-people-1879": "《人民的艺术》",
    "philip-webb": "韦伯",
    "red-house-1860": "红屋",
    "morris-marshall-faulkner": "莫里斯公司",
    "charles-robert-ashbee": "阿什比",
    "guild-of-handicraft": "行会与学校",
    "ashbee-peacock-brooch-1900": "孔雀胸针",
    "josef-hoffmann": "霍夫曼",
    "koloman-moser": "莫泽",
    "wiener-werkstatte": "维也纳工坊",
    "wiener-tea-service-1906": "托盘茶具",
    "carl-otto-czeschka": "切施卡",
}


def radius_of(deg: int) -> float:
    return 14.0 + math.sqrt(max(deg, 1)) * 6.2


def gather(view: dict, raw: dict) -> tuple[list[dict], list[dict]]:
    keep = view["nodes"]
    nodes = [n for n in raw["nodes"] if keep is None or n["id"] in keep]
    ids = {n["id"] for n in nodes}
    rels = [r for r in raw["relations"] if r["from"] in ids and r["to"] in ids]
    deg = {i: 0 for i in ids}
    for r in rels:
        deg[r["from"]] += 1
        deg[r["to"]] += 1
    out = []
    for n in nodes:
        t = n.get("type", "")
        out.append({
            "id": n["id"], "label": SHORT.get(n["id"], n["title"]),
            "full": n["title"], "ty": t,
            "color": TYPE_COLOR.get(t, FALLBACK),
            "r": radius_of(deg[n["id"]]), "deg": deg[n["id"]],
        })
    links = [{"s": r["from"], "t": r["to"], "p": r["predicate"]} for r in rels]
    return out, links


# ---------------------------------------------------------------- 力与分离

def force_layout(nodes, links, seed: int = 20261209) -> None:
    n = len(nodes)
    rnd = random.Random(seed)
    ga = math.pi * (3 - math.sqrt(5))
    x0, y0 = W / 2.0, HEAD + (H - HEAD - FOOT) / 2.0
    for i, x in enumerate(nodes):
        rad = 40 + math.sqrt(i) * 46
        a = i * ga
        x["x"] = x0 + math.cos(a) * rad + (rnd.random() - .5) * 24
        x["y"] = y0 + math.sin(a) * rad + (rnd.random() - .5) * 24
        x["vx"] = x["vy"] = 0.0
        x["ch"] = -(CH_BASE + x["r"] * CH_K)
    idx = {x["id"]: i for i, x in enumerate(nodes)}
    alpha = 1.0
    for _ in range(ITERS):
        for i in range(n):
            A = nodes[i]
            for j in range(i + 1, n):
                B = nodes[j]
                dx, dy = A["x"] - B["x"], A["y"] - B["y"]
                d2 = dx * dx + dy * dy
                if d2 < 1.0:
                    d2, dx = 1.0, 0.7
                d = math.sqrt(d2)
                f = (A["ch"] * B["ch"]) / d2
                ux, uy = dx / d, dy / d
                A["vx"] += f * ux
                A["vy"] += f * uy
                B["vx"] -= f * ux
                B["vy"] -= f * uy
        for L in links:
            A, B = nodes[idx[L["s"]]], nodes[idx[L["t"]]]
            dx, dy = B["x"] - A["x"], B["y"] - A["y"]
            d = math.hypot(dx, dy) or 1.0
            f = (d - REST) * W_REL
            ux, uy = dx / d, dy / d
            A["vx"] += f * ux
            A["vy"] += f * uy
            B["vx"] -= f * ux
            B["vy"] -= f * uy
        for x in nodes:
            x["vx"] += (x0 - x["x"]) * GRAV * alpha * 30
            x["vy"] += (y0 - x["y"]) * GRAV * alpha * 30
            x["vx"] *= VDECAY
            x["vy"] *= VDECAY
            x["x"] += x["vx"] * alpha
            x["y"] += x["vy"] * alpha
        alpha *= ADECAY


def settle(nodes, links, rounds: int = 260, alpha0: float = 0.35) -> None:
    idx = {x["id"]: i for i, x in enumerate(nodes)}
    for x in nodes:
        x["vx"] = x["vy"] = 0.0
    alpha = alpha0
    for _ in range(rounds):
        for L in links:
            A, B = nodes[idx[L["s"]]], nodes[idx[L["t"]]]
            dx, dy = B["x"] - A["x"], B["y"] - A["y"]
            d = math.hypot(dx, dy) or 1.0
            f = (d - REST) * W_REL
            ux, uy = dx / d, dy / d
            A["vx"] += f * ux
            A["vy"] += f * uy
            B["vx"] -= f * ux
            B["vy"] -= f * uy
        for x in nodes:
            x["vx"] *= 0.35
            x["vy"] *= 0.35
            x["x"] += x["vx"] * alpha
            x["y"] += x["vy"] * alpha
        alpha *= 0.994


def separate(nodes, gap: float = 28.0, rounds: int = 400) -> None:
    n = len(nodes)
    for _ in range(rounds):
        moved = False
        for i in range(n):
            A = nodes[i]
            for j in range(i + 1, n):
                B = nodes[j]
                dx, dy = B["x"] - A["x"], B["y"] - A["y"]
                d = math.hypot(dx, dy) or 1e-6
                need = A["r"] + B["r"] + gap
                if d >= need:
                    continue
                push = (need - d) / 2.0 + 0.4
                ux, uy = dx / d, dy / d
                A["x"] -= ux * push
                A["y"] -= uy * push
                B["x"] += ux * push
                B["y"] += uy * push
                moved = True
        if not moved:
            break


def fit_circles(nodes, ml: float, mr: float, mt: float, mb: float) -> None:
    left, right = ml, W - mr
    top, bottom = HEAD + mt, H - FOOT - mb
    xs = [n["x"] for n in nodes]
    ys = [n["y"] for n in nodes]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    s = min(1.0,
            (right - left) / max(x1 - x0, 1e-6),
            (bottom - top) / max(y1 - y0, 1e-6))
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    for n in nodes:
        n["x"] = (n["x"] - cx) * s + (left + right) / 2
        n["y"] = (n["y"] - cy) * s + (top + bottom) / 2
        n["r"] = radius_of(n["deg"]) * s
    for n in nodes:
        n["x"] = min(max(n["x"], left + n["r"]), right - n["r"])
        n["y"] = min(max(n["y"], top + n["r"]), bottom - n["r"])


# ---------------------------------------------------------------- 文字框

def text_box(x: float, y: float, s: str, fs: float, anchor: str,
             mono: bool = False) -> tuple[float, float, float, float]:
    """(左, 上, 宽, 高)。x,y 是基线锚点，与 SVG 的 text 完全对应。"""
    w = len(s) * (fs * 0.60 if mono else fs * 1.02) + 10
    h = fs * 1.36
    if anchor == "start":
        left = x
    elif anchor == "end":
        left = x - w
    else:
        left = x - w / 2
    return (left, y - fs * 1.02, w, h)


def overlap(a, b) -> float:
    ox = min(a[0] + a[2], b[0] + b[2]) - max(a[0], b[0])
    oy = min(a[1] + a[3], b[1] + b[3]) - max(a[1], b[1])
    return max(0.0, ox) * max(0.0, oy)


def out_of_bounds(r, m: float = 6.0) -> float:
    v = 0.0
    if r[0] < m:
        v += m - r[0]
    if r[0] + r[2] > W - m:
        v += r[0] + r[2] - (W - m)
    if r[1] < HEAD - 6:
        v += HEAD - 6 - r[1]
    if r[1] + r[3] > H - FOOT + 6:
        v += r[1] + r[3] - (H - FOOT + 6)
    return v


def place_node_labels(nodes, obstacles):
    placed = []
    for nd in nodes:
        best = None
        for dx, dy, anchor in [
            (nd["r"] + 19, 9, "start"),
            (-nd["r"] - 19, 9, "end"),
            (0, nd["r"] + 34, "middle"),
            (0, -nd["r"] - 16, "middle"),
            (nd["r"] * 0.75 + 16, -nd["r"] * 0.75, "start"),
            (-nd["r"] * 0.75 - 16, nd["r"] * 0.75 + 12, "end"),
        ]:
            x, y = nd["x"] + dx, nd["y"] + dy
            rect = text_box(x, y, nd["label"], FS_NODE, anchor)
            cost = 0.0
            for ob in obstacles:
                cost += overlap(rect, ob) * 8.0
            for ob in placed:
                cost += overlap(rect, ob) * 8.0
            cost += out_of_bounds(rect) * 400.0
            if best is None or cost < best[0]:
                best = (cost, x, y, anchor, rect)
        _, x, y, anchor, rect = best
        nd["lx"], nd["ly"], nd["anchor"] = x, y, anchor
        placed.append(rect)
    return placed


def place_edge_labels(links, nodes, obstacles, placed):
    """边标签：沿边取 7 个位置 × 13 个法向偏移，按压到的面积挑。

    挑完还要过一道门槛：任何候选都要压到东西超过 200 px²，就干脆不画这条边的
    谓词标签——图上一小片糊字，比缺一个标签更糟。测量时把跳过的条数报出来。
    """
    idx = {n["id"]: n for n in nodes}
    for L in links:
        A, B = idx[L["s"]], idx[L["t"]]
        dx, dy = B["x"] - A["x"], B["y"] - A["y"]
        d = math.hypot(dx, dy) or 1.0
        ux, uy = dx / d, dy / d
        nx, ny = -uy, ux
        best = None
        for t in (0.28, 0.35, 0.42, 0.5, 0.58, 0.65, 0.72):
            px, py = A["x"] + ux * d * t, A["y"] + uy * d * t
            for off in (-58, -46, -34, -24, -15, -8, 0, 8, 15, 24, 34, 46, 58):
                x, y = px + nx * off, py + ny * off + FS_EDGE * 0.35
                rect = text_box(x, y, L["p"], FS_EDGE, "middle", mono=True)
                hit = 0.0
                for ob in obstacles:
                    hit += overlap(rect, ob)
                for ob in placed:
                    hit += overlap(rect, ob)
                cost = hit * 22.0 + out_of_bounds(rect) * 400.0
                cost += abs(off) * 1.8 + abs(t - 0.5) * 26.0
                if best is None or cost < best[0]:
                    best = (cost, x, y, rect, hit)
        _, x, y, rect, hit = best
        if hit > 60.0:
            L["skip"] = True
            continue
        L["lx"], L["ly"] = x, y
        placed.append(rect)
    return placed


# ---------------------------------------------------------------- 渲染

def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def render(view, nodes, links) -> str:
    idx = {x["id"]: x for x in nodes}
    p = []
    p.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
             f'font-family="Microsoft YaHei, PingFang SC, Segoe UI, sans-serif">')
    p.append('<defs><marker id="ar" viewBox="0 0 10 10" refX="8.4" refY="5" markerWidth="6.2" '
             'markerHeight="6.2" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#7d9ab5"/></marker>'
             '<filter id="sh" x="-40%" y="-40%" width="180%" height="180%">'
             '<feDropShadow dx="0" dy="1.6" stdDeviation="2.2" flood-color="#26374a" flood-opacity="0.17"/>'
             '</filter></defs>')
    p.append(f'<rect width="{W}" height="{H}" fill="#ffffff"/>')
    p.append(f'<text x="48" y="52" font-size="32" font-weight="700" fill="#1f2d3d">{esc(view["title"])}</text>')
    p.append(f'<text x="48" y="88" font-size="18" fill="#6b7c8f">{esc(view["sub"])}</text>')
    p.append(f'<line x1="48" y1="104" x2="{W - 48}" y2="104" stroke="#e3ebf3" stroke-width="1.6"/>')

    for L in links:
        A, B = idx[L["s"]], idx[L["t"]]
        dx, dy = B["x"] - A["x"], B["y"] - A["y"]
        d = math.hypot(dx, dy) or 1.0
        ux, uy = dx / d, dy / d
        sx, sy = A["x"] + ux * (A["r"] + 3), A["y"] + uy * (A["r"] + 3)
        tx, ty = B["x"] - ux * (B["r"] + 11), B["y"] - uy * (B["r"] + 11)
        p.append(f'<line x1="{sx:.1f}" y1="{sy:.1f}" x2="{tx:.1f}" y2="{ty:.1f}" '
                 f'stroke="#9db4c9" stroke-width="1.9" opacity="0.9" marker-end="url(#ar)"/>')
    for nd in nodes:
        p.append(f'<circle cx="{nd["x"]:.1f}" cy="{nd["y"]:.1f}" r="{nd["r"]:.1f}" '
                 f'fill="{nd["color"]}" fill-opacity="0.93" stroke="#ffffff" stroke-width="2.4" '
                 f'filter="url(#sh)"/>')
    for L in links:
        if L.get("skip"):
            continue
        p.append(f'<text x="{L["lx"]:.1f}" y="{L["ly"]:.1f}" font-size="{FS_EDGE}" fill="#3f6280" '
                 f'font-family="Consolas, ui-monospace, monospace" text-anchor="middle" '
                 f'paint-order="stroke" stroke="#ffffff" stroke-width="5" stroke-linejoin="round">'
                 f'{esc(L["p"])}</text>')
    for nd in nodes:
        p.append(f'<text x="{nd["lx"]:.1f}" y="{nd["ly"]:.1f}" font-size="{FS_NODE}" '
                 f'text-anchor="{nd["anchor"]}" fill="#1e2c3a" paint-order="stroke" stroke="#ffffff" '
                 f'stroke-width="6.5" stroke-linejoin="round">{esc(nd["label"])}</text>')

    tys = []
    for nd in nodes:
        if nd["ty"] not in tys:
            tys.append(nd["ty"])
    ly0 = H - 26
    for i, t in enumerate(tys):
        x = 48 + i * 130
        p.append(f'<circle cx="{x}" cy="{ly0 - 5}" r="7.5" fill="{nd_color(t)}"/>')
        p.append(f'<text x="{x + 15}" y="{ly0}" font-size="17" fill="#4a5c70">'
                 f'{esc(TYPE_NAME.get(t, t))} {sum(1 for n in nodes if n["ty"] == t)}</text>')
    p.append(f'<text x="{W - 48}" y="{ly0}" font-size="14.5" fill="#93a0ac" text-anchor="end">'
             f'数据源：专题数据.json　力参数同 75-force.html（斥力 + 弹力 + 微重力，种子固定）</text>')
    p.append("</svg>")
    return "".join(p)


def nd_color(t: str) -> str:
    return TYPE_COLOR.get(t, FALLBACK)


def _boxes(nodes, links):
    obstacles = [(n["x"] - n["r"] - 5, n["y"] - n["r"] - 5,
                  n["r"] * 2 + 10, n["r"] * 2 + 10) for n in nodes]
    pl = place_node_labels(nodes, obstacles)
    pe = place_edge_labels(links, nodes, obstacles, pl)
    return obstacles + pl + pe


def _shrink(nodes, f: float, cx: float, cy: float) -> None:
    for n in nodes:
        n["x"] = (n["x"] - cx) * f + cx
        n["y"] = (n["y"] - cy) * f + cy
        n["r"] *= f


def compose(view, raw, ml=78, mr=78, mt=46, mb=46):
    nodes, links = gather(view, raw)
    force_layout(nodes, links)
    separate(nodes, gap=30.0)
    settle(nodes, links, rounds=220, alpha0=0.3)
    separate(nodes, gap=28.0)

    cx, cy = W / 2.0, HEAD + (H - HEAD - FOOT) / 2.0
    for _ in range(6):
        fit_circles(nodes, ml, mr, mt, mb)
        separate(nodes, gap=28.0)          # 缩放会让圆靠近，缩完必须再推一次
        boxes = _boxes(nodes, links)
        left = min(b[0] for b in boxes)
        right = max(b[0] + b[2] for b in boxes)
        top = min(b[1] for b in boxes)
        bot = max(b[1] + b[3] for b in boxes)
        over = (max(0.0, 8 - left) + max(0.0, right - (W - 8))
                + max(0.0, HEAD - 2 - top) + max(0.0, bot - (H - FOOT + 2)))
        if over < 1.0:
            break
        _shrink(nodes, 0.93, cx, cy)        # 收一圈给标签腾地方，再重排
        ml = max(52.0, ml - 2)
        mr = max(52.0, mr - 2)
    return nodes, links


def diagnose(nodes, links, name="") -> str:
    """量一下：圆压圆几对、标签互相压多大面积。调参靠这个，不靠眼睛。"""
    circ = [(n["x"] - n["r"], n["y"] - n["r"], n["r"] * 2, n["r"] * 2) for n in nodes]
    hit = 0
    for i in range(len(nodes)):
        for j in range(i + 1, len(nodes)):
            if overlap(circ[i], circ[j]) > 20:
                hit += 1
    obstacles = [(n["x"] - n["r"] - 5, n["y"] - n["r"] - 5, n["r"] * 2 + 10, n["r"] * 2 + 10) for n in nodes]
    pl = place_node_labels(nodes, obstacles)
    pe = place_edge_labels(links, nodes, obstacles, pl)
    bad_lab = sum(1 for i in range(len(pl)) for j in range(i + 1, len(pl)) if overlap(pl[i], pl[j]) > 60)
    bad_lab += sum(1 for a in pl for b in obstacles if overlap(a, b) > 60)
    bad_edge = sum(1 for i in range(len(pe)) for j in range(len(pl)) if overlap(pe[i], pl[j]) > 60)
    bad_edge += sum(1 for a in pe for b in obstacles if overlap(a, b) > 40)
    bad_edge += sum(1 for i in range(len(pe)) for j in range(i + 1, len(pe)) if overlap(pe[i], pe[j]) > 40)
    oob = sum(1 for b in pl + pe if out_of_bounds(b) > 2)
    skipped = sum(1 for L in links if L.get("skip"))
    return (f"{name}: 圆压圆 {hit} 对 | 节点标签冲突 {bad_lab} | 边标签冲突 {bad_edge} "
            f"| 出界 {oob} | 省略边标签 {skipped}/{len(links)}")


def build(view_key: str, raw: dict) -> tuple[Path, str]:
    view = VIEWS[view_key]
    nodes, links = compose(view, raw)
    svg = render(view, nodes, links)
    html = ('<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">'
            f'<title>{esc(view["title"])}</title>'
            '<style>html,body{margin:0;padding:0;background:#fff}svg{display:block}</style></head>'
            f'<body>{svg}</body></html>')
    return OUT / f'{view["file"]}.html', html


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--view", default="all")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--report", action="store_true")
    a = ap.parse_args()
    raw = json.loads(DATA.read_text(encoding="utf-8"))
    keys = list(VIEWS) if a.view == "all" else [a.view]
    bad = 0
    for k in keys:
        if a.report:
            view = VIEWS[k]
            nodes, links = compose(view, raw)
            print(diagnose(nodes, links, k))
            continue
        path, html = build(k, raw)
        if a.check:
            same = path.exists() and path.read_text(encoding="utf-8") == html
            print(("OK   " if same else "DIFF ") + path.name)
            bad += 0 if same else 1
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(html, encoding="utf-8", newline="\n")
            print("写入 " + path.name)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
