#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
契约自检：检查输入与生成物是否自洽。

用法：
  python checks/validate_contract.py

返回非零表示存在结构错误；错误必须修复后重跑 adapt.py。
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SNAKE = re.compile(r"^[a-z][a-z0-9_]*$")

errors: list[str] = []
warnings: list[str] = []


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def check(condition: bool, message: str) -> None:
    if not condition:
        errors.append(message)


def main() -> int:
    profile = load(ROOT / "profile" / "design-history.json")
    types_doc = load(ROOT / "catalog" / "types.json")
    metadata = load(ROOT / "catalog" / "metadata.json")
    schema_path = ROOT / "build" / "03-schema.json"
    if not schema_path.exists():
        print("缺少 build/03-schema.json，请先运行 python adapt.py")
        return 1
    schema = load(schema_path)

    by_id = {t["id"]: t for t in types_doc["types"]}
    active_ids = profile["type_policy"]["active"]
    disabled_ids = [d["id"] for d in profile["type_policy"]["disabled"]]
    meta_ids = [f["id"] for tier in metadata["tiers"] for f in tier["fields"]]
    forbidden = set(profile["field_policy"]["forbidden_content_fields"])
    limits = profile["validation"]

    # 1. 类型集合
    check(len(active_ids) == len(set(active_ids)), "域画像中类型重复")
    check(not (set(active_ids) & set(disabled_ids)), "同一类型同时启用与停用")
    for tid in active_ids:
        check(tid in by_id, f"启用了目录中不存在的类型：{tid}")
        check(bool(SNAKE.match(tid)), f"类型 id 不是 snake_case：{tid}")

    # 2. 层与扩展
    for ext in profile["type_policy"]["extensions"]:
        tid = ext["id"]
        check(tid in active_ids, f"扩展类型未启用：{tid}")
        check(by_id.get(tid, {}).get("layer") == "extension", f"扩展类型层标记错误：{tid}")
        check(bool(ext.get("demote", "").strip()), f"扩展类型缺少降级路径：{tid}")

    # 3. 子类与字段
    for tid in active_ids:
        t = by_id[tid]
        subs = [s["id"] for s in t["sub_types"]]
        fields = [f["id"] for f in t["fields"]]
        check(len(subs) >= limits["min_sub_types"],
              f"{tid} 子类不足 {limits['min_sub_types']} 个")
        check(len(subs) == len(set(subs)), f"{tid} 子类重复")
        check(len(fields) >= limits["min_fields"], f"{tid} 字段不足 {limits['min_fields']} 个")
        check(len(fields) <= limits["max_content_fields"],
              f"{tid} 字段超过 {limits['max_content_fields']} 个")
        check(len(fields) == len(set(fields)), f"{tid} 字段重复")
        for sid in subs:
            check(bool(SNAKE.match(sid)), f"{tid} 的子类 id 非 snake_case：{sid}")
        for fid in fields:
            check(bool(SNAKE.match(fid)), f"{tid} 的字段 id 非 snake_case：{fid}")
        overlap = set(fields) & set(meta_ids)
        check(not overlap, f"{tid} 的内容字段与元数据字段重名：{sorted(overlap)}")
        bad = set(fields) & forbidden
        check(not bad, f"{tid} 的内容字段含关系型字段：{sorted(bad)}")
        check(any(f["level"] == "core" for f in t["fields"]), f"{tid} 没有主干字段")
        for f in t["fields"]:
            check(f["level"] in {"core", "conditional", "optional"},
                  f"{tid}.{f['id']} 的必填性非法：{f['level']}")
            check(bool(f["rule"].strip()), f"{tid}.{f['id']} 缺少填写规则")
        for s in t["sub_types"]:
            check(bool(s["zh"].strip()), f"{tid}.{s['id']} 缺少中文名")

    # 4. 全局元数据
    check(len(meta_ids) == len(set(meta_ids)), "元数据字段重复")
    for tier in metadata["tiers"]:
        check(bool(tier["fields"]), f"{tier['id']} 没有字段")
        for f in tier["fields"]:
            check(f["level"] in {"required", "derived", "optional"},
                  f"元数据 {f['id']} 级别非法：{f['level']}")
    for required in ("title", "name_en", "type", "sub_type", "sources", "created", "updated"):
        check(required in meta_ids, f"元数据缺少必需字段：{required}")
    for derived in profile["field_policy"]["derived_fields"]:
        check(derived in meta_ids, f"派生字段未在元数据中定义：{derived}")

    # 5. schema 与输入一致
    check(schema["frontmatter"]["enums"]["type"] == active_ids,
          "schema 中的类型枚举与域画像不一致")
    check(set(schema["frontmatter"]["enums"]["sub_type"]) == set(active_ids),
          "schema 中的子类表未覆盖全部启用类型")
    for tid in active_ids:
        check(schema["frontmatter"]["enums"]["sub_type"][tid] == [s["id"] for s in by_id[tid]["sub_types"]],
              f"schema 中 {tid} 的子类与目录不一致")
    check(set(schema["disabled_types"][i]["id"] for i in range(len(schema["disabled_types"])))
          == set(disabled_ids), "schema 中的停用类型与域画像不一致")
    check(schema["unknown_tokens"] == metadata["unknown_tokens"], "未知标记不一致")

    # 6. 生成物完整性
    build = ROOT / "build"
    required_files = [
        "01-type-contract.md",
        "02-field-contract.md",
        "03-schema.json",
        "04-portable-prompt.md",
        "04b-portable-prompt.compact.md",
        "05-adaptation-report.md",
    ]
    for name in required_files:
        path = build / name
        check(path.exists(), f"缺少生成物：build/{name}")
        if path.exists():
            check(path.stat().st_size > 500, f"生成物过小，可能未正确生成：build/{name}")

    for name in ("01-type-contract.md", "02-field-contract.md", "04-portable-prompt.md"):
        path = build / name
        if path.exists():
            text = path.read_text(encoding="utf-8")
            for tid in active_ids:
                check(f"`{tid}`" in text, f"build/{name} 未包含类型 {tid}")

    # 7. 提示词不得含具体史实样卡
    prompt = (build / "04-portable-prompt.md")
    if prompt.exists():
        text = prompt.read_text(encoding="utf-8")
        for banned in ("亨利·福特", "Henry Ford", "卡拉瓦乔", "包豪斯德绍"):
            check(banned not in text, f"提示词含示例史实：{banned}")
        check(text.count("## 描述") >= 1, "提示词缺少输出格式中的描述节")

    # 8. 摘要
    if errors:
        print(f"结构错误 {len(errors)} 项：")
        for err in errors:
            print(f"  ✗ {err}")
        for warn in warnings:
            print(f"  ! {warn}")
        return 1

    print("契约自检通过。")
    print(f"  类型 {len(active_ids)}｜停用 {len(disabled_ids)}"
          f"｜子类 {sum(len(by_id[t]['sub_types']) for t in active_ids)}"
          f"｜内容字段 {sum(len(by_id[t]['fields']) for t in active_ids)}"
          f"｜元数据 {len(meta_ids)}")
    for warn in warnings:
        print(f"  ! {warn}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
