#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""够用的 YAML 子集读写（零依赖）。

只服务判读三件套的固定形状：
    两级映射、映射的列表、行内列表、带引号的标量。
不支持锚点、多行折叠、块标量等。遇到不认识的缩进就报错，
不静默吞掉——判读文件写坏了必须当场发现。
"""

from __future__ import annotations

import json
import re


def _unquote(v: str) -> str:
    if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
        if v[0] == '"':
            return json.loads(v)
        return v[1:-1].replace("''", "'")
    return v


def _scalar(v: str):
    v = v.strip()
    if v == "":
        return None
    if v.startswith("[") and v.endswith("]"):
        inner = v[1:-1].strip()
        return [_unquote(x.strip()) for x in inner.split(",")] if inner else []
    if v in ("true", "false"):
        return v == "true"
    if v in ("null", "~"):
        return None
    if re.fullmatch(r"-?\d+", v):
        return int(v)
    return _unquote(v)


def loads(text: str):
    lines = [ln for ln in text.splitlines() if ln.strip() and not ln.lstrip().startswith("#")]
    value, _ = _parse_block(lines, 0, -1)
    return value if value is not None else {}


def _next_indent(lines: list[str], i: int) -> int | None:
    if i >= len(lines):
        return None
    ln = lines[i]
    return len(ln) - len(ln.lstrip(" "))


def _parse_block(lines: list[str], i: int, parent_indent: int):
    """返回 (值, 下一行下标)。块类型由首行决定。"""
    if i >= len(lines):
        return None, i
    indent = len(lines[i]) - len(lines[i].lstrip(" "))
    if lines[i].strip().startswith("- "):
        return _parse_list(lines, i, indent)
    return _parse_map(lines, i, indent)


def _parse_map(lines: list[str], i: int, indent: int):
    out: dict = {}
    while i < len(lines):
        cur = len(lines[i]) - len(lines[i].lstrip(" "))
        if cur < indent:
            break
        if cur > indent:
            raise ValueError(f"缩进错乱：{lines[i]!r}")
        body = lines[i].strip()
        if body.startswith("- "):
            break
        key, sep, val = body.partition(":")
        if not sep:
            raise ValueError(f"无法解析的行：{lines[i]!r}")
        key = _unquote(key.strip())
        val = val.strip()
        i += 1
        if val != "":
            out[key] = _scalar(val)
            continue
        # 空值：以下一行的缩进与首字符决定是映射还是列表
        ni = _next_indent(lines, i)
        if ni is None or ni <= cur:
            out[key] = None
            continue
        child, i = _parse_block(lines, i, cur)
        out[key] = child
    return out, i


def _parse_list(lines: list[str], i: int, indent: int):
    out: list = []
    while i < len(lines):
        cur = len(lines[i]) - len(lines[i].lstrip(" "))
        if cur < indent:
            break
        if cur != indent or not lines[i].strip().startswith("- "):
            break
        body = lines[i].strip()[2:].strip()
        i += 1
        if not body:
            child, i = _parse_block(lines, i, indent)
            out.append(child)
            continue
        if ":" in body:
            key, _, val = body.partition(":")
            item = {_unquote(key.strip()): _scalar(val)}
            # 同一列表项的后续键缩进比 "- " 多两格
            ni = _next_indent(lines, i)
            if ni is not None and ni > indent:
                rest, i = _parse_map(lines, i, ni)
                item.update(rest)
            out.append(item)
        else:
            out.append(_scalar(body))
    return out, i


def dumps(obj, indent: int = 0) -> str:
    """按固定形状输出。字符串按需加引号，避免中文标点被误读。"""
    pad = "  " * indent
    out: list[str] = []
    if not isinstance(obj, dict):
        raise TypeError("顶层必须是映射")
    for k, v in obj.items():
        if isinstance(v, dict):
            out.append(f"{pad}{k}:")
            out.append(dumps(v, indent + 1).rstrip("\n"))
        elif isinstance(v, list) and v and all(isinstance(x, dict) for x in v):
            out.append(f"{pad}{k}:")
            for item in v:
                for n, (ik, iv) in enumerate(item.items()):
                    lead = f"{pad}  - " if n == 0 else f"{pad}    "
                    out.append(f"{lead}{ik}: {_emit(iv)}")
        elif isinstance(v, list):
            out.append(f"{pad}{k}: [{', '.join(_emit(x) for x in v)}]")
        else:
            out.append(f"{pad}{k}: {_emit(v)}")
    return "\n".join(out) + "\n"


def _emit(v) -> str:
    if isinstance(v, bool):
        return "true" if v else "false"
    if v is None:
        return '""'
    if isinstance(v, int):
        return str(v)
    s = str(v)
    if s == "":
        return '""'
    if re.fullmatch(r"[A-Za-z0-9._/\-]+", s) and s not in ("true", "false", "null"):
        return s
    return json.dumps(s, ensure_ascii=False)
