#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""运行时第二件：关系图。

把索引里的 113 条边做成图，回答索引答不了的三件事：
    1. 库分成几块，哪块最大，哪几条卡各自孤立；
    2. 双向配对到底配上了多少条（索引只列谓词有没有逆词，不查实边）；
    3. 哪几条边是桥——拆掉就把整块劈成两半，也就是最经不起改的断言。

图只按卡片写的边搭，不推断、不补边：未建端点作为「空节点」入图，
用虚线标出来，不假装它已经有内容。

    runtime/build/72-graph.json
    runtime/build/72-graph.md

用法：
    python graph.py            生成
    python graph.py --check    只比对
    python graph.py --path 手斧  查两点间最短路径（可给两个 slug）
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter, defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "step6"))
import index as IX  # noqa: E402

OUT = ROOT / "runtime" / "build"

# 包含关系的三个谓词在契约里不是对合的：
#     part_of -> contains -> member_of -> contains
# 卡片实际又用 `includes_unit` 与 `part_of` 配对。硬按 schema 的逆词核，
# 这一族会被判成「缺反向」，其实是词表自相矛盾。这里把可接受的逆词显式摊开，
# 同义的一律记 `paired_synonym`，让契约问题以数据的形式露出来，而不是被悄悄放过。
ACCEPT = {
    "part_of": ("contains", "includes_unit"),
    "includes_unit": ("part_of", "member_of"),
    "contains": ("part_of",),
    # 相关人物／机构是对称弱关联，卡片两侧有时用不同的 associated_* 词，
    # 两种写法都算配上；不是「缺反向」。
    "associated_person": ("associated_person", "associated_institution"),
    "associated_institution": ("associated_institution", "associated_person"),
}


