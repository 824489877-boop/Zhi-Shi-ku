#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第四步输入与产物的校验器。

检查的不是「文档写得好不好」，而是四类可判定的东西：

  C1 引用可回查   每个 ref 的行号存在，每条 quote 能在原文里找到
  C2 裁决合法     verdict 在词汇表内，目标类型／子类真实存在
  C3 目录闭合     add/promote 的裁决必须真的落到 catalog、section-map、profile
  C4 判定闭包     语料里并列考虑过的类型对，pairs 表里必须有声明

任一条失败即返回非零。用法：

    python step4/checks/validate_boundary.py
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

PKG = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from boundary import Ctx, GRAIN_IDS  # noqa: E402  单一事实源：与生成器共用同一套解析

errors: list[str] = []
warns: list[str] = []


def check(cond: bool, msg: str) -> None:
    if not cond:
        errors.append(msg)


def main() -> int:
    ctx = Ctx()

    # ---------------------------------------------------------------- C1 引用
    for c in ctx.cases:
        check(len(c["candidates"]) >= 2, f"{c['id']} 候选不足两个，裁决无意义")
        check(len(c.get("rule", "")) >= 20, f"{c['id']} 判据过短，写不出理由等于没裁")
        for ref in c["refs"]:
            check(ref_ok(ctx, ref), f"{c['id']} 的引用无法回查：{ref}")
    for cand in ctx.disc["candidates"]:
        for ev in cand.get("evidence", []):
            check(ref_ok(ctx, ev["ref"]), f"D:{cand['id']} 的引用无法回查：{ev['ref']}")
            if cand["id"] in ctx.active_ids or not ev["ref"].startswith("cards:"):
                check(quote_ok(ctx, ev["ref"], ev["quote"]),
                      f"D:{cand['id']} 的引文在 {ev['ref']} 里找不到：{ev['quote'][:24]}")

    # ---------------------------------------------------------------- C2 裁决
    vocab = {v["id"] for v in ctx.policy["verdicts"]}
    for c in ctx.cases:
        v = c["verdict"]
        if v == "none":
            continue
        tid, _, sid = v.partition("/")
        check(tid in ctx.active_ids, f"{c['id']} 裁决到未启用类型：{tid}")
        if sid:
            subs = [s["id"] for s in ctx.by_id.get(tid, {}).get("sub_types", [])]
            check(sid in subs, f"{c['id']} 裁决到不存在的子类：{tid}/{sid}")
        for cand in c["candidates"]:
            check(cand in ctx.active_ids, f"{c['id']} 的候选不是启用类型：{cand}")

    for cand in ctx.disc["candidates"]:
        v = cand["verdict"]
        check(v in vocab, f"D:{cand['id']} 裁决不在词汇表内：{v}")
        tid = cand["id"]
        in_active = tid in ctx.active_ids
        in_ext = tid in ctx.ext_ids
        layer = ctx.by_id.get(tid, {}).get("layer")
        if v == "add":
            check(in_active, f"D:{tid} 裁为新增，但 profile.active 里没有它")
            check(not in_ext, f"D:{tid} 裁为新增，却仍留在扩展层")
            check(cand.get("instances", 0) >= ctx.disc["threshold"],
                  f"D:{tid} 实例 {cand.get('instances', 0)} 不足门槛 {ctx.disc['threshold']}")
        elif v == "promote":
            check(in_active and layer == "domain", f"D:{tid} 裁为转正，但层不是 domain")
            check(not in_ext, f"D:{tid} 裁为转正，却仍在 extensions 里")
            check(cand.get("instances", 0) >= ctx.disc["threshold"], f"D:{tid} 转正实例不足")
        elif v == "hold":
            check(in_active and in_ext, f"D:{tid} 裁为暂缓，但已不在扩展层（等于已下判）")
            check(cand.get("instances", 0) < ctx.disc["threshold"], f"D:{tid} 实例已够，不该再 hold")
        elif v == "reject":
            check(not in_active, f"D:{tid} 裁为不设类型，但 profile.active 里仍启用")
        elif v == "route":
            tgt = cand.get("route_to", "")
            t, _, s = tgt.partition("/")
            check(t in ctx.active_ids, f"D:{tid} 的路由目标不存在：{tgt}")
            if s:
                subs = [x["id"] for x in ctx.by_id[t]["sub_types"]]
                check(s in subs, f"D:{tid} 的路由目标子类不存在：{tgt}")
        for other in cand.get("vs", []):
            check(other in ctx.active_ids, f"D:{tid} 的易混对象不是启用类型：{other}")

    # ---------------------------------------------------------------- C3 闭合
    sm = json.loads((PKG / "step2" / "section-map.json").read_text(encoding="utf-8"))["types"]
    for tid in ctx.active_ids:
        check(tid in sm, f"{tid} 在 step2/section-map.json 里没有落位表")
        t = ctx.by_id[tid]
        if tid in sm:
            declared = [f for s in sm[tid]["sections"] for f in s["fields"]]
            actual = [f["id"] for f in t["fields"]]
            check(sorted(declared) == sorted(actual), f"{tid} 的落位表与字段表不一致")
        check(any(f["id"] in GRAIN_IDS for f in t["fields"]), f"{tid} 没有粒度字段")

    # ---------------------------------------------------------------- C4 闭包
    uncovered = [k for k in ctx.risk_pairs if k not in ctx.declared]
    for k in uncovered:
        errors.append("判定闭包缺口：pairs.json 缺少 " + "／".join(sorted(k)))
    for p in ctx.pairs["pairs"]:
        for k in ("a", "b", "win"):
            check(p[k] in ctx.active_ids, f"pairs 里的 {k}={p[k]} 不是启用类型")
        check(p["win"] in (p["a"], p["b"]), f"pairs 里的胜出方必须是两端之一：{p['a']}／{p['b']}")
        check(len(p.get("why", "")) >= 15, f"pairs {p['a']}／{p['b']} 缺判据理由")
    keys = [frozenset((p["a"], p["b"])) for p in ctx.pairs["pairs"]]
    dup = [k for k in keys if keys.count(k) > 1]
    check(not dup, "pairs.json 有重复的对：" + "；".join("/".join(sorted(k)) for k in set(dup)))

    # 共享字段与时间字段必须覆盖实际存在的全部条目
    byid: dict = {}
    time_set = set()
    for t in ctx.active:
        for f in t["fields"]:
            byid.setdefault(f["id"], []).append(t["id"])
            if any(w in f["id"] for w in ("date", "year", "period", "time", "existence")):
                time_set.add((t["id"], f["id"]))
    shared = {s["id"] for s in ctx.pairs["shared_fields"]}
    for fid, types in byid.items():
        if len(types) > 1 and fid not in shared:
            errors.append(f"shared_fields 漏了跨类同名字段：{fid}（{len(types)} 个类型）")
    tmap = {(x["type"], x["field"]) for x in ctx.pairs["time_fields"]}
    for item in sorted(time_set - tmap):
        errors.append(f"time_fields 漏了时间字段：{item[0]}.{item[1]}")
    for item in sorted(tmap - time_set):
        errors.append(f"time_fields 多出并不存在的字段：{item[0]}.{item[1]}")

    # ---------------------------------------------------------------- 产物新鲜度
    out = PKG / "step4" / "build"
    summary_path = out / "40b-audit.json"
    if not summary_path.exists():
        errors.append("缺少 step4/build/40b-audit.json，先跑 python step4/boundary.py")
    else:
        summary = json.loads(summary_path.read_text(encoding="utf-8"))
        check(summary.get("fingerprint") == ctx.digest,
              "step4 产物与输入不一致（指纹不同），重跑 python step4/boundary.py")
        check(summary.get("risk_uncovered") == [],
              "产物里记录了未覆盖的对抗对，重跑生成器后看 40 号报告")
        check(summary.get("cases") == len(ctx.cases), "产物里的案例数与输入不一致")
        check(summary.get("types") == len(ctx.active_ids), "产物里的类型数与目录不一致")
    for name in ("40-boundary-audit.md", "41-pair-matrix.md", "42-discovery-report.md",
                 "43-hard-cases.md", "44-type-map-v2.md", "45-boundary-copy.md"):
        p = out / name
        check(p.exists() and p.stat().st_size > 1200, f"缺少或过短的产物：step4/build/{name}")

    # ---------------------------------------------------------------- 汇总
    if errors:
        print(f"边界校验失败 {len(errors)} 项：")
        for e in errors:
            print(f"  ✗ {e}")
        for w in warns:
            print(f"  ! {w}")
        return 1
    print("边界校验通过。")
    print(f"  类型 {len(ctx.active_ids)}｜声明对 {len(ctx.declared)}／{len(ctx.matrix)}"
          f"｜语料对抗对 {len(ctx.risk_pairs)}（闭包成立）"
          f"｜硬案例 {len(ctx.cases)}｜候选 {len(ctx.disc['candidates'])}")
    for w in warns:
        print(f"  ! {w}")
    return 0


