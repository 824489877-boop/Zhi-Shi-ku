#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""修掉同一章内撞 slug 的卡（幂等）。

早期建卡器用「章内已存在同 slug 就覆盖」的规则，导致两张同名卡的证据与
判读都挂到第一张，第二张报「字段不存在」。这里按卡片正文的陈述行数切分
证据/判读，给后一张加 `-2/-3` 后缀，卡文件同步改名。

用法：python step3/dedupe_slugs.py [--dry]
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

PKG = Path(__file__).resolve().parent.parent
CARDS = PKG / "step3" / "build" / "chapter-cards"
RE_ROW = re.compile(r"^\|\s*`([^`]+)`\s*\|")


def claim_count(path: Path) -> int:
    inside, n = False, 0
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            inside = line.strip() == "## 知识主体"
            continue
        if inside and RE_ROW.match(line):
            n += 1
    return n


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()
    used: set[str] = set()
    renamed = 0
    for p in sorted(CARDS.glob("ch??.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        mapping: list[tuple[str, str, int]] = []   # 原 slug → 新 slug, 行数
        for c in d["cards"]:
            old = c["slug"]
            new = old
            if old in used or new in used:
                k = 2
                while f"{old}-{k}" in used:
                    k += 1
                new = f"{old}-{k}"
            used.add(new)
            n = claim_count(PKG / c["path"])
            mapping.append((old, new, n))
            if new != old:
                renamed += 1
                if not a.dry:
                    src = PKG / c["path"]
                    dst = src.with_name(new + ".md")
                    if src.exists() and not dst.exists():
                        src.rename(dst)
                    c["path"] = dst.relative_to(PKG).as_posix()
                    c["ku_id"] = re.sub(r"[^/]+$", new, c["ku_id"])
                    c["slug"] = new
        if a.dry:
            continue
        # 证据、判读按每张卡的陈述行数顺序切片
        for key in ("evidence",):
            seq = d[key]
            out, pos = [], 0
            for old, new, n in mapping:
                chunk = seq[pos:pos + n]
                pos += n
                for row in chunk:
                    row["card"] = new
                out.extend(chunk)
            out.extend(seq[pos:])
            d[key] = out
        for key in ("evidence", "claims"):
            seq = d["reviews"][key]
            out, pos = [], 0
            for old, new, n in mapping:
                chunk = seq[pos:pos + n]
                pos += n
                for row in chunk:
                    row["card"] = new
                out.extend(chunk)
            out.extend(seq[pos:])
            d["reviews"][key] = out
        p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"改名 {renamed} 张卡")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
