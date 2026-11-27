#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
My-Agent KDS · 第二步抽取器（零依赖，Python 3.9+）

只做一件事：把参考材料里「一张知识元卡到底长什么样」拆成结构化数据。
不生成知识内容，不改动任何源文件。

输入：step2/source-manifest.json 列出的源文件
输出：step2/extracted/sources.json

用法：
  python extract_sources.py
  python extract_sources.py --check     只比对指纹，不写盘
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MANIFEST = ROOT / "source-manifest.json"
OUT = ROOT / "extracted" / "sources.json"


# ---------------------------------------------------------------- 基础工具

def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_lines(path: Path) -> list[str]:
    return path.read_text(encoding="utf-8", errors="replace").splitlines()


def level_of(line: str) -> int:
    m = re.match(r"^(#{1,6})\s", line)
    return len(m.group(1)) if m else 0


_FENCE_CACHE: dict[int, list[bool]] = {}


def fence_mask(ls: list[str]) -> list[bool]:
    """标记每一行是否处于代码围栏内（含围栏行本身）。代码块里的 # 不是标题。"""
    key = id(ls)
    if key in _FENCE_CACHE and _FENCE_CACHE[key][0] is ls:
        return _FENCE_CACHE[key][1]
    mask, inside = [], False
    for line in ls:
        if line.strip().startswith("```"):
            mask.append(True)
            inside = not inside
            continue
        mask.append(inside)
    _FENCE_CACHE[key] = (ls, mask)  # type: ignore[assignment]
    return mask


def find_heading(ls: list[str], pattern: str, level: int | None = None, start: int = 0) -> int:
    rx = re.compile(pattern)
    mask = fence_mask(ls)
    for i in range(start, len(ls)):
        if mask[i]:
            continue
        lv = level_of(ls[i])
        if lv and (level is None or lv == level) and rx.search(ls[i]):
            return i
    return -1


def block_end(ls: list[str], i: int, lv: int) -> int:
    mask = fence_mask(ls)
    for j in range(i + 1, len(ls)):
        if mask[j]:
            continue
        if 0 < level_of(ls[j]) <= lv:
            return j
    return len(ls)


def table_rows(ls: list[str], i0: int, i1: int) -> list[dict]:
    """抽出区间内的表格行；跳过表头分隔行。返回 line（1-based）+ cells。"""
    rows: list[dict] = []
    for i in range(max(i0, 0), min(i1, len(ls))):
        s = ls[i].strip()
        if not s.startswith("|"):
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if cells and all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
            continue
        if not any(cells):
            continue
        rows.append({"line": i + 1, "cells": cells})
    return rows


def dedupe(seq: list[str]) -> list[str]:
    seen, out = set(), []
    for x in seq:
        x = x.strip()
        if x and x not in seen:
            seen.add(x)
            out.append(x)
    return out


def split_items(text: str) -> list[str]:
    parts = re.split(r"[；;]", text)
    return [p.strip(" 。.") for p in parts if p.strip(" 。.")]


# ---------------------------------------------------------------- 各源解析

