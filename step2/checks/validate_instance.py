#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
My-Agent KDS · 卡片校验器（零依赖，Python 3.9+）

用第二步生成的 22-instance.schema.json 检查一张具体知识元卡：
frontmatter、角色、十二节顺序、三列表的证据列、关系谓词、命名、占位残留。

用法：
  python validate_instance.py <卡片.md> [更多卡片...]
  python validate_instance.py build/skeletons/work.md --allow-placeholder
  python validate_instance.py 03-knowledge/units/persons/          # 校验整个目录
  python validate_instance.py <卡片> --quiet

退出码：0 通过（可能有警告）｜1 有错误｜2 参数或 schema 问题
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SCHEMA = ROOT.parent / "build" / "22-instance.schema.json"

PLACEHOLDER = re.compile(r"<[^>\n]{1,40}>|\bTODO\b|\bNone\b|待填|TBD")
EVIDENCE = re.compile(r"^S\d+([，,；;]\s*p?\.?\s*\d+[–-]?\d*)?")
UNKNOWN = {"未核", "未载", "不适用"}
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


class Report:
    def __init__(self, path: Path):
        self.path = path
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def err(self, code: str, msg: str) -> None:
        self.errors.append(f"[{code}] {msg}")

    def warn(self, code: str, msg: str) -> None:
        self.warnings.append(f"[{code}] {msg}")


def split_frontmatter(lines: list[str]) -> tuple[list[str], int]:
    if lines and lines[0].strip() == "---":
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                return lines[1:i], i + 1
    return [], 0


def parse_frontmatter(fm: list[str]) -> dict:
    """够用的行解析：只取顶层键、sources 条目、relations 条目。"""
    data: dict = {"keys": [], "sources": [], "relations": []}
    cur_list = None
    cur_item: dict | None = None
    base_indent: dict = {}
    for raw in fm:
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        top = re.match(r"^([a-z_]+):\s*(.*)$", raw)
        if top:
            key, val = top.group(1), top.group(2).strip()
            data["keys"].append(key)
            if key in ("sources", "relations"):
                cur_list = key
                cur_item = None
            else:
                data[key] = val
                cur_list = None
                cur_item = None
            continue
        item = re.match(r"^(\s*)-\s+([a-z_]+):\s*(.*)$", raw)
        if item and cur_list:
            indent = len(item.group(1))
            base = base_indent.setdefault(cur_list, indent)
            if indent == base:
                cur_item = {item.group(2): item.group(3).strip()}
                data[cur_list].append(cur_item)
            # 比基准更深的 "- key:" 属嵌套列表（如 original_quotes），不另起条目
            continue
        sub = re.match(r"^\s+([a-z_]+):\s*(.*)$", raw)
        if sub and cur_item is not None:
            cur_item[sub.group(1)] = sub.group(2).strip()
    return data


def split_sections(lines: list[str], start: int) -> list[tuple[str, list[str]]]:
    sections, cur, buf = [], None, []
    for line in lines[start:]:
        m = re.match(r"^##\s+(.+?)\s*$", line)
        if m:
            if cur is not None:
                sections.append((cur, buf))
            cur, buf = m.group(1), []
            continue
        if cur is not None:
            buf.append(line)
    if cur is not None:
        sections.append((cur, buf))
    return sections


def tables_in(buf: list[str]) -> list[tuple[list[str], list[list[str]]]]:
    out, header, rows = [], None, []
    for line in buf:
        s = line.strip()
        if s.startswith("|"):
            cells = [c.strip() for c in s.strip("|").split("|")]
            if all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
                continue
            if header is None:
                header = cells
            else:
                rows.append(cells)
        else:
            if header:
                out.append((header, rows))
            header, rows = None, []
    if header:
        out.append((header, rows))
    return out