def build():
    idx, _ = IX.build()
    cards = {c["ku_id"]: c for c in idx["cards"]}
    by_slug = {c["slug"]: c for c in idx["cards"]}
    edges = idx["edges"]

    nodes = {}
    for c in idx["cards"]:
        nodes[c["ku_id"]] = {"ku": c["ku_id"], "slug": c["slug"], "built": True,
                             "title": c["title"], "type": c["type"],
                             "sub_type": c["sub_type"], "in": 0, "out": 0}
    for e in edges:
        ku = "units/" + e["to_ku"] if e["to_ku"] else None
        if ku and ku not in nodes:
            nodes[ku] = {"ku": ku, "slug": e["to_ku"], "built": False,
                         "title": e["to_name"], "type": None, "sub_type": None,
                         "in": 0, "out": 0}
        e["to_ku_full"] = ku

    for e in edges:
        if e["from"] in nodes:
            nodes[e["from"]]["out"] += 1
        if e.get("to_ku_full") in nodes:
            nodes[e["to_ku_full"]]["in"] += 1

    # ---------- 弱连通分量（只连已建卡；空节点只挂在父节点上，不桥接） ----------
    parent = {ku: ku for ku in nodes if nodes[ku]["built"]}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb

    for e in edges:
        if e["built"]:
            union(e["from"], e["to_ku_full"])
    comp = defaultdict(list)
    for ku in parent:
        comp[find(ku)].append(ku)
    comps = []
    for members in comp.values():
        types = Counter(nodes[k]["type"] for k in members)
        comps.append({"size": len(members), "members": sorted(nodes[k]["slug"] for k in members),
                      "types": dict(sorted(types.items()))})
    comps.sort(key=lambda c: (-c["size"], c["members"][0]))
    cid = {}
    for i, c in enumerate(comps, 1):
        c["id"] = "C%d" % i
        for s in c["members"]:
            cid[s] = c["id"]
    for ku, n in nodes.items():
        n["component"] = cid.get(n["slug"]) if n["built"] else None

    # ---------- 双向配对核对 ----------
    trip = {(e["from"], e["to_ku_full"], e["predicate"]) for e in edges}
    inv = idx["inverse"]
    pair = []
    for e in edges:
        want = inv.get(e["predicate"])
        pg = {"from": e["from"], "to": e["to_ku_full"], "predicate": e["predicate"],
              "inverse": want}
        if not want:
            pg["status"] = "no_inverse"
        elif not e["built"]:
            pg["status"] = "target_unbuilt"
        elif (e["to_ku_full"], e["from"], want) in trip:
            pg["status"] = "paired"
        else:
            alt = [q for q in ACCEPT.get(e["predicate"], ()) if q != want
                   and (e["to_ku_full"], e["from"], q) in trip]
            pg["status"] = "paired_synonym" if alt else "missing"
            if alt:
                pg["via"] = alt[0]
        tgt = nodes.get(e["to_ku_full"]) or {}
        pg["to_type"] = tgt.get("type")
        pg["to_sub"] = tgt.get("sub_type")
        pair.append(pg)
    pstat = Counter(p["status"] for p in pair)

    # ---------- 桥边（拆掉就断开）：113 条边暴力枚举即可 ----------
    built_edges = [e for e in edges if e["built"]]
    bridges = []
    for i, e in enumerate(built_edges):
        par = {ku: ku for ku in parent}

        def f(x):
            while par[x] != x:
                par[x] = par[par[x]]
                x = par[x]
            return x

        for j, o in enumerate(built_edges):
            if i == j:
                continue
            ra, rb = f(o["from"]), f(o["to_ku_full"])
            if ra != rb:
                par[ra] = rb
        if f(e["from"]) != f(e["to_ku_full"]):
            bridges.append({"from": nodes[e["from"]]["slug"], "predicate": e["predicate"],
                            "to": nodes[e["to_ku_full"]]["slug"]})

    deg = sorted(nodes.values(), key=lambda n: (-(n["in"] + n["out"]), n["slug"]))
    graph = {
        "note": "生成物：改卡片后重跑 `python graph.py`；空白节点是标了「待建」的端点，不是卡。",
        "stats": {"nodes": len(nodes), "built": sum(1 for n in nodes.values() if n["built"]),
                  "blank": sum(1 for n in nodes.values() if not n["built"]),
                  "edges": len(edges), "components": len(comps), "bridges": len(bridges),
                  "pairing": dict(sorted(pstat.items()))},
        "nodes": sorted(nodes.values(), key=lambda n: (n["built"] is False, n["slug"])),
        "edges": [{"from": e["from"], "to": e["to_ku_full"], "predicate": e["predicate"],
                   "inverse": inv.get(e["predicate"]), "built": e["built"],
                   "pending": e["pending"]} for e in edges],
        "components": comps,
        "pairing": pair,
        "bridges": bridges,
    }
    return graph, render_md(graph)