def parse_info_ku(path: Path) -> dict:
    ls = read_lines(path)
    out: dict = {"path": str(path), "line_count": len(ls)}

    # §1 示范统计
    i = find_heading(ls, r"^## 1\.", 2)
    stats = []
    for r in table_rows(ls, i, block_end(ls, i, 2)):
        c = r["cells"]
        m = re.match(r".*?`([a-z_]+)`", c[0]) if c else None
        if m and len(c) >= 5 and c[2].isdigit():
            stats.append({"type": m.group(1), "zh": re.sub(r"\s*`.*", "", c[0]),
                          "dedup_fields": int(c[2]), "own_fields": int(c[3]),
                          "lines": int(c[4]), "line": r["line"]})
    out["sample_stats"] = stats

    # §3 正文组织
    i = find_heading(ls, r"^## 3\.", 2)
    parts = []
    for r in table_rows(ls, i, block_end(ls, i, 2)):
        c = r["cells"]
        if len(c) >= 3 and c[0] not in ("部分",):
            parts.append({"part": c[0], "content": c[1], "antipattern": c[2], "line": r["line"]})
    out["body_parts"] = parts

    # §4 公共字段字典
    for key, pat in (("common_required", r"^### 4\.1"),
                     ("common_conditional", r"^### 4\.2"),
                     ("common_legacy", r"^### 4\.3")):
        i = find_heading(ls, pat, 3)
        if i < 0:
            continue
        fields = []
        for r in table_rows(ls, i, block_end(ls, i, 3)):
            c = r["cells"]
            m = re.match(r"^`([a-z_0-9]+)`$", c[0]) if c else None
            if m and len(c) >= 2:
                fields.append({"key": m.group(1), "desc": c[1], "line": r["line"]})
        out[key] = fields

    # §6 八类核心内容字段
    types: dict = {}
    i = find_heading(ls, r"^## 6\.", 2)
    end = block_end(ls, i, 2) if i >= 0 else len(ls)
    for j in range(i, end):
        m = re.match(r"^### 6\.\d+\s+(.+?)（([a-z_]+)）", ls[j])
        if not m:
            continue
        tid = m.group(2)
        fields = []
        for r in table_rows(ls, j, block_end(ls, j, 3)):
            c = r["cells"]
            km = re.match(r"^`([a-z_0-9]+)`$", c[0]) if c else None
            if km and len(c) >= 2:
                fields.append({"key": km.group(1), "desc": c[1], "line": r["line"]})
        types[tid] = {"zh": m.group(1), "heading_line": j + 1, "fields": fields,
                      "supplements": {}}

    # 6.x 末尾的“补充条件字段”段落（纯文本，记录以便核对）
    for j in range(i, end):
        m = re.match(r"^补充条件字段[:：]\s*(.+)$", ls[j].strip())
        if m:
            # 归属到最近的上一个 ### 6.N 标题
            for k in range(j, i, -1):
                mm = re.match(r"^### 6\.\d+\s+.*?（([a-z_]+)）", ls[k])
                if mm and mm.group(1) in types:
                    types[mm.group(1)]["supplements"]["note"] = m.group(1)
                    types[mm.group(1)]["supplements"]["line"] = j + 1
                    break
    out["type_fields"] = types
    return out


