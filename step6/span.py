#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把卡片里的证据标记解析回来源行。

证据标记的形态由第三步裁决（OCR 无页码）：
    §最早的工具 ¶2
    §最早的工具 ¶4–5
    §最早的工具 ¶4；图1.02 图注
    图1.02 图注

本模块只做定位：给定节名与段序，返回行号与原文。不判断内容、
不挑选引文，也不改写任何文字。引文的逐字性在同一模块里校验。

作为库使用：
    from span import Source
    src = Source(Path("step3/source/chapter-01.md"))
    src.resolve("§最早的工具 ¶2")     -> [Block(kind="para", line=38, text="...")]
    src.quote_of(block, value)        -> 与 value 重叠最高的整句（原文子串）
    src.has_verbatim(text)            -> 去空白后是否为原文子串
"""

from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass
from pathlib import Path

RE_HEAD = re.compile(r"^(#{1,6})\s+(.*)$")
RE_IMAGE = re.compile(r"^!\[\]\((images/[^)]+)\)$")
RE_FIG = re.compile(r"^图\s*(\d+\.\d+)\s*[：:]\s*(.+)$")
RE_RIGHTS = re.compile(r"^版权信息[：:]\s*(.+)$")
RE_BIB_START = re.compile(r"^[A-Z][A-Za-z.\-']+,\s")
RE_PARA = re.compile(r"^§\s*(.+?)\s*¶\s*(\d+)(?:\s*[–\-~]\s*(\d+))?$")
RE_CAPTION = re.compile(r"^图\s*(\d+\.\d+)\s*图注$")
SENT_END = "。！？"


def norm(s: str) -> str:
    """逐字比较的口径：去掉所有空白，其余不动。

    OCR 会在汉字之间插入空格（「这是一 个关键」），比对时忽略空白，
    但不做任何字符替换——错字仍算错。
    """
    return re.sub(r"\s+", "", s)


def key_of(title: str) -> str:
    """节名的归一化键：去空白、去前导的「·」与「§」。"""
    return norm(title).lstrip("·§# ")


@dataclass
class Block:
    kind: str          # para | caption
    line: int
    text: str
    section: str = ""
    index: int = 0     # 段序（caption 为 0）


class Source:
    def __init__(self, path: Path):
        self.path = Path(path)
        self.raw = self.path.read_text(encoding="utf-8")
        self.lines = self.raw.splitlines()
        self.sections: list[dict] = []          # {title, key, line, paras:[Block]}
        self.captions: dict[str, Block] = {}
        self._scan()

    # ---- 扫描 -----------------------------------------------------------
    def _scan(self) -> None:
        cur = {"title": "章首", "key": "章首", "line": 0, "paras": []}
        self.sections.append(cur)
        fig: dict | None = None
        for i, line in enumerate(self.lines, 1):
            t = line.strip()
            m = RE_HEAD.match(line)
            if m:
                if len(m.group(1)) == 2:
                    title = m.group(2).strip()
                    cur = {"title": title, "key": key_of(title), "line": i, "paras": []}
                    self.sections.append(cur)
                continue
            if not t or RE_IMAGE.match(t) or RE_RIGHTS.match(t):
                continue
            m = RE_FIG.match(t)
            if m:
                fig = {"no": m.group(1), "line": i, "text": t}
                cap = Block("caption", i, m.group(2).strip(), section=cur["key"])
                self.captions[m.group(1)] = cap
                continue
            if RE_BIB_START.match(t) or (
                    not re.search(r"[\u4e00-\u9fa5]", t) and re.search(r"(19|20)\d{2}", t)):
                continue
            b = Block("para", i, t, section=cur["key"], index=len(cur["paras"]) + 1)
            cur["paras"].append(b)

    # ---- 定位 -----------------------------------------------------------
    def resolve(self, spec: str) -> list[Block]:
        """解析一条证据标记，返回按出现顺序的块。解析不了就抛 ValueError。"""
        out: list[Block] = []
        for part in re.split(r"[；;、]", spec.strip()):
            part = part.strip()
            if not part:
                continue
            m = RE_CAPTION.match(part)
            if m:
                cap = self.captions.get(m.group(1))
                if cap is None:
                    raise ValueError(f"图注不存在：图{m.group(1)}")
                out.append(cap)
                continue
            m = RE_PARA.match(part)
            if m:
                sec_key = key_of(m.group(1))
                a = int(m.group(2))
                b = int(m.group(3) or a)
                sec = next((s for s in self.sections if s["key"] == sec_key), None)
                if sec is None:
                    raise ValueError(f"节不存在：{m.group(1)}")
                if b > len(sec["paras"]):
                    raise ValueError(f"§{sec['title']} 只有 {len(sec['paras'])} 段，标记写到 ¶{b}")
                out.extend(p for p in sec["paras"] if a <= p.index <= b)
                continue
            raise ValueError(f"无法解析的证据标记：{part}")
        if not out:
            raise ValueError(f"证据标记为空：{spec}")
        return out

    # ---- 引文 -----------------------------------------------------------
    def has_verbatim(self, text: str) -> bool:
        return bool(text) and norm(text) in norm(self.raw)

    def sentences(self, text: str) -> list[str]:
        """按句末标点切句，保留标点；不跨句拼合。"""
        out, buf = [], ""
        for ch in text:
            buf += ch
            if ch in SENT_END:
                out.append(buf.strip())
                buf = ""
        if buf.strip():
            out.append(buf.strip())
        return [s for s in out if s]

    def quote_of(self, blocks: list[Block], value: str) -> str:
        """挑一句原文：与字段值重叠最高者。

        这是机械选句，不是判读：选出的句子一定逐字来自原文，
        但它是否真的支持该字段，要由 `_review.yml` 的 stance 回答。
        """
        v = norm(value)
        best, best_score = "", -1.0
        for b in blocks:
            for s in self.sentences(b.text):
                if v and v in norm(s):
                    return s
                score = _dice(v, norm(s))
                if score > best_score:
                    best, best_score = s, score
        return best

    # ---- 指纹 -----------------------------------------------------------
    def fingerprint(self) -> str:
        return hashlib.sha256(self.raw.encode("utf-8")).hexdigest()


def _dice(a: str, b: str) -> float:
    if not a or not b:
        return 0.0
    if len(a) < 2 or len(b) < 2:
        return 1.0 if a == b else 0.0
    ga = {a[i:i + 2] for i in range(len(a) - 1)}
    gb = {b[i:i + 2] for i in range(len(b) - 1)}
    inter = len(ga & gb)
    return 2 * inter / (len(ga) + len(gb))