def render_md(g: dict) -> str:
    s = g["stats"]
    deg = sorted(g["nodes"], key=lambda n: (-(n["in"] + n["out"]), n["slug"]))
    L = ["# 72 关系图（第 1 章 · %d 个节点）\n" % s["nodes"],
         "生成物：改卡片后重跑 `python graph.py`。空节点（`built: false`）是卡片里标了"
         "「待建」的端点，不是卡，只画出来看缺口，不算内容。\n"]

    L.append("## 规模\n")
    L.append("| 项 | 数 |\n|---|---|")
    L.append("| 节点（已建卡） | %d |" % s["built"])
    L.append("| 空节点（未建端点） | %d |" % s["blank"])
    L.append("| 边 | %d |" % s["edges"])
    L.append("| 连通块 | %d |" % s["components"])
    L.append("| 桥边 | %d |" % s["bridges"])
    L.append("")

    L.append("## 连通块\n")
    L.append("| 块 | 卡数 | 类型构成 |\n|---|---|---|")
    for c in g["components"]:
        L.append("| %s | %d | %s |" % (c["id"], c["size"],
                 "、".join("%s %d" % (k, v) for k, v in sorted(c["types"].items(), key=lambda kv: -kv[1]))))
    L.append("")
    L.append("各块成员：\n")
    for c in g["components"]:
        L.append("- **%s**（%d）：%s" % (c["id"], c["size"], "、".join("`%s`" % m for m in c["members"])))
    L.append("")

    L.append("## 双向配对\n")
    L.append("配对指：A 写了 `p` 指向 B，B 也写了逆词指回 A。"
             "「无逆词」是谓词本身没有配对定义（`associated_*` 这一族），不是漏写；"
             "「对方未建」等补卡后再核。\n")
    L.append("| 结果 | 边 |\n|---|---|")
    for k, z in (("paired", "已配对（契约逆词）"), ("paired_synonym", "已配对（同义逆词）"),
                 ("missing", "**缺反向**"), ("no_inverse", "谓词无逆词"),
                 ("target_unbuilt", "对方卡未建")):
        L.append("| %s | %d |" % (z, g["stats"]["pairing"].get(k, 0)))
    L.append("")
    syn = [p for p in g["pairing"] if p["status"] == "paired_synonym"]
    if syn:
        by = Counter((p["predicate"], p["via"]) for p in syn)
        L.append("同义逆词的意思：卡片用 %s 这类组合配对，契约的逆词表里没有这一对。"
                 "本库实际用到的是 %s。这不是卡片写错，是词表没覆盖——"
                 "`part_of → contains → member_of → contains` 这三词在 `22-instance.schema.json` "
                 "里构不成两两对合，`includes_unit` 又与 `contains` 同义并存。\n"
                 % ("、".join("`%s`↔`%s`" % k for k in by), "、".join(
                     "`%s`↔`%s` ×%d" % (k[0], k[1], v) for k, v in sorted(by.items()))))
    miss = [p for p in g["pairing"] if p["status"] == "missing"]
    if miss:
        # 「器物 part_of 某时期」这一族单独列：源内只给了「某器物出自某时代」，
        # 时代卡反过来写「本时代包含此器物」既写不出界也没意义，属谓词缺口，不是漏写。
        period = [p for p in miss if p["predicate"] == "part_of" and p.get("to_sub") == "period_name"]
        other = [p for p in miss if p not in period]
        if other:
            L.append("缺反向（对端卡已建、契约有逆词、对端没写）：\n")
            L.append("| 从 | 谓词 | 到 | 对端类型 | 对端应写 |\n|---|---|---|---|---|")
            for p in other:
                L.append("| `%s` | `%s` | `%s` | %s/%s | `%s` |" % (
                    p["from"].replace("units/", ""), p["predicate"],
                    (p["to"] or "").replace("units/", ""), p.get("to_type"), p.get("to_sub"),
                    p["inverse"]))
            L.append("")
        if period:
            L.append("器物 → 时期（%d 条），单列而不算漏写：\n" % len(period))
            L.append("| 器物 | 谓词 | 时期 |\n|---|---|---|")
            for p in period:
                L.append("| `%s` | `%s` | `%s` |" % (
                    p["from"].replace("units/", ""), p["predicate"],
                    (p["to"] or "").replace("units/", "")))
            L.append("")
            L.append("这 %d 条用的是 `part_of`，但语义是「年代归属」，不是「组成部分」。"
                     "受控 97 谓词里没有 `dated_to`／`belongs_to_period` 这一对，"
                     "时代卡也就没法写一句自然的反向（「本时代包含这件器物」既写不完也没信息量）。"
                     "这是**谓词缺口**，不是卡片漏写：补词之前，这一族只能单向。\n" % len(period))

    L.append("## 桥边\n")
    if g["bridges"]:
        L.append("拆掉任一条，所在块就分成两半。改这几条断言要格外小心，"
                 "它们是本库最经不起改的地方。\n")
        L.append("| 从 | 谓词 | 到 |\n|---|---|---|")
        for b in g["bridges"]:
            L.append("| `%s` | `%s` | `%s` |" % (b["from"], b["predicate"], b["to"]))
    else:
        L.append("无（没有一条边是唯一通路）。")
    L.append("")

    L.append("## 度数\n")
    L.append("| 节点 | 入 | 出 | 类型 |\n|---|---|---|---|")
    for n in deg[:12]:
        L.append("| `%s` | %d | %d | %s |" % (n["slug"], n["in"], n["out"], n["type"] or "（未建）"))
    L.append("")
    iso = [n for n in g["nodes"] if n["built"] and n["in"] + n["out"] == 0]
    L.append("- 不出不进：%d 张%s" % (len(iso), ("（" + "、".join("`%s`" % n["slug"] for n in iso) + "）") if iso else ""))
    one = [n for n in g["nodes"] if n["built"] and n["in"] + n["out"] == 1]
    L.append("- 只有一条边：%d 张%s" % (len(one), ("（" + "、".join("`%s`" % n["slug"] for n in one) + "）") if one else ""))
    L.append("")
    L.append("## 查法\n")
    L.append("```\npython graph.py --path 手斧 奥瑞纳\n```")
    return "\n".join(L) + "\n"