def parse_pnp_type_volume(path: Path) -> dict:
    ls = read_lines(path)
    m = re.match(r"^(\d+)-(.+?)-([a-z_]+)\.md$", path.name)
    out: dict = {
        "path": str(path), "line_count": len(ls),
        "volume_no": m.group(1) if m else "", "zh": m.group(2) if m else path.stem,
        "type": m.group(3) if m else "",
    }
    title = next((l for l in ls if l.startswith("# ")), "")
    out["title"] = title.lstrip("# ").strip()

    # 目录与边界
    i = find_heading(ls, r"^## 对象边界与目录", 2)
    if i >= 0:
        meta = {}
        for r in table_rows(ls, i, block_end(ls, i, 2)):
            c = r["cells"]
            if len(c) >= 2 and c[0] != "项目":
                meta[c[0]] = c[1]
        out["registry"] = meta.get("登记数", "")
        out["catalog_dir"] = meta.get("固定目录", "").strip("`")
        out["object_boundary"] = meta.get("对象边界", "")

    # 写作字段分组（可能有多张表：主类型 + 子类）
    i = find_heading(ls, r"^## 写作字段", 2)
    groups: list[dict] = []
    context = ""
    if i >= 0:
        end = block_end(ls, i, 2)
        for j in range(i + 1, end):
            lv = level_of(ls[j])
            if lv == 3:
                context = ls[j].lstrip("# ").strip()
            s = ls[j].strip()
            if not s.startswith("|"):
                continue
            c = [x.strip() for x in s.strip("|").split("|")]
            if len(c) < 2 or c[0] in ("分组",) or all(re.fullmatch(r":?-{2,}:?", x) for x in c if x):
                continue
            groups.append({"group": c[0], "items": split_items(c[1]),
                           "context": context, "line": j + 1})
        for g in groups:
            g["scope"] = "sub_type" if g["context"] else "main"
    out["write_groups"] = groups

    # 边界说明
    i = find_heading(ls, r"^## 边界说明", 2)
    if i >= 0:
        end = block_end(ls, i, 2)
        text = " ".join(l.strip() for l in ls[i + 1:end] if l.strip() and not l.strip() == "---")
        out["boundary_note"] = text.strip()

    # 示例卡切片
    examples = []
    for j, line in enumerate(ls):
        em = re.match(r"^### 示例(\d+)：(.+)$", line.strip())
        if not em:
            continue
        end = block_end(ls, j, 3)
        h2 = [l.lstrip("# ").strip() for l in ls[j:end] if level_of(l) == 2]
        h3 = [l.lstrip("# ").strip() for l in ls[j:end] if level_of(l) == 3]
        heads = [l.strip() for l in ls[j:end] if l.strip().startswith("|") and "---" not in l][:1]
        examples.append({"index": int(em.group(1)), "title": em.group(2),
                         "line": j + 1, "h2": dedupe(h2), "h3": dedupe(h3),
                         "table_header": heads[0] if heads else ""})
    out["examples"] = examples
    return out


def parse_pnp_common(path: Path) -> dict:
    ls = read_lines(path)
    out: dict = {"path": str(path), "line_count": len(ls)}

    def grab_table(pat: str, lv: int = 3) -> list[dict]:
        i = find_heading(ls, pat, lv)
        if i < 0:
            return []
        return [{"cells": r["cells"], "line": r["line"]}
                for r in table_rows(ls, i, block_end(ls, i, lv))]

    out["metadata_min"] = [
        {"field": r["cells"][0].strip("`"), "form": r["cells"][1], "rule": r["cells"][2],
         "line": r["line"]}
        for r in grab_table(r"^### 2\.1") if len(r["cells"]) >= 3 and r["cells"][0] != "字段路径"
    ]
    out["metadata_conditional"] = [
        {"field": r["cells"][0].strip("`"), "use": r["cells"][1], "boundary": r["cells"][2],
         "line": r["line"]}
        for r in grab_table(r"^### 2\.2") if len(r["cells"]) >= 3 and r["cells"][0] != "字段"
    ]
    out["repeat_groups"] = [
        {"group": r["cells"][0], "elements": split_items(r["cells"][1]), "line": r["line"]}
        for r in grab_table(r"^### 3\.1") if len(r["cells"]) >= 2 and r["cells"][0] != "条目组"
    ]
    out["relation_columns"] = [
        {"field": r["cells"][0].strip("`"), "meaning": r["cells"][1], "line": r["line"]}
        for r in grab_table(r"^### 4\.2") if len(r["cells"]) >= 2 and r["cells"][0] != "字段"
    ]

    # 正文骨架代码块
    i = find_heading(ls, r"^## 3\. 正文共用骨架", 2)
    skeleton, in_fence = [], False
    if i >= 0:
        for j in range(i, block_end(ls, i, 2)):
            s = ls[j].strip()
            if s.startswith("```"):
                in_fence = not in_fence
                continue
            if in_fence and (s.startswith("##") or s.startswith("###") or s.startswith("|")):
                skeleton.append({"line": j + 1, "text": s})
    out["body_skeleton"] = skeleton
    return out


