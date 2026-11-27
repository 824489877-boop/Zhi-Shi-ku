#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第五步校验器：分类账的一致性（零依赖，Python 3.9+）

查的不是格式，是**账目对不对**：

  C1  结构与字段：必填齐、无未知字段
  C2  角色受控：role ∈ 七值
  C3  三态可算：输入若写了 verdict，必须等于四问算出的结论
  C4  admit 完备：type / sub_type 必填且合法
  C5  pending 可复活：必须有 wait_for，且不得预填 type
  C6  reject 可复活：必须有 note 与 wait_for
  C7  Q3 失败须说明原因：q3=false 时 q3_fail_kind 必填且受控
  C8  引用可回查：quote 去空白后须出现在 ref 指定的行区间内
  C9  唯一性：同一对象不得出现两行
  C10 跨步一致：admit 的类型须与第四步判例一致
  C11 已建卡可核：built=true 的卡必须存在，且 type / sub_type / role 与台账一致
  C12 裁决赛自检：六组规范输入必须命中 R1–R7 中的对应项（防止表序被改坏）

用法：
  python step5/checks/validate_catalog.py
  python step5/checks/validate_catalog.py --quiet

退出码：0 通过（可能有提示）｜1 有错误
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

PKG = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from admission import Ctx, decide, norm_ws  # noqa: E402

REQUIRED = ("object", "ref", "quote", "role", "disambig", "q1", "q2", "q3", "note")
KNOWN = set(REQUIRED) | {"q3_fail_kind", "type", "sub_type", "scope", "wait_for", "built", "card", "verdict"}

# C12：规范输入 → 期望规则。R1–R7 的顺序被改动，这里会先报。
TRUTH_TABLE = [
    ({"role": "mention_only", "disambig": "new", "q1": True, "q2": True, "q3": True}, "reject", "R1"),
    ({"role": "subject", "disambig": "undecided", "q1": True, "q2": True, "q3": True}, "pending", "R2"),
    ({"role": "subject", "disambig": "new", "q1": False, "q2": False, "q3": True}, "reject", "R3"),
    ({"role": "context", "disambig": "new", "q1": False, "q2": True, "q3": True}, "pending", "R4"),
    ({"role": "subject", "disambig": "new", "q1": True, "q2": True, "q3": False,
      "q3_fail_kind": "undetermined"}, "pending", "R5"),
    ({"role": "subject", "disambig": "new", "q1": True, "q2": False, "q3": False,
      "q3_fail_kind": "not_independent"}, "reject", "R6"),
    ({"role": "subject", "disambig": "new", "q1": True, "q2": True, "q3": True}, "admit", "R7"),
]


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def err(self, code: str, msg: str) -> None:
        self.errors.append(f"[{code}] {msg}")

    def warn(self, code: str, msg: str) -> None:
        self.warnings.append(f"[{code}] {msg}")


def fm_field(text: str, key: str) -> str:
    m = re.search(rf"^{key}:\s*(.+)$", text, re.M)
    return m.group(1).strip().strip('"').strip("'") if m else ""