def check_file(path: Path, schema: dict, allow_placeholder: bool) -> Report:
    r = Report(path)
    text = path.read_text(encoding="utf-8-sig", errors="replace")
    lines = text.splitlines()
    fm_lines, body_start = split_frontmatter(lines)

    # ---- G1 frontmatter
    if not fm_lines:
        r.err("G1", "缺 frontmatter")
        return r
    fm = parse_frontmatter(fm_lines)
    meta = {f["id"]: f for f in schema["frontmatter"]}
    for fid, f in meta.items():
        if f["level"] == "required" and fid not in fm["keys"]:
            r.err("G1", f"缺必填字段 `{fid}`")
    for k in fm["keys"]:
        if k not in meta:
            hint = "关系应写进关系层（`## 关系` 节与关系记录表），不放 frontmatter" if k == "relations" \
                else "类型专有属性应进正文，不进 frontmatter"
            r.err("G1", f"frontmatter 出现契约外字段 `{k}`：{hint}")

    # ---- G13 认识论角色
    roles = schema.get("roles") or {}
    all_roles = [x["id"] for x in roles.get("all", [])]
    blocked = roles.get("blocked") or []
    role = (fm.get("role") or "").strip().strip('"').strip("'")
    if not role:
        r.err("G13", "缺 `role`（subject / actor / context / source_document 之一）")
    elif "<" in role:
        if not allow_placeholder:
            r.err("G13", f"`role: {role}` 仍是占位")
    elif role in blocked:
        r.err("G13", f"`role: {role}` 是不可建卡角色——这类对象不该有卡，应记 mention 表")
    elif all_roles and role not in all_roles:
        r.err("G13", f"`role: {role}` 不是受控角色（可选：{', '.join(all_roles)}）")
    else:
        hint = next((x for x in roles.get("all", []) if x["id"] == role), {})
        tid0 = (fm.get("type") or "").strip().strip('"')
        if tip := hint.get("typical_types"):
            if tid0 in schema["types"] and tid0 not in tip:
                r.warn("G13", f"`role: {role}` 与 `type: {tid0}` 非常见搭配（常见：{', '.join(tip)}）")

    # ---- G2 类型与子类
    tid = (fm.get("type") or "").strip().strip('"').strip("'")
    tinfo = schema["types"].get(tid)
    if not tinfo:
        r.err("G2", f"`type: {tid}` 不在启用的类型内（见 schema 的 type 枚举）")
        return r
    sub = (fm.get("sub_type") or "").strip().strip('"').strip("'")
    if sub and "<" not in sub and sub not in tinfo["sub_types"]:
        r.err("G2", f"`sub_type: {sub}` 不在 {tid} 的受控子类内（可选：{', '.join(tinfo['sub_types'][:6])}…）")

    # ---- G3 来源
    if not fm["sources"]:
        r.err("G3", "`sources` 为空")
    for i, s in enumerate(fm["sources"], 1):
        if "<" in (s.get("citation") or "") or not s.get("citation"):
            r.err("G3", f"sources[{i}] 缺 citation 或仍是占位")
        if not s.get("location"):
            r.err("G3", f"sources[{i}] 缺 location（章节／印刷页／行段／网页小节）")
    sc = (fm.get("source_count") or "").strip().strip('"')
    if sc and sc.isdigit() and int(sc) != len(fm["sources"]):
        r.err("G3", f"`source_count: {sc}` 与 sources 实际 {len(fm['sources'])} 条不一致")
    for d in ("created", "updated"):
        v = (fm.get(d) or "").strip().strip('"').strip("'")
        if v and not DATE.match(v):
            r.err("G3", f"`{d}: {v}` 不是 YYYY-MM-DD")

    # ---- G12 派生值
    es = (fm.get("evidence_status") or "").strip().strip('"')
    allowed_es = {"unverified", "source_backed", "partially_verified", "externally_verified", "model_supported"}
    if es and es not in allowed_es:
        r.err("G12", f"`evidence_status: {es}` 不是受控值")
    if (fm.get("consensus") or "").strip('"') == "confirmed" and es in ("unverified", ""):
        r.warn("G12", "consensus 为 confirmed 但证据状态仍是 unverified")

    # ---- body 节
    secs = split_sections(lines, body_start)
    names = [n for n, _ in secs]
    order = [s["id"] for s in schema["sections"]]
    unknown = [n for n in names if n not in order]
    for n in unknown:
        r.err("G4", f"契约外小节 `## {n}`")
    idx = [order.index(n) for n in names if n in order]
    if idx != sorted(idx):
        r.err("G4", f"小节顺序错乱：{' → '.join(n for n in names if n in order)}")
    for s in schema["sections"]:
        if s["required"] and s["id"] not in names:
            r.err("G4", f"缺必填小节 `## {s['id']}`")

    body = dict(secs)

    # ---- G6 描述双语
    if "描述" in body:
        d = "\n".join(body["描述"])
        zh = re.search(r"\*\*中文[：:]\*\*\s*(.+)", d)
        en = re.search(r"\*\*English[：:]?\*\*\s*(.+)", d)
        if not zh or not zh.group(1).strip():
            r.err("G6", "描述缺中文行或为空")
        if not en or not en.group(1).strip():
            r.err("G6", "描述缺 English 行或为空")

    # ---- G5 知识主体三列
    if "知识主体" in body:
        ts = tables_in(body["知识主体"])
        if not ts:
            r.err("G5", "知识主体没有任何字段表")
        for header, rows in ts:
            if header[:2] != ["字段", "值"]:
                r.err("G5", f"表头应为 `字段 | 值 | 证据`，实为 `{' | '.join(header)}`")
                continue
            if len(header) < 3:
                r.err("G5", "表缺证据列")
                continue
            for row in rows:
                if len(row) < 3:
                    r.err("G5", f"行 `{row[0]}` 列数不足")
                    continue
                ev = row[2].strip()
                if not ev:
                    r.err("G5", f"行 `{row[0]}` 证据列为空")
                elif not (EVIDENCE.match(ev) or ev in UNKNOWN or ev.startswith("未核")):
                    r.warn("G5", f"行 `{row[0]}` 证据列不是 S1/S2 或未知标记：{ev}")
                if not row[1].strip():
                    r.err("G5", f"行 `{row[0]}` 值为空")

    # ---- G7 内容区不得有关系字段
    if "知识主体" in body:
        rel_words = ["父亲", "母亲", "配偶", "子女", "师承", "导师", "任职", "成员", "委托人", "赞助人",
                     "收藏者", "所有者", "创作者", "作者", "影响", "继承"]
        for header, rows in tables_in(body["知识主体"]):
            for row in rows:
                name = row[0]
                for w in rel_words:
                    if w in name:
                        r.err("G7", f"内容区出现关系型字段 `{name}`，应进关系层")
                        break

    # ---- G8/G9 关系
    if "关系" in body:
        # 关系节按「与X」分多张表是常态，必须逐表检查；
        # 只取 ts[0] 会让第二张表起的谓词全部逃过受控表校验。
        for ti, (header, rows) in enumerate(tables_in(body["关系"])):
            if ti == 0 and header[:3] != schema["relations"]["display_table"]:
                r.warn("G8", f"关系表头建议 `{' | '.join(schema['relations']['display_table'])}`")
            for row in rows:
                if row and row[0].startswith("（暂无）"):
                    continue
                m = re.search(r"`([a-z_]+)`", row[0] if row else "")
                if not m:
                    r.err("G8", f"关系行缺受控谓词标记：{row[0] if row else ''}")
                    continue
                pred = m.group(1)
                if pred in schema["relations"]["legacy"]:
                    r.err("G8", f"使用了历史泛型谓词 `{pred}`，不得新增")
                elif pred not in schema["relations"]["predicates"]:
                    r.err("G8", f"谓词 `{pred}` 不在受控表")
                if len(row) >= 3 and not row[2].strip():
                    r.err("G9", f"关系 `{pred}` 缺语境与证据")
    for i, rel in enumerate(fm["relations"], 1):
        pred = (rel.get("relation_type") or "").strip().strip('"')
        if pred and pred not in schema["relations"]["predicates"]:
            r.err("G8", f"frontmatter relations[{i}] 谓词 `{pred}` 不在受控表")
        if not any(k in rel for k in ("evidence_ref", "claim_id", "needs_evidence")):
            r.err("G9", f"frontmatter relations[{i}] 缺 evidence_ref / claim_id / needs_evidence")

    # ---- G10 占位
    if not allow_placeholder:
        for i, line in enumerate(lines, 1):
            m = PLACEHOLDER.search(line)
            if m:
                r.err("G10", f"第 {i} 行有占位残留：{m.group(0)}")

    # ---- G11 命名
    name = path.name
    stem = path.stem
    if not re.fullmatch(r"[a-z0-9-]+", stem):
        r.err("G11", f"文件名 `{name}` 只允许 a-z、0-9、连字符")
    for suf in ("-work", "-product", "-publication", "-procedure", "-method", "-place", "-location"):
        if stem.endswith(suf):
            r.err("G11", f"文件名带冗余后缀 `{suf}`")
    if tid in ("work", "event") and not re.search(r"\d{4}", stem):
        # 例外：年代未核的单件。不得为了凑文件名而编一个年份，
        # 用 `-undated` 明示「本卡没有可用的年代」，与 date: 未核 对应。
        if not stem.endswith("-undated"):
            r.err("G11", f"{tid} 文件名缺年份后缀（年代未核者用 `-undated`）")
    return r