def parse_relation_yml(path: Path) -> dict:
    ls = read_lines(path)
    out = {"path": str(path), "controlled": [], "legacy": [], "inverse": {}}
    mode = ""
    for line in ls:
        s = line.rstrip()
        if s.startswith("types:"):
            mode = "types"; continue
        if s.startswith("legacy_generic_types:"):
            mode = "legacy"; continue
        if s.startswith("inverse:"):
            mode = "inverse"; continue
        m = re.match(r"^\s+-\s+([a-z_]+)$", s)
        if m and mode in ("types", "legacy"):
            out["controlled" if mode == "types" else "legacy"].append(m.group(1))
            continue
        m = re.match(r"^\s{2}([a-z_]+):\s*([a-z_]+)$", s)
        if m and mode == "inverse":
            out["inverse"][m.group(1)] = m.group(2)
    return out


def parse_relation_md(path: Path) -> dict:
    ls = read_lines(path)
    out = {"path": str(path), "relation_source": [], "review_status": [], "min_required": []}
    i = find_heading(ls, r"^## 二、字段", 2)
    j = find_heading(ls, r"^## 三、来源与审查状态", 2)
    k = find_heading(ls, r"^## 四、弱关联", 2)
    if i >= 0 and j > i:
        out["min_required"] = [l.strip("- ").strip() for l in ls[i:j]
                               if l.strip().startswith("- ")]
    if j >= 0 and k > j:
        mode = ""
        for line in ls[j:k]:
            if "`relation_source`" in line:
                mode = "rs"; continue
            if "`review_status`" in line:
                mode = "rv"; continue
            t = line.strip().lstrip("- ")
            vals = re.findall(r"`([a-z_]+)`", t.split("：")[0].split(":")[0])
            desc = t.split("：", 1)[1] if "：" in t else ""
            for v in vals:
                if mode == "rs":
                    out["relation_source"].append({"value": v, "desc": desc})
                elif mode == "rv":
                    out["review_status"].append({"value": v, "desc": desc})
    return out


def parse_body_template(path: Path) -> dict:
    ls = read_lines(path)
    out = {"path": str(path), "universal": [], "type_keys": {}, "errors": []}
    i = find_heading(ls, r"^## 一、通用结构", 2)
    if i >= 0:
        for line in ls[i:block_end(ls, i, 2)]:
            m = re.match(r"^\d+\.\s+`(.+?)`", line.strip())
            if m:
                out["universal"].append(m.group(1))
    i = find_heading(ls, r"^## 三、类型专有内容提示", 2)
    if i >= 0:
        end = block_end(ls, i, 2)
        cur = ""
        in_fence = False
        for j in range(i, end):
            s = ls[j].strip()
            if s.startswith("```"):
                in_fence = not in_fence
                continue
            m = re.match(r"^### ([a-z_]+)$", s)
            if m and not in_fence:
                cur = m.group(1)
                out["type_keys"][cur] = []
                continue
            m = re.match(r"^-\s+\*\*([a-z_0-9]+)\*\*:", s)
            if m and cur and in_fence:
                out["type_keys"][cur].append(m.group(1))
    i = find_heading(ls, r"^## 四、易错清单", 2)
    if i >= 0:
        out["errors"] = [l.strip("0123456789. ") for l in ls[i:block_end(ls, i, 2)]
                         if re.match(r"^\d+\.", l.strip())]
    return out