def main() -> int:
    quiet = "--quiet" in sys.argv
    ctx = Ctx()
    r = Report()
    roles = {x["id"] for x in ctx.roles["roles"]}
    kinds = {x["id"] for x in ctx.adm["q3_fail_kinds"]}
    disambig = {x["id"] for x in ctx.adm["disambig_values"]}

    # C12 先跑：表序错了，后面所有结论都不可信
    for row, want_v, want_rule in TRUTH_TABLE:
        got_v, got_rule = decide(row, ctx.roles, ctx.adm)
        if (got_v, got_rule) != (want_v, want_rule):
            r.err("C12", f"裁决表与规范输入不符：期望 {want_rule}→{want_v}，实得 {got_rule}→{got_v}")

    seen: set[str] = set()
    for row in ctx.ledger["rows"]:
        obj = row.get("object", "（未命名）")
        tag = f"`{obj}`"

        # C1
        for k in REQUIRED:
            if row.get(k) in (None, ""):
                r.err("C1", f"{tag} 缺必填字段 `{k}`")
        for k in row:
            if k not in KNOWN:
                r.err("C1", f"{tag} 有未知字段 `{k}`")

        # C2
        if row.get("role") not in roles:
            r.err("C2", f"{tag} 的 role `{row.get('role')}` 不在七值内")

        # C3
        verdict, rule = decide(row, ctx.roles, ctx.adm)
        if "verdict" in row and row["verdict"] != verdict:
            r.err("C3", f"{tag} 写了 `verdict: {row['verdict']}`，但四问算出的是 `{verdict}`（{rule}）")
        if row.get("disambig") not in disambig:
            r.err("C2", f"{tag} 的 disambig `{row.get('disambig')}` 不在 new/same/merge/undecided 内")

        # C7
        if row.get("q3") is False:
            if row.get("q3_fail_kind") not in kinds:
                r.err("C7", f"{tag} 的 Q3 为 false，须写 `q3_fail_kind`（undetermined / not_independent）")
        elif row.get("q3_fail_kind"):
            r.warn("C7", f"{tag} 的 Q3 为 true，却写了 `q3_fail_kind`")

        # C4 / C5 / C6
        if verdict == "admit":
            tid, sub = row.get("type"), row.get("sub_type")
            if not tid:
                r.err("C4", f"{tag} 判 admit 但没有 `type`")
            elif tid not in ctx.subs:
                r.err("C4", f"{tag} 的 type `{tid}` 不在启用类型内")
            elif sub not in ctx.subs[tid]:
                r.err("C4", f"{tag} 的 sub_type `{sub}` 不在 {tid} 的受控子类内")
        elif verdict == "pending":
            if not row.get("wait_for"):
                r.err("C5", f"{tag} 判 pending 但没有 `wait_for`（等什么）")
            if row.get("type"):
                r.warn("C5", f"{tag} 判 pending 却预先填了 `type`——待决不该先定类型")
        else:
            if not row.get("note"):
                r.err("C6", f"{tag} 判 reject 但没有 `note`（为什么不建）")
            if not row.get("wait_for"):
                r.warn("C6", f"{tag} 判 reject 但没有 `wait_for`（复活条件）")

        # C8
        if not ctx.ref_ok(row):
            r.err("C8", f"{tag} 的引用回查不到：`{row.get('quote','')[:18]}…` 不在 {row.get('ref')} 的行区间内")

        # C9
        if obj in seen:
            r.err("C9", f"{tag} 在台账里出现不止一次")
        seen.add(obj)

        # C10
        h = ctx.hard_of(obj)
        if h and verdict == "admit":
            mine = f"{row['type']}/{row.get('sub_type','')}".rstrip("/")
            hv = h["verdict"]
            if not (hv == mine or (hv == row["type"] and "/" not in hv)):
                r.err("C10", f"{tag} 第五步判 `{mine}`，第四步判 `{hv}`")

        # C11
        if row.get("built"):
            cp = PKG / row.get("card", "")
            if not row.get("card") or not cp.exists():
                r.err("C11", f"{tag} 标了 `built: true` 但找不到卡文件（`card` 字段为空或路径不存在）")
            else:
                text = cp.read_text(encoding="utf-8")
                for k, want in (("type", row["type"]), ("sub_type", row.get("sub_type")),
                                ("role", row.get("role"))):
                    got = fm_field(text, k)
                    if got != want:
                        r.err("C11", f"{tag} 的卡 {cp.name} 写 `{k}: {got}`，台账写 `{want}`")

    # 角色盖不到任何对象时只提示，不报错——新一章可能确实没有 context
    unused = [x["id"] for x in ctx.roles["roles"] if not any(r0["role"] == x["id"] for r0 in ctx.ledger["rows"])]
    if unused:
        r.warn("C2", f"这些角色在本章没有实例：{'、'.join(unused)}（不是错误，但说明语料没检验它们）")

    if not quiet:
        for w in r.warnings:
            print(f"  提示 {w}")
    if r.errors:
        print(f"\n分类账校验失败：{len(r.errors)} 个错误")
        for e in r.errors:
            print(f"  错误 {e}")
        return 1
    print(f"分类账校验通过：{len(ctx.ledger['rows'])} 个对象｜"
          f"admit {len(ctx.admit)}／pending {len(ctx.pending)}／reject {len(ctx.reject)}｜"
          f"提示 {len(r.warnings)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