def collect(target: Path) -> list[Path]:
    if target.is_dir():
        return sorted(p for p in target.rglob("*.md") if not p.name.startswith("_"))
    return [target]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("targets", nargs="+")
    ap.add_argument("--allow-placeholder", action="store_true")
    ap.add_argument("--quiet", action="store_true")
    args = ap.parse_args()

    if not SCHEMA.exists():
        print(f"缺少 schema：{SCHEMA}\n先运行 python step2/build_instances.py")
        return 2
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))

    files: list[Path] = []
    for t in args.targets:
        p = Path(t)
        if not p.exists():
            print(f"找不到：{p}")
            return 2
        files.extend(collect(p))

    total_err = total_warn = 0
    for f in files:
        r = check_file(f, schema, args.allow_placeholder)
        total_err += len(r.errors)
        total_warn += len(r.warnings)
        if r.errors or (r.warnings and not args.quiet):
            print(f"\n{'✗' if r.errors else '!'} {f}")
            for e in r.errors:
                print(f"   错误 {e}")
            for w in r.warnings[:6]:
                print(f"   提示 {w}")
        elif not args.quiet:
            print(f"✓ {f}")

    print(f"\n共 {len(files)} 个文件｜错误 {total_err}｜提示 {total_warn}")
    return 1 if total_err else 0


if __name__ == "__main__":
    sys.exit(main())