def parse_card(path: Path) -> dict:
    ls = read_lines(path)
    fm_keys, rel_keys, rel_types = [], [], []
    if ls and ls[0].strip() == "---":
        end = next((i for i in range(1, min(len(ls), 400)) if ls[i].strip() == "---"), -1)
        in_rel = False
        for i in range(1, end if end > 0 else 0):
            raw = ls[i]
            m = re.match(r"^([a-z_]+):", raw)
            if m:
                fm_keys.append(m.group(1))
                in_rel = m.group(1) == "relations"
            elif in_rel:
                rm = re.match(r"^-\s+relation_type:\s*([a-z_]+)", raw.strip())
                if rm:
                    rel_types.append(rm.group(1))
                km = re.match(r"^  ([a-z_]+):\s*\S", raw)
                if km:
                    rel_keys.append(km.group(1))
    h2, h3, headers, rows = [], [], [], 0
    in_table = False
    for line in ls:
        lv = level_of(line)
        if lv == 2:
            h2.append(line.lstrip("# ").strip())
            in_table = False
        elif lv == 3:
            h3.append(line.lstrip("# ").strip())
            in_table = False
        elif line.strip().startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if cells and all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
                continue
            if not in_table:
                headers.append("|".join(cells))
                in_table = True
            else:
                rows += 1
        else:
            if line.strip():
                in_table = False
    return {"path": str(path), "file": path.name, "type": _type_from_card(ls),
            "fm_keys": dedupe(fm_keys), "relation_types": dedupe(rel_types),
            "relation_keys": dedupe(rel_keys), "h2": dedupe(h2), "h3": dedupe(h3),
            "table_headers": sorted(set(headers)), "table_rows": rows}


def _type_from_card(ls: list[str]) -> str:
    for line in ls[:40]:
        m = re.match(r"^type:\s*([a-z_]+)", line.strip())
        if m:
            return m.group(1)
    return ""


def parse_info_example(path: Path) -> dict:
    ls = read_lines(path)
    h2 = [l.lstrip("# ").strip() for l in ls if level_of(l) == 2]
    keys, in_core = [], False
    for line in ls:
        s = line.strip()
        if level_of(line) == 2:
            in_core = s.startswith("## 核心内容")
            continue
        if in_core:
            m = re.match(r"^-\s+\*\*([a-z_0-9]+)\*\*[:：]?$", s)
            if m:
                keys.append(m.group(1))
    return {"path": str(path), "file": path.name, "h2": dedupe(h2), "core_keys": dedupe(keys),
            "type": path.name.split("--")[0].rsplit("-", 0)[0]}


def parse_governance(path: Path) -> dict:
    ls = read_lines(path)
    out = {"path": str(path), "envelope_keys": [], "claim_scope": [],
           "evidence_status": [], "verification_level": ""}
    i = find_heading(ls, r"^## 当前 Evidence Envelope", 2)
    if i >= 0:
        in_fence = False
        for line in ls[i:block_end(ls, i, 2)]:
            s = line.strip()
            if s.startswith("```"):
                in_fence = not in_fence
                continue
            m = re.match(r"^([a-z_]+):", s)
            if m and in_fence:
                out["envelope_keys"].append(m.group(1))
    for line in ls:
        s = line.strip()
        if s.startswith("claim_scope:"):
            out["claim_scope"] = [x.strip() for x in s.split(":", 1)[1].split("|") if x.strip()]
        m = re.search(r"`evidence_status` 使用\s*(.+)", s)
        if m:
            out["evidence_status"] = [x.strip() for x in re.split(r"[/\s]+", m.group(1)) if re.match(r"^[a-z_]+$", x)]
        if s.startswith("`verification_level`"):
            out["verification_level"] = s
    return out


def parse_manual(path: Path) -> dict:
    ls = read_lines(path)
    out = {"path": str(path), "evidence_columns": [], "claim_scope": [], "independence": [],
           "evidence_rules": []}
    i = find_heading(ls, r"^### 6\.1", 3)
    if i >= 0:
        for line in ls[i:block_end(ls, i, 3)]:
            s = line.strip().strip("|").strip()
            if s.startswith("evidence_id |"):
                out["evidence_columns"] = [x.strip() for x in s.split("|")]
        out["evidence_rules"] = [
            {"field": r["cells"][0].strip("`"), "rule": r["cells"][1], "line": r["line"]}
            for r in table_rows(ls, i, block_end(ls, i, 3))
            if len(r["cells"]) >= 2 and r["cells"][0] != "字段"
        ]
    i = find_heading(ls, r"^### 6\.2", 3)
    if i >= 0:
        out["claim_scope"] = [
            {"value": r["cells"][0].strip("`"), "desc": r["cells"][1], "line": r["line"]}
            for r in table_rows(ls, i, block_end(ls, i, 3))
            if len(r["cells"]) >= 2 and r["cells"][0] != "级别"
        ]
    i = find_heading(ls, r"^### 6\.3", 3)
    if i >= 0:
        out["independence"] = [
            {"value": r["cells"][0].strip("`"), "members": r["cells"][1], "line": r["line"]}
            for r in table_rows(ls, i, block_end(ls, i, 3))
            if len(r["cells"]) >= 2 and r["cells"][0] != "分组"
        ]
    return out


