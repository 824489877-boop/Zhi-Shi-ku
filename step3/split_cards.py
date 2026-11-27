#!/usr/bin/env python3
"""把模型返回的一大段文本拆成单卡文件，再调校验器。

用法：
    python split_cards.py received-A.md
    python split_cards.py received-A.md --no-validate

能识别的分隔：
- 每张卡前一行 `文件名：03-knowledge/units/works/xxx.md`（推荐，测试包已要求模型这样输出）
- 没有该行时，退回以 frontmatter 的 `---` 为界
出错时不会猜类型，只把文件名兜底成 `card-NN`，并在校验里暴露出来。
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PKG = ROOT.parent.parent
VALIDATOR = PKG / "step2" / "checks" / "validate_instance.py"
SLUG = re.compile(r"^[a-z0-9][a-z0-9-]*$")
RE_HINT = re.compile(r"^#*\s*(?:文件名|file|slug|路径)\s*[:：]\s*`?([A-Za-z0-9._/\-]+\.md)`?\s*$", re.I)
RE_FM_KEY = re.compile(r"^(title|type|name_en|sub_type)\s*:")
RE_FENCE = re.compile(r"^\s*```+[a-zA-Z]*\s*$", re.M)


def strip_fence(text: str) -> str:
    return RE_FENCE.sub("", text.replace("\r\n", "\n"))


def marks(lines: list[str]) -> list[tuple[int, str, str]]:
    """返回 (行号, 类型, 文件名)。类型只有 hint 与 fm 两种。"""
    out: list[tuple[int, str, str]] = []
    for i, line in enumerate(lines):
        m = RE_HINT.match(line.strip())
        if m:
            out.append((i, "hint", m.group(1)))
            continue
        if line.strip() == "---":
            nxt = next((l for l in lines[i + 1:i + 4] if l.strip()), "")
            if RE_FM_KEY.match(nxt):
                out.append((i, "fm", ""))
    return out


def split_cards(text: str) -> list[tuple[str, str]]:
    lines = strip_fence(text).split("\n")
    mk = marks(lines)
    if not mk:
        starts = [i for i, l in enumerate(lines) if re.match(r"^#\s+\S", l)]
        out = []
        for n, s in enumerate(starts):
            e = starts[n + 1] if n + 1 < len(starts) else len(lines)
            out.append((f"card-{n + 1:02d}", "\n".join(lines[s:e]).strip() + "\n"))
        return out

    idxs = [m[0] for m in mk] + [len(lines)]
    out = []
    count = 0
    for n, (i, kind, _hint) in enumerate(mk):
        if kind != "fm":
            continue
        count += 1
        prev = [m for m in mk[:n] if m[1] == "hint"]
        name = prev[-1][2] if prev and prev[-1][0] < i else ""
        end = min(x for x in idxs if x > i)
        body = "\n".join(lines[i:end]).strip()
        body = re.sub(r"\n-{3,}\s*$", "", body).strip()
        if body:
            out.append((name or f"card-{count:02d}", body + "\n"))
    return out


def name_of(hint: str, card: str, idx: int) -> str:
    if hint:
        stem = Path(hint).stem
        return stem if SLUG.match(stem) else f"card-{idx:02d}"
    m = re.search(r"^title:\s*(.+)$", card, re.M)
    if m:
        t = m.group(1).strip().strip('"').strip("'")
        if SLUG.match(t):
            return t
    m = re.search(r"^name_en:\s*(.+)$", card, re.M)
    if m:
        t = re.sub(r"[^a-z0-9]+", "-", m.group(1).strip().lower()).strip("-")
        if SLUG.match(t or ""):
            return t
    return f"card-{idx:02d}"


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    src = Path(sys.argv[1])
    if not src.exists():
        print(f"找不到 {src}")
        return 2
    cards = split_cards(src.read_text(encoding="utf-8"))
    if not cards:
        print("没切出卡片。确认每张卡以 frontmatter 的 `---` 开头。")
        return 1

    out = ROOT / "received" / src.stem
    out.mkdir(parents=True, exist_ok=True)
    used: set[str] = set()
    unnamed = 0
    for i, (hint, card) in enumerate(cards, 1):
        slug = name_of(hint, card, i)
        if slug.startswith("card-"):
            unnamed += 1
        while slug in used:
            slug = f"{slug}-{i}"
        used.add(slug)
        (out / f"{slug}.md").write_text(card, encoding="utf-8")
        print(f"  {slug}.md  ({len(card.splitlines())} 行)")

    print(f"\n拆出 {len(cards)} 张 → {out}")
    if unnamed:
        print(f"其中 {unnamed} 张没有「文件名：」行，用了兜底名，G11 会报，需手工改名。")
    if "--no-validate" in sys.argv:
        return 0
    print("\n=== 校验 ===")
    return subprocess.call([sys.executable, str(VALIDATOR), str(out)])


if __name__ == "__main__":
    sys.exit(main())
