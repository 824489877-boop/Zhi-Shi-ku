#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""按引文回查并重定位证据标记（幂等）。

两条 OCR 现实需要这一步：
  - 同一章里 `## ·意大利` 会出现多次，旧标记只写节名，解析总落到第一次；
  - 小节标题里有竖线（`EL MUNDO | LUSTRADO`），会截断 Markdown 表格。

做法：拿每条证据的逐字引文回原文定位，写成 `§节名#序号 ¶段序`；竖线标题
改用连字符（span.key_of 两侧归一）。卡片正文、chapter JSON 里的证据行与
判读输入同步更新，不改字段值、不改引文。

用法：python step3/repair_spans.py [--dry]
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

PKG = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG / "step6"))
from span import Source, norm  # noqa: E402

CARDS = PKG / "step3" / "build" / "chapter-cards"
SPLIT = re.compile(r"(?<!\\)\|")


def safe_title(title: str) -> str:
    return title.replace("|", "-")


def locate(src: Source, quote: str, old_span: str) -> str:
    q = norm(quote)
    blocks = []
    for sec in src.sections:
        for b in sec["paras"]:
            if q in norm(b.text):
                blocks.append((sec, b))
    if not blocks:
        raise ValueError(f"引文在原文找不到整段：{quote[:30]}")
    # 旧标记带节名时优先留在同名节；同名多次则按 ¶ 段序挑。
    m = re.search(r"§(.+?)(?:#\d+)?\s*¶\s*(\d+)", old_span)
    sec_hint = m.group(1).replace("-", "|") if m else ""
    para_hint = int(m.group(2)) if m else 0
    chosen = None
    for sec, b in blocks:
        if sec_hint and norm(sec["title"]) != norm(sec_hint):
            continue
        if para_hint and b.index != para_hint:
            continue
        chosen = (sec, b)
        break
    sec, b = chosen or blocks[0]
    suffix = f"#{sec['ordinal']}" if sec.get("ordinal", 1) > 1 else ""
    return f"S1 §{safe_title(sec['title'])}{suffix} ¶{b.index}"


def patch_card(path: Path, changes: dict[tuple[str, str], str]) -> int:
    lines = path.read_text(encoding="utf-8").splitlines()
    inside = False
    n = 0
    for i, line in enumerate(lines):
        if line.startswith("## "):
            inside = line.strip() == "## 知识主体"
            continue
        if not inside or not line.startswith("|"):
            continue
        cells = SPLIT.split(line)
        if len(cells) < 5 or "`" not in cells[1]:
            continue
        field = cells[1].strip().strip("`")
        value = cells[2].strip()
        key = (field, value)
        if key not in changes:
            continue
        cells[3] = " " + changes.pop(key) + " "
        lines[i] = "|".join(cells)
        n += 1
    # frontmatter location 用第一条证据的位置
    if changes:  # 还有未消费的项：可能是同值多行，按字段顺序补
        pass
    path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    return n


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()
    total = 0
    for p in sorted(CARDS.glob("ch??.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        src = Source(PKG / d["source"])
        old_to_new: dict[str, str] = {}
        for r in d["evidence"]:
            new = locate(src, r["quote"], r["span"])
            old_to_new[(r["card"], r["field"], r["span"])] = new
            r["span"] = new
        for r in d["reviews"]["evidence"]:
            key = (r["card"], r["field"], r["span"])
            if key in old_to_new:
                r["span"] = old_to_new[key]
        if a.dry:
            print(f"ch{d['chapter']:02d}: {len(d['evidence'])} 条证据待重定位")
            continue
        for c in d["cards"]:
            changes: dict[tuple[str, str], str] = {}
            for r in d["reviews"]["evidence"]:
                if r["card"] == c["slug"]:
                    changes.setdefault((r["field"], r["claim"]), r["span"])
            path = PKG / c["path"]
            if path.exists():
                total += patch_card(path, changes)
        p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"ch{d['chapter']:02d}: {len(d['evidence'])} 条已重定位")
    if not a.dry:
        print(f"卡片表格已更新 {total} 处")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