def parse_taxonomy(path: Path) -> dict:
    ls = read_lines(path)
    out = {"path": str(path), "naming_rules": [], "forbidden": [], "year_rules": []}
    i = find_heading(ls, r"^### 各类型命名规则", 3)
    if i >= 0:
        in_fence, cur = False, None
        for line in ls[i:block_end(ls, i, 3)]:
            s = line.strip()
            if s.startswith("```"):
                in_fence = not in_fence
                continue
            if not in_fence:
                continue
            m = re.match(r"^#\s*([a-z_]+)(?: / [a-z_]+)?（(.+?)）[：:]\s*(.*)$", s)
            if m:
                cur = {"type": m.group(1), "zh": m.group(2), "rule": m.group(3),
                       "pattern": "", "examples": [], "notes": []}
                out["naming_rules"].append(cur)
                continue
            if cur is None:
                continue
            if s.startswith("例："):
                cur["examples"] = [x.strip() for x in s[2:].split("、") if x.strip()]
            elif s.startswith("规则：") or s.startswith("与"):
                cur["notes"].append(s)
            elif s.endswith(".md") and not cur["pattern"]:
                cur["pattern"] = s
    i = find_heading(ls, r"^### 命名禁忌", 3)
    if i >= 0:
        cur = None
        for line in ls[i:block_end(ls, i, 3)]:
            s = line.strip()
            m = re.match(r"^(\d+)\.\s*(禁止.+)$", s)
            if m:
                cur = {"no": int(m.group(1)), "rule": m.group(2), "examples": []}
                out["forbidden"].append(cur)
            elif cur is not None and s and not s.startswith("```"):
                if s.startswith("❌") or s.startswith("✅"):
                    cur["examples"].append(s)
    i = find_heading(ls, r"^### 年份后缀规则", 3)
    if i >= 0:
        out["year_rules"] = [l.strip() for l in ls[i:block_end(ls, i, 3)]
                             if l.strip() and not l.strip().startswith("```")]
    return out


# ---------------------------------------------------------------- 汇总