def path_of(g: dict, a: str, b: str) -> list:
    """两个 slug 之间最短路径（无向，空节点不参与）。"""
    ku2slug = {n["ku"]: n["slug"] for n in g["nodes"]}
    adj = defaultdict(list)
    for e in g["edges"]:
        if not e["built"]:
            continue
        u, v = ku2slug[e["from"]], ku2slug[e["to"]]
        adj[u].append((v, str(e["predicate"])))
        adj[v].append((u, "←" + str(e["inverse"] or "?")))
    if a not in adj and a not in ku2slug.values():
        return []
    prev, q = {a: None}, deque([a])
    while q:
        u = q.popleft()
        if u == b:
            break
        for v, p in adj[u]:
            if v not in prev:
                prev[v] = (u, p)
                q.append(v)
    if b not in prev:
        return []
    out, cur = [], b
    while prev[cur]:
        u, p = prev[cur]
        out.append((u, p, cur))
        cur = u
    return list(reversed(out))


def write(g: dict, md: str) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "72-graph.json").write_text(json.dumps(g, ensure_ascii=False, indent=1) + "\n",
                                       encoding="utf-8", newline="\n")
    (OUT / "72-graph.md").write_text(md, encoding="utf-8", newline="\n")
    s = g["stats"]
    print("已生成 2 个文件：节点 %d（空 %d）／边 %d／块 %d／桥 %d｜配对 %s"
          % (s["nodes"], s["blank"], s["edges"], s["components"], s["bridges"],
             "、".join("%s %d" % (k, v) for k, v in s["pairing"].items())))


def check(g: dict, md: str) -> int:
    bad = []
    for name, text in (("72-graph.json", json.dumps(g, ensure_ascii=False, indent=1) + "\n"),
                       ("72-graph.md", md)):
        p = OUT / name
        if not p.exists() or p.read_text(encoding="utf-8") != text:
            bad.append(name)
    if bad:
        print("漂移：%s，重跑 `python graph.py`。" % "、".join(bad))
        return 1
    print("关系图产物与重算一致（2 个文件）。")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="关系图：生成／校验／查路径")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--path", nargs=2, metavar=("起", "止"))
    a = ap.parse_args()
    g, md = build()
    if a.path:
        p = path_of(g, *a.path)
        if not p:
            print("两点不连通（或 slug 写错）。")
            return 1
        print("%s → %s（%d 步）\n" % (a.path[0], a.path[1], len(p)))
        for u, pred, v in p:
            print("  %-30s --%-18s--> %s" % (u, pred, v))
        return 0
    if a.check:
        return check(g, md)
    write(g, md)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