def _chapter_lines(kind: str) -> list[str] | None:
    """chNN:Lx 引用任意章；ch01 仍走 Ctx 已加载的那份，避免重复读盘。"""
    m = re.fullmatch(r"ch(\d{2})", kind)
    if not m:
        return None
    p = PKG / "step3" / "source" / f"chapter-{m.group(1)}.md"
    return p.read_text(encoding="utf-8").splitlines() if p.exists() else None


def _line_of(loc: str, lines: list[str]) -> str | None:
    m = re.fullmatch(r"L(\d+)", loc)
    if not m or not (1 <= int(m.group(1)) <= len(lines)):
        return None
    return lines[int(m.group(1)) - 1]


def ref_ok(ctx: Ctx, ref: str) -> bool:
    kind, _, loc = ref.partition(":")
    if kind == "ch01":
        line = _line_of(loc, ctx.ch_lines)
        return bool(line and line.strip())
    lines = _chapter_lines(kind)
    if lines is not None:
        line = _line_of(loc, lines)
        return bool(line and line.strip())
    if kind == "cards":
        if any(c["file"] == loc for c in ctx.src["pnp_cards"]):
            return True
        p = PKG / loc
        return p.is_file() and p.suffix == ".md"
    return False


def quote_ok(ctx: Ctx, ref: str, quote: str) -> bool:
    kind, _, loc = ref.partition(":")
    line = _line_of(loc, ctx.ch_lines if kind == "ch01" else (_chapter_lines(kind) or []))
    if line is not None:
        return quote in line
    for c in ctx.src["pnp_cards"]:
        if c["file"] == loc:
            hay = " ".join(c["h2"] + c["h3"] + c["table_headers"])
            return quote in hay
    p = PKG / loc
    if p.is_file() and p.suffix == ".md":
        return quote in p.read_text(encoding="utf-8")
    return False


if __name__ == "__main__":
    sys.exit(main())
