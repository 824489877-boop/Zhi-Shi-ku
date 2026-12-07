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
# 书目节：正文不引用，但出版物卡片的证据（出版社、年份、题名原形）就在这里。
# 这几节原本 paras=0，把条目收成 bib 块不会改动任何已存在的 ¶ 编号。
BIB_SECTIONS = ("参考文献", "著作", "论文", "网络资料")
# 书目条目首行：姓（可带 ø/é 等变音与连字符）、逗号、空格。
# 不能复用 RE_BIB_START——「Stig-Sørensen,」的 ø 不在 [A-Za-z] 里，会被误并入上条。
RE_BIB_NEW = re.compile(r"^[A-Z][\w.\-']*,\s")
RE_PARA = re.compile(r"^§\s*(.+?)(?:#(\d+))?\s*¶\s*([\d\s,、–\-~]+)$")
RE_CAPTION = re.compile(r"^图\s*(\d+\.\d+)\s*图注$")
SENT_END = "。！？"


def norm(s: str) -> str:
    """逐字比较的口径：去掉所有空白，其余不动。

    OCR 会在汉字之间插入空格（「这是一 个关键」），比对时忽略空白，
    但不做任何字符替换——错字仍算错。
    """
    return re.sub(r"\s+", "", s)


def key_of(title: str) -> str:
    """节名的归一化键：去空白、去前导的「·」与「§」；竖线写成连字符。

    OCR 标题里出现过 `EL MUNDO | LUSTRADO`，竖线在 Markdown 表格里会截断单元格，
    所以证据标记写成 `§ELMUNDO-LUSTRADO`；两边用同一个键归一，不必在表里转义。
    """
    return norm(title).lstrip("·§# ").replace("|", "-")


@dataclass
class Block:
    kind: str          # para | caption
    line: int
    text: str
    section: str = ""
    index: int = 0     # 段序（caption 为 0）
    section_ordinal: int = 1  # 同名小节的 occurrence 序号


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
        cur = {"title": "章首", "key": "章首", "line": 0, "paras": [], "ordinal": 1,
               "bib": False, "pending": None}
        self.sections.append(cur)
        ordinals: dict[str, int] = {"章首": 1}
        fig: dict | None = None
        for i, line in enumerate(self.lines, 1):
            t = line.strip()
            m = RE_HEAD.match(line)
            if m:
                if len(m.group(1)) == 2:
                    title = m.group(2).strip()
                    key = key_of(title)
                    ordinals[key] = ordinals.get(key, 0) + 1
                    cur = {"title": title, "key": key, "line": i, "paras": [],
                           "ordinal": ordinals[key], "bib": key in BIB_SECTIONS,
                           "pending": None}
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
            if cur["bib"]:
                # 条目首行开新块，其余非空行并进上一条：OCR 会把长条目断成多行，
                # 如「Beale, …“Bevelled Rim Bowls」与「and Their Implications …」。
                # 拼接用空格，比对时的 norm() 去空白，逐字口径不受影响。
                if RE_BIB_NEW.match(t) or cur["pending"] is None:
                    blk = Block("bib", i, t, section=cur["key"],
                                index=len(cur["paras"]) + 1,
                                section_ordinal=cur["ordinal"])
                    cur["paras"].append(blk)
                    cur["pending"] = blk
                else:
                    cur["pending"].text = (cur["pending"].text + " " + t).strip()
                continue
            if RE_BIB_START.match(t) or (
                    not re.search(r"[\u4e00-\u9fa5]", t) and re.search(r"(19|20)\d{2}", t)):
                continue
            b = Block("para", i, t, section=cur["key"], index=len(cur["paras"]) + 1,
                      section_ordinal=cur["ordinal"])
            cur["paras"].append(b)

    # ---- 定位 -----------------------------------------------------------
    def resolve(self, spec: str) -> list[Block]:
        """解析一条证据标记，返回按出现顺序的块。解析不了就抛 ValueError。"""
        out: list[Block] = []
        # 分隔符只用分号。逗号留在 §节名 里是字（「SMALL PICA ROMAN, No.1」），
        # 只有 ¶ 之后的「2,4」才是多段列举；这样新章的字体 specimen 标题也能定位。
        last_sec: str | None = None
        for part in re.split(r"[；;]", spec.strip()):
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
            if not m and re.fullmatch(r"[\d\s,、–\-~]+", part):
                # 同节多段简写：§节 ¶2、4 → 第二段只写「4」，沿用上一节名。
                if last_sec is None:
                    raise ValueError(f"裸段号 {part} 前面没有节名")
                part = "§" + last_sec + " ¶" + part
                m = RE_PARA.match(part)
            if m:
                sec_key = key_of(m.group(1))
                ordinal = int(m.group(2)) if m.group(2) else 1
                last_sec = m.group(1).strip() + (f"#{ordinal}" if ordinal > 1 else "")
                matches = [s for s in self.sections if s["key"] == sec_key]
                sec = next((s for s in matches if s.get("ordinal", 1) == ordinal), None)
                if sec is None and ordinal == 1 and matches:
                    # 旧数据没有 # 序号：沿用首个同名节，行为不变。
                    sec = matches[0]
                if sec is None:
                    raise ValueError(f"节不存在：{m.group(1)}#{ordinal}")
                # ¶2–4 是区间；¶2、4 是两句并列，不能把中间的 ¶3 算进来。
                nums: list[int] = []
                for item in re.split(r"[,、]", m.group(3)):
                    item = item.strip()
                    if not item:
                        continue
                    rg = re.fullmatch(r"(\d+)\s*[–\-~]\s*(\d+)", item)
                    if rg:
                        a, b = int(rg.group(1)), int(rg.group(2))
                        nums.extend(range(a, b + 1))
                    elif item.isdigit():
                        nums.append(int(item))
                    else:
                        raise ValueError(f"无法解析的段序：{item}")
                for n in nums:
                    if n > len(sec["paras"]):
                        raise ValueError(f"§{sec['title']} 只有 {len(sec['paras'])} 段，标记写到 ¶{n}")
                out.extend(p for p in sec["paras"] if p.index in nums)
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

        两段式打分：先逐字整值命中；再按「值的连续 4 字片段」命中数排序。
        短值（「皇帝」「红绘法」）的 dice 会失真——它们在长句里占比极小，
        单靠 dice 会选到不相干的一句；片段命中能抓住「康斯坦丁大帝」「绘制红色图形」。
        """
        v = norm(value)
        frags = {v[i:i + 4] for i in range(max(0, len(v) - 3))} if len(v) >= 4 else {v}
        best, best_score = "", (-1.0, -1)
        for b in blocks:
            for s in self.sentences(b.text):
                ns = norm(s)
                if v and v in ns:
                    return s
                hit = sum(1 for f in frags if f in ns)
                score = (hit / len(frags) if frags else 0.0, _dice(v, ns))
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
