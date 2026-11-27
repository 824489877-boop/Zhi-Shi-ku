#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""登记一致性门禁：卡片文件 ↔ 证据登记表 ↔ 章节表，三处必须对得上（零依赖）

这一条是补出来的，起因是一次实测：把卡写进 `step3/build/units/`，四个生成器
照样全绿、图照样出，只是静默少一张——因为 `step6/inputs/evidence.json` 的
`cards` 才是「这库里有哪些卡」的唯一清单，目录里有什么不算。

**不报错的漏，比报错的错危险**：报错会逼你去看，漏掉的卡一直看起来不存在。
所以两个方向都要查：

  R1  目录里有 md，登记表里没有 → 这张卡不存在于任何产物，且无人知道
  R2  登记表里有，磁盘上没有 → index.py 读文件时崩，报的是 TypeError 不是「缺文件」
  R3  ku_id / path / slug 三者同指一张卡
  R4  slug 唯一（同一张卡登记两次会重复计入所有计数）
  R5  doc_id 必须在 runtime/inputs/structure.json 的 domain.chapters 里
  R6  登记的 type 必须与卡片 frontmatter 的 type 一致（复制改卡最常忘改这里）

用法：
  python step6/checks/validate_registry.py
  python step6/checks/validate_registry.py --quiet

退出码：0 通过（可能有提示）｜1 有错误
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

PKG = Path(__file__).resolve().parents[2]

REG = PKG / "step6" / "inputs" / "evidence.json"
STRUCT = PKG / "runtime" / "inputs" / "structure.json"
CARD_DIRS = [PKG / "step3" / "build" / "units", PKG / "step3" / "build" / "samples"]


def frontmatter(text: str) -> dict:
    """只取 frontmatter 的顶层标量。够用就行，不做 YAML。"""
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end < 0:
        return {}
    fm = {}
    for line in text[3:end].splitlines():
        if not line or line[0] in " \t-" or ":" not in line:
            continue
        k, v = line.split(":", 1)
        fm[k.strip()] = v.strip().strip('"').strip("'")
    return fm


def main() -> int:
    ap = argparse.ArgumentParser(description="登记一致性门禁")
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args()

    errs: list[tuple[str, str]] = []
    notes: list[tuple[str, str]] = []

    def err(code: str, msg: str) -> None:
        errs.append((code, msg))

    def note(code: str, msg: str) -> None:
        notes.append((code, msg))

    reg = json.loads(REG.read_text(encoding="utf-8"))
    entries = reg.get("cards") or []

    # ---- 磁盘上的卡
    on_disk: dict[str, Path] = {}
    for d in CARD_DIRS:
        if not d.exists():
            continue
        for p in sorted(d.rglob("*.md")):
            on_disk.setdefault(p.stem, p)
            if p.stem != p.name[:-3]:
                continue

    # ---- R1 目录里有、登记表里没有
    registered = {e.get("slug") for e in entries}
    for slug in sorted(set(on_disk) - registered):
        try:
            rel = on_disk[slug].relative_to(PKG)
        except ValueError:
            rel = on_disk[slug]
        err("R1", f"卡片未登记，不进索引也不进图：{rel}")
        err("R1", f"  → 补进 {REG.relative_to(PKG)} 的 cards，或用 python new_card.py --register 登记")

    # ---- R2 登记表里有、磁盘上没有
    for e in entries:
        slug = e.get("slug") or "?"
        p = PKG / (e.get("path") or "")
        if not (e.get("path") and p.exists()):
            err("R2", f"登记项指向不存在的文件：{slug} → {e.get('path')}")

    # ---- R3 三者同指一张卡
    for e in entries:
        slug, path, ku = e.get("slug") or "", e.get("path") or "", e.get("ku_id") or ""
        if path and path.endswith(".md") and Path(path).stem != slug:
            err("R3", f"{slug}：path 的文件名是 {Path(path).stem}，与 slug 不一致")
        if ku and "/" in ku and ku.rsplit("/", 1)[1] != slug:
            err("R3", f"{slug}：ku_id 末段是 {ku.rsplit('/', 1)[1]}，与 slug 不一致")
        if ku and path:
            # 只比末段：ku_id 是「逻辑路径」（units/terms/x），path 是「落盘路径」。
            # 两步建的三张样张走 step3/build/samples/，与 units/ 不同目录但同一张卡，
            # 比目录会误报，比文件名才抓得住「复制改卡忘改 slug」。
            if Path(path).stem != ku.rsplit("/", 1)[-1]:
                err("R3", f"{slug}：ku_id（{ku}）末段与 path（{path}）的文件名不同指")

    # ---- R4 slug 唯一
    seen: dict[str, int] = {}
    for e in entries:
        s = e.get("slug") or "?"
        seen[s] = seen.get(s, 0) + 1
    for s, n in sorted(seen.items()):
        if n > 1:
            err("R4", f"slug 重复 {n} 次：{s}（所有计数会重复累加）")

    # ---- R5 doc_id 必须在章节表里
    st = json.loads(STRUCT.read_text(encoding="utf-8"))
    declared = {c["id"] for c in (st.get("domain") or {}).get("chapters") or []}
    if not declared:
        err("R5", "structure.json 的 domain.chapters 为空：章节统计无处可依")
    bad_doc = sorted({e.get("doc_id") or "(空)" for e in entries} - declared)
    for doc_id in bad_doc:
        n = sum(1 for e in entries if (e.get("doc_id") or "(空)") == doc_id)
        err("R5", f"doc_id 未在 domain.chapters 里登记：{doc_id}（{n} 张卡）")

    # ---- R6 登记的 type 与卡片一致
    for e in entries:
        slug = e.get("slug") or "?"
        p = PKG / (e.get("path") or "")
        if not p.exists():
            continue
        fm = frontmatter(p.read_text(encoding="utf-8"))
        if not fm:
            err("R6", f"{slug}：卡片没有 frontmatter")
            continue
        # 只查 type：登记表本就不含 sub_type，索引的 sub_type 直接读卡内 frontmatter，
        # 两处存两份反而会分叉。
        if str(fm.get("type") or "") != str(e.get("type") or ""):
            err("R6", f"{slug}：登记的 type={e.get('type')!r}，卡里写的是 {fm.get('type')!r}")
        if fm.get("title") and e.get("title") and fm["title"] != e["title"]:
            note("R6", f"{slug}：登记的 title 与卡里不一致（不影响产物，但搜索显示会不同）")

    # ---- 报
    if not a.quiet:
        for code, msg in errs:
            print(f"[{code}] {msg}")
        for code, msg in notes:
            print(f"[{code}] 提示：{msg}")
    n_card = len(set(on_disk))
    if errs:
        print(f"\n登记一致性：{len(errs)} 个错误（磁盘 {n_card} 张卡／登记 {len(entries)} 条）。")
        return 1
    print(f"登记一致性通过：磁盘 {n_card} 张卡，登记 {len(entries)} 条，章节 {len(declared)} 个。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