def build(manifest: dict) -> dict:
    inputs = manifest["inputs"]
    ledger, missing = {}, []

    def p(key: str) -> Path:
        path = Path(inputs[key]["path"])
        if not path.exists():
            missing.append({"key": key, "path": str(path)})
        return path

    sources: dict = {}
    sources["info_ku"] = parse_info_ku(p("info_ku"))
    sources["pnp_common"] = parse_pnp_common(p("pnp_common"))
    sources["body_template"] = parse_body_template(p("body_template"))
    sources["relation_yml"] = parse_relation_yml(p("relation_types_yml"))
    sources["relation_md"] = parse_relation_md(p("relation_types"))
    sources["taxonomy"] = parse_taxonomy(p("taxonomy"))
    sources["governance"] = parse_governance(p("claim_evidence"))
    sources["manual"] = parse_manual(p("manual"))

    volumes = []
    for f in sorted(p("pnp_types_dir").glob("0[1-9]-*.md")):
        volumes.append(parse_pnp_type_volume(f))
    sources["pnp_volumes"] = volumes

    cards = [parse_card(f) for f in sorted(p("pnp_cards_dir").glob("*.md"))]
    sources["pnp_cards"] = cards

    examples = [parse_info_example(f) for f in sorted(p("info_examples_dir").glob("*.md"))]
    sources["info_examples"] = examples

    for key, item in inputs.items():
        path = Path(item["path"])
        if path.is_file():
            ledger[key] = {"path": str(path), "sha256": sha256(path),
                           "bytes": path.stat().st_size,
                           "lines": len(read_lines(path))}
        elif path.is_dir():
            files = sorted(path.glob("*.md"))
            ledger[key] = {"path": str(path), "files": len(files),
                           "sha256": hashlib.sha256(
                               "".join(sha256(f) for f in files).encode()).hexdigest(),
                           "lines": sum(len(read_lines(f)) for f in files)}
        else:
            ledger[key] = {"path": str(path), "missing": True}

    fingerprint = hashlib.sha256(
        json.dumps({k: v.get("sha256", "") for k, v in ledger.items()},
                   sort_keys=True).encode()).hexdigest()

    return {
        "schema": "my-agent-kds/extracted-sources/1.0",
        "generated": date.today().isoformat(),
        "fingerprint": fingerprint,
        "ledger": ledger,
        "missing": missing,
        "sources": sources,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    if not MANIFEST.exists():
        raise SystemExit(f"缺少清单：{MANIFEST}")
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))

    # 源材料不在本机时（换机器、只带走生成物），不假装抽取成功，也不改动已有产物。
    absent = [k for k, v in manifest["inputs"].items() if not Path(v["path"]).exists()]
    if absent:
        print(f"源文件缺失 {len(absent)} 项，无法抽取或校验：")
        for k in absent:
            print(f"  - {k}: {manifest['inputs'][k]['path']}")
        print("sources.json 保持原样。把源材料放回上述路径后重跑本条命令即可。")
        return 2

    data = build(manifest)
    payload = json.dumps(data, ensure_ascii=False, indent=2) + "\n"

    if args.check:
        if not OUT.exists():
            print("尚未生成 sources.json")
            return 1
        old = json.loads(OUT.read_text(encoding="utf-8"))
        if old.get("fingerprint") != data["fingerprint"]:
            print("源文件已变更，需重新抽取。")
            return 1
        print("源文件指纹一致，无需重新抽取。")
        return 0

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(payload, encoding="utf-8", newline="\n")

    s = data["sources"]
    print(f"已抽取 → {OUT}")
    print(f"指纹：{data['fingerprint'][:12]}")
    print(f"源文件：{len([v for v in data['ledger'].values() if not v.get('missing')])} 项"
          f"｜缺失 {len(data['missing'])} 项")
    print(f"INFO-KU：公共必填 {len(s['info_ku'].get('common_required', []))}"
          f" / 条件 {len(s['info_ku'].get('common_conditional', []))}"
          f" / 正文部分 {len(s['info_ku'].get('body_parts', []))}"
          f" / 类型字段 {sum(len(v['fields']) for v in s['info_ku']['type_fields'].values())}")
    print(f"PNP：分册 {len(s['pnp_volumes'])}｜分组 {sum(len(v['write_groups']) for v in s['pnp_volumes'])}"
          f"｜真实卡 {len(s['pnp_cards'])}｜INFO 示范 {len(s['info_examples'])}")
    print(f"谓词：受控 {len(s['relation_yml']['controlled'])}"
          f" / 历史泛型 {len(s['relation_yml']['legacy'])}"
          f" / inverse {len(s['relation_yml']['inverse'])}")
    print(f"证据：9 列 {len(s['manual']['evidence_columns'])}"
          f" / claim_scope {len(s['manual']['claim_scope'])}"
          f" / 独立性 {len(s['manual']['independence'])}")
    if data["missing"]:
        print("缺失源文件：")
        for m in data["missing"]:
            print(f"  - {m['key']}: {m['path']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
