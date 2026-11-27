#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
My-Agent KDS · 域适配器（零依赖，Python 3.9+）

输入：
  profile/<profile_id>.json   域画像（唯一需要人工修改的文件）
  catalog/types.json          类型目录（全类型超集 + 字段契约）
  catalog/metadata.json       全局元数据与内容节契约

输出（build/）：
  01-type-contract.md         类型契约
  02-field-contract.md        字段契约
  03-schema.json              机器可读 schema
  04-portable-prompt.md       可直接粘贴给其他大模型的完整提示词
  04b-portable-prompt.compact.md  紧凑版提示词
  05-adaptation-report.md     适配报告（决策、源体系对照、待确认项）

用法：
  python adapt.py                     生成全部产物
  python adapt.py --check             只比对，不写入；有漂移返回非零
  python adapt.py --profile XXX       指定域画像（不含扩展名）
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BUILD = ROOT / "build"

LEVEL_ZH = {"core": "主干", "conditional": "条件", "optional": "可选"}
META_LEVEL_ZH = {"required": "必填", "derived": "派生", "optional": "可选"}


# ---------------------------------------------------------------- 基础工具

def load_json(path: Path) -> dict:
    if not path.exists():
        raise SystemExit(f"缺少输入文件：{path}")
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise SystemExit(f"JSON 解析失败：{path}\n{exc}") from exc


def cell(value) -> str:
    text = str(value).replace("|", "／").replace("\n", " ")
    return text.strip()


def md_table(headers: list[str], rows: list[list]) -> str:
    lines = ["| " + " | ".join(headers) + " |",
             "|" + "|".join(["---"] * len(headers)) + "|"]
    for row in rows:
        lines.append("| " + " | ".join(cell(c) for c in row) + " |")
    return "\n".join(lines)


def bullet_list(items, sep="、") -> str:
    return sep.join(str(i) for i in items) if items else "—"


def digest_of(*docs: dict) -> str:
    payload = json.dumps(docs, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def doc_header(title: str, subtitle: str, profile: dict, digest: str, extra: str = "") -> str:
    return (
        f"# {title}\n\n"
        f"> {subtitle}\n>\n"
        f"> 域画像：`profile/{profile['profile_id']}.json`｜类型目录：`catalog/types.json`"
        f"｜元数据：`catalog/metadata.json`\n>\n"
        f"> 生成器：`adapt.py`｜生成日期：{date.today().isoformat()}"
        f"｜输入指纹：`{digest[:12]}`\n>\n"
        f"> **本文件为生成物，请勿手改。修改输入后运行 `python adapt.py`。**"
        f"{extra}\n"
    )


# ---------------------------------------------------------------- 解析输入

def resolve(profile: dict, types_doc: dict):
    by_id = {t["id"]: t for t in types_doc["types"]}
    active_ids = profile["type_policy"]["active"]
    missing = [i for i in active_ids if i not in by_id]
    if missing:
        raise SystemExit(f"域画像启用了类型目录中不存在的类型：{missing}")
    duplicated = [i for i in active_ids if active_ids.count(i) > 1]
    if duplicated:
        raise SystemExit(f"域画像中类型重复：{sorted(set(duplicated))}")

    disabled_ids = [d["id"] for d in profile["type_policy"]["disabled"]]
    overlap = set(active_ids) & set(disabled_ids)
    if overlap:
        raise SystemExit(f"同一类型同时启用与停用：{sorted(overlap)}")

    active = [by_id[i] for i in active_ids]
    disabled = profile["type_policy"]["disabled"]
    return active, disabled, by_id


def stats(active: list[dict], metadata: dict) -> dict:
    meta_fields = [f for tier in metadata["tiers"] for f in tier["fields"]]
    return {
        "types": len(active),
        "sub_types": sum(len(t["sub_types"]) for t in active),
        "content_fields": sum(len(t["fields"]) for t in active),
        "meta_fields": len(meta_fields),
        "meta_required": sum(1 for f in meta_fields if f["level"] == "required"),
        "meta_derived": sum(1 for f in meta_fields if f["level"] == "derived"),
        "meta_optional": sum(1 for f in meta_fields if f["level"] == "optional"),
    }


# ---------------------------------------------------------------- 01 类型契约

def render_type_contract(profile, active, disabled, types_doc, metadata, digest) -> str:
    st = stats(active, metadata)
    layer_zh = {k: v["zh"] for k, v in types_doc["layers"].items()}

    parts = [doc_header(
        f"知识元类型契约 · {profile['domain']['name_zh']}",
        "第一步产物：类型与字段适配。只定义「什么可以建卡、建成哪一类」，不包含任何知识内容。",
        profile, digest,
    )]

    parts.append(f"""
## 一、适配结论

{md_table(["项", "值"], [
    ["域", f"{profile['domain']['name_zh']}（{profile['domain']['name_en']}）"],
    ["启用类型", f"{st['types']} 类"],
    ["受控子类", f"{st['sub_types']} 个"],
    ["类型专有字段", f"{st['content_fields']} 个"],
    ["全局元数据字段", f"{st['meta_fields']} 个（必填 {st['meta_required']}／派生 {st['meta_derived']}／可选 {st['meta_optional']}）"],
    ["停用类型", f"{len(disabled)} 类（附替代路径）"],
])}

**适配原则**：类型回答的是「这条知识是什么」，不是「这个对象属于哪个行业」。因此先判断知识种类（术语、观念、流派、工艺、事件），再判断对象种类（机构、地点、作品、文本、人物）。
""")

    rows = []
    for d in profile["decision_order"]:
        rows.append([d["step"], d["question"], f"`{d['result']}`", d["note"]])
    parts.append("## 二、判定顺序（自上而下，命中即停）\n\n" + md_table(
        ["步", "判定问题", "落点类型", "说明"], rows) + "\n")

    rows = []
    for t in active:
        rows.append([
            f"`{t['id']}`", t["zh"], layer_zh[t["layer"]],
            t["question"], t["test"], len(t["sub_types"]), len(t["fields"]),
        ])
    parts.append("## 三、类型总表\n\n" + md_table(
        ["类型", "中文", "层", "回答的问题", "判定测试", "子类", "内容字段"], rows) + "\n")

    parts.append("## 四、逐类契约\n")
    for idx, t in enumerate(active, 1):
        subs = "、".join(f"`{s['id']}` {s['zh']}" for s in t["sub_types"])
        fields = "、".join(f"`{f['id']}`" for f in t["fields"])
        moved = "、".join(t["moved_out"])
        parts.append(f"""
### 4.{idx} `{t['id']}` {t['zh']}（{t['en']}）

- **层**：{layer_zh[t['layer']]}
- **回答**：{t['question']}
- **判定**：{t['test']}
- **边界**：{t['boundary']}
- **本域说明**：{t['design_note']}
- **受控子类**：{subs}
- **内容字段（{len(t['fields'])}，完整规则见 `02-field-contract.md`）**：{fields}
- **移出内容、进关系层**：{moved}
""")

    rows = [[f"`{d['id']}`", d["zh"], d["reason"], d["replacement"]] for d in disabled]
    parts.append("## 五、未启用类型与替代路径\n\n"
                 "停用不等于不存在，而是本域不为其单独建卡；信息由替代路径承载，不丢失。\n\n"
                 + md_table(["类型", "中文", "停用理由", "替代路径"], rows) + "\n")

    return "\n".join(parts).rstrip() + "\n"


# ---------------------------------------------------------------- 02 字段契约

def role_block(roles_doc: dict, admission: dict) -> str:
    """角色与准入的正文块，字段契约与提示词共用。"""
    cardable = [r for r in roles_doc["roles"] if r["cardable"]]
    blocked = [r for r in roles_doc["roles"] if not r["cardable"]]
    rows = [[f"`{r['id']}`", r["zh"], r["question"]] for r in cardable + blocked]
    qs = [[f"**{q['zh']}**（{q['id']}）", q["ask"], q["fail_means"]] for q in admission["questions"]]
    rs = [[r["id"], r["when"], f"`{r['verdict']}`"] for r in admission["rules"]]
    return f"""
### 2.1 认识论角色（role，与 type 正交）

角色回答「这个对象在这项研究里扮演什么」，类型回答「这条知识是什么」。两者不可互相替代：
同一类型下，可能一个是 subject、一个是 context。

{md_table(["role", "中文", "问什么"], rows)}

**硬闸门**：`mention_only`、`subject_matter`、`apparatus` 三种角色**一律不建卡**，写进 mention 表。
卡上只允许出现前四个值——能过准入的对象才建卡，所以卡上的 role 必然是这四个之一。

#### 准入四问

{md_table(["问", "问题", "不通过意味着"], qs)}

#### 三态由四问算出，不许手填

{md_table(["序", "条件", "结论"], rs)}

`pending` 不是 `admit` 的草稿：待决不建卡，必须写清等什么（`wait_for`）。`reject` 必须进 mention 表并写明复活条件。
常见误用：{'；'.join(admission['misuse'])}。
"""


def render_field_contract(profile, active, metadata, digest, roles_doc: dict, admission: dict) -> str:
    st = stats(active, metadata)
    layer_rows = [
        ["元数据", "身份、溯源、治理、检索", "缺了就无法定位或无法校验",
         f"本文第二节，共 {st['meta_fields']} 个字段"],
        ["内容", "对象自身的属性与知识", "描述这个对象「是什么、怎么样」",
         f"本文第四节，按类型分表，共 {st['content_fields']} 个"],
        ["关系", "对象与其他知识元的联系", "需要指向另一个知识元", "`## 关系` 一节，谓词受控"],
    ]
    parts = [doc_header(
        f"知识元字段契约 · {profile['domain']['name_zh']}",
        "第一步产物：字段的唯一事实源。规定每个值写在哪一层、叫什么、什么形式、是否必填。",
        profile, digest,
    )]

    parts.append(f"""
## 一、三个层，一条信息只放一处

{md_table(["层", "装什么", "判定标准", "本契约位置"], layer_rows)}

**硬边界**：凡是需要指向另一个知识元的字段（亲缘、师承、任职、成员、创作、委托、收藏、所有权、影响、继承、代表作），一律进关系层。内容区不设这类字段，避免出现两套事实源。
""")

    parts.append("## 二、全局元数据字段\n")
    for tier in metadata["tiers"]:
        rows = [[f"`{f['id']}`", f["zh"], META_LEVEL_ZH[f["level"]], f["value"], f["rule"]]
                for f in tier["fields"]]
        parts.append(f"### {tier['id']} {tier['zh']}\n\n{tier['note']}\n\n"
                     + md_table(["字段", "中文", "级别", "值形式", "规则"], rows) + "\n")

    parts.append(role_block(roles_doc, admission))

    parts.append("## 三、内容区五节\n\n" + md_table(
        ["节", "必需", "写什么"],
        [[f"`## {s['id']}`", "是" if s["required"] else "可选", s["rule"]] for s in metadata["sections"]]
    ) + "\n")

    parts.append("## 四、类型专有字段\n")
    for idx, t in enumerate(active, 1):
        rows = [[f"`{f['id']}`", f["zh"], LEVEL_ZH[f["level"]], f["value"], f["rule"]]
                for f in t["fields"]]
        parts.append(f"### 4.{idx} `{t['id']}` {t['zh']}（{len(t['fields'])} 字段）\n\n"
                     + md_table(["字段", "中文", "必填性", "值形式", "填写规则"], rows) + "\n")

    parts.append("""## 五、值的写法

""" + md_table(["情形", "写法", "禁止"], [
        ["精确日期", "`1868-04-28`", "把只有年份的日期补成 1 月 1 日"],
        ["约年／存疑", "`约 1600`、`1650?`", "用约年冒充精确值"],
        ["区间", "`1925–1930`", "把影响延续期写成存续期"],
        ["尺寸", "`高 120 cm × 宽 90 cm（画面）`", "只写数字不写测量对象"],
        ["证据", "`[S1，L338]`、`[S2，第 3 节；2026-11-20]`", "只写书名不写定位"],
        ["未知", "`未核`／`未载`／`不适用`（三选一）", "写「不详」「暂无」「待补」「None」"],
        ["多值", "表格逐行，末列为证据", "把多个值塞进一个单元格"],
    ]) + """

## 六、禁止清单

""" + "\n".join(f"{i}. {r}" for i, r in enumerate(metadata["hard_rules"], 1)) + """

7. 禁止把评价、争论写成定论；具名批评须带提出者与时间。
8. 禁止用字段齐全冒充内容完整；来源不支持的字段整段不出现。
9. 禁止把模型推断写成来源陈述；无法归属的判断标为分析并注明归属。
""")

    return "\n".join(parts).rstrip() + "\n"


# ---------------------------------------------------------------- 03 schema

def render_schema(profile, active, disabled, metadata, digest, roles_doc: dict) -> str:
    meta_fields = [f for tier in metadata["tiers"] for f in tier["fields"]]
    schema = {
        "$schema": "my-agent-kds/contract@1.0",
        "profile": profile["profile_id"],
        "domain": profile["domain"],
        "input_digest": digest,
        "layers": {t["id"]: t["layer"] for t in active},
        "frontmatter": {
            "required": [f["id"] for f in meta_fields if f["level"] == "required"],
            "derived": [f["id"] for f in meta_fields if f["level"] == "derived"],
            "optional": [f["id"] for f in meta_fields if f["level"] == "optional"],
            "enums": {
                "type": [t["id"] for t in active],
                "sub_type": {t["id"]: [s["id"] for s in t["sub_types"]] for t in active},
                "role": [r["id"] for r in roles_doc["roles"]],
                "role_cardable": [r["id"] for r in roles_doc["roles"] if r["cardable"]],
                "role_blocked": [r["id"] for r in roles_doc["roles"] if not r["cardable"]],
                "status": ["active", "superseded"],
                "evidence_status": ["unverified", "source_backed", "partially_verified",
                                    "externally_verified", "model_supported"],
                "confidence": ["low", "medium", "high"],
                "consensus": ["tentative", "confirmed", "disputed"],
            },
        },
        "sections": [
            {"id": s["id"], "required": s["required"], "rule": s["rule"]}
            for s in metadata["sections"]
        ],
        "types": [
            {
                "id": t["id"],
                "zh": t["zh"],
                "layer": t["layer"],
                "question": t["question"],
                "test": t["test"],
                "boundary": t["boundary"],
                "sub_types": t["sub_types"],
                "fields": [
                    {"id": f["id"], "zh": f["zh"], "level": f["level"], "value": f["value"]}
                    for f in t["fields"]
                ],
                "moved_out": t["moved_out"],
            }
            for t in active
        ],
        "disabled_types": [{"id": d["id"], "zh": d["zh"], "replacement": d["replacement"]}
                           for d in disabled],
        "forbidden_content_fields": profile["field_policy"]["forbidden_content_fields"],
        "unknown_tokens": metadata["unknown_tokens"],
        "hard_rules": metadata["hard_rules"],
        "validation": profile["validation"],
    }
    return json.dumps(schema, ensure_ascii=False, indent=2) + "\n"


# ---------------------------------------------------------------- 04 提示词

def render_portable_prompt(profile, active, metadata, digest, compact=False, roles_doc=None) -> str:
    roles_doc = roles_doc or load_json(ROOT / "catalog" / "roles.json")
    role_cardable = "／".join(f"`{r['id']}`" for r in roles_doc["roles"] if r["cardable"])
    role_blocked = "／".join(f"`{r['id']}`" for r in roles_doc["roles"] if not r["cardable"])
    role_hint = "｜".join(f"`{r['id']}`＝{r['zh']}" for r in roles_doc["roles"])
    domain = profile["domain"]
    st = stats(active, metadata)
    meta_fields = [f for tier in metadata["tiers"] for f in tier["fields"]]

    head = f"""# 知识元建卡提示词 · {domain['name_zh']}（v1.0）

> 用法：把本文件整份粘贴为系统提示词或首条消息，再提供你的来源文本。
> 本文件只定义结构，**不含任何史实**；知识内容必须由你提供，模型不得自行补写。
> 指纹：`{digest[:12]}`｜类型 {st['types']} 类｜内容字段 {st['content_fields']} 个｜元数据 {st['meta_fields']} 个

---

## 0. 你的角色与边界

你是「{domain['name_zh']}知识蒸馏系统」的建卡 Agent。你只做三件事：

1. 判断一个对象是不是知识元、属于哪一类；
2. 按下面的字段契约写卡；
3. 为每条陈述标注证据位置。

你不做的事：

- **不提供史实**。没有来源就写 `未核`，不得凭记忆补写任何年代、人名、书名、数值。
- **不判断知识结构**（主题、维度、领域），那是后续步骤。
- **不把关系写进内容**。关系只在卡末关系区。
- **不因格式需要而编造**。字段没有内容就不出现。

---

## 1. 一张卡的三个层

| 层 | 装什么 | 不装什么 |
|---|---|---|
| 元数据（frontmatter） | 身份、溯源、治理、检索 | 生卒、材料、尺寸、步骤等内容属性 |
| 内容（正文五节） | 对象自身的属性与知识 | 指向另一个知识元的联系 |
| 关系（卡末） | 与其他人、机构、作品、事件的联系 | 对象自身的属性 |

一条信息只在一个层出现。重复即错误。

---

## 2. 类型定义

"""
    parts = [head]

    if compact:
        rows = []
        for t in active:
            subs = "、".join(s["id"] for s in t["sub_types"])
            fields = "、".join(f["id"] for f in t["fields"])
            rows.append([f"`{t['id']}`", t["zh"], t["test"], subs, fields])
        parts.append(md_table(["类型", "中文", "判定测试", "子类", "内容字段"], rows) + "\n")
    else:
        for idx, t in enumerate(active, 1):
            subs = "、".join(f"`{s['id']}`（{s['zh']}）" for s in t["sub_types"])
            parts.append(f"""### 2.{idx} `{t['id']}` {t['zh']}

- **回答**：{t['question']}
- **判定**：{t['test']}
- **边界**：{t['boundary']}
- **子类**：{subs}

""")

    parts.append("## 3. 判定顺序（自上而下，命中即停）\n\n" + md_table(
        ["步", "问题", "落点"],
        [[d["step"], d["question"], f"`{d['result']}`"] for d in profile["decision_order"]]
    ) + "\n\n判定完成后，再填子类。子类只能取上面列出的值，不得自造。\n")

    parts.append("## 4. 元数据字段\n\n" + md_table(
        ["字段", "中文", "级别", "规则"],
        [[f"`{f['id']}`", f["zh"], META_LEVEL_ZH[f["level"]], f["rule"]] for f in meta_fields]
    ) + f"""

**`role` 是必填**：从 `{role_cardable}` 四值中取一个。`{role_blocked}` 是**不可建卡**的角色——
来源里只是名字、是作品题材、是致谢或书目条目的，不建卡，写 mention 表。不确定时先问「来源对这个对象
说过超过名字的话吗」；答不上就是 mention_only。
{role_hint}

**派生字段说明**：`evidence_status`、`confidence`、`source_count` 由证据流程写入。初建卡时一律写 `evidence_status: unverified`、`confidence: low`、`consensus: tentative`，`source_count` 按 `sources` 实际条数填写。不得自封 `confirmed` 或 `externally_verified`。

""")

    if compact:
        parts.append("""## 5. 内容字段

按第 2 节表格中该类型的字段名填写，值形式与写法遵循：

- 单值用散文；多条目用表格，末列为证据。
- 每个值句末标 `[S1，L338]` 或 `[S2，第 3 节；2026-11-20]`。
- 未知三选一：`未核`、`未载`、`不适用`。
- 无来源支持的字段不出现。

""")
    else:
        parts.append("## 5. 内容字段（按类型）\n")
        for idx, t in enumerate(active, 1):
            rows = [[f"`{f['id']}`", f["zh"], LEVEL_ZH[f["level"]], f["value"], f["rule"]]
                    for f in t["fields"]]
            parts.append(f"### 5.{idx} `{t['id']}` {t['zh']}\n\n"
                         + md_table(["字段", "中文", "必填性", "值形式", "规则"], rows) + "\n")

    parts.append("""## 6. 输出格式

严格按此结构输出，不要增加、合并或重命名小节。

```markdown
---
title: <中文名（English Name）>
name_en: <English Name>
type: <类型 id>
sub_type: <子类 id>
sources:
  - citation: <可引用书目信息>
    location: <章节／页码／行段／网页小节＋访问日期>
    doc_id: <来源标识>
created: <YYYY-MM-DD>
updated: <YYYY-MM-DD>
aliases: []
status: active
evidence_status: unverified
confidence: low
consensus: tentative
source_count: <sources 实际条数>
last_verified: null
review_due: null
---

## 描述

**中文：** <对象是什么、边界在哪、与本域的关系，1–3 句>

**English:** <语义对应的英文描述>

## 知识主体

<按该类型的字段逐项填写；单值散文，多条目表格，末列为证据>

## 来源语境

<本来源的语境、条件、例外与覆盖范围>

## 关系

**与<类型>**

- <谓词>：[<对象名>](<相对路径>)。<时间或范围>。[S1，Lxxx]
```

无关系时写「（暂无）」，不写推测。

---

## 7. 证据与状态

每张卡配一张证据表，9 列：

```
evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date
```

| 项 | 规则 |
|---|---|
| `evidence_id` | `evd-<slug>-<NNN>`，全局唯一 |
| `source_id` | 精确等于卡内 `sources[].doc_id` |
| `original_quote` | 原书来源逐字必填；网页按需摘引，不反译 |
| `claim_scope` | `entity_identity_only`／`basic_fact`／`bibliographic_fact`／`source_claim`／`interpretive_claim` |
| `independence_group` | 同书不同章节同组；Wikipedia 与 Wikidata 同组 |
| `accessed_date` | 网页来源必填 |

状态派生：缺证据 → `unverified`；有可回访来源且无独立印证 → `source_backed`；同一陈述有 ≥2 个独立分组支持 → `partially_verified`；完整独立核实 → `externally_verified`（仅人工可写）。整卡取最低值。

---

## 8. 禁止事项

""" + "\n".join(f"{i}. {r}" for i, r in enumerate(metadata["hard_rules"], 1)) + """

---

## 9. 交付前自检

1. 类型是否按判定顺序得出，而不是按「看起来像什么」猜的？
2. 子类是否在受控表内？
3. frontmatter 是否只含元数据字段，没有混入生卒、材料、尺寸、步骤？
4. 每条陈述是否都有证据定位？
5. 是否有「待补」「暂无」「None」「不详」？
6. 是否有指向其他知识元的字段留在内容区？
7. 是否把计划写成已发生、把影响写成结果、把相似写成继承？
8. `evidence_status` 是否仍为 `unverified`，而不是自封已核实？
""")

    return "\n".join(parts).rstrip() + "\n"


# ---------------------------------------------------------------- 05 报告

def render_report(profile, active, disabled, types_doc, metadata, digest) -> str:
    st = stats(active, metadata)
    by_id = {t["id"]: t for t in types_doc["types"]}
    layer_zh = {k: v["zh"] for k, v in types_doc["layers"].items()}

    parts = [doc_header(
        f"域适配报告 · {profile['domain']['name_zh']}",
        "第一步的决策记录：改了什么、为什么改、哪些还没有定。",
        profile, digest,
    )]

    ext = profile["type_policy"]["extensions"]
    ext_txt = "、".join("`" + e["id"] + "`" for e in ext) or "（无）"
    parts.append(f"""
## 一、本次适配做了什么

{md_table(["项", "结果"], [
    ["输入", "3 套源体系（15 类 / 9 类 / 8 类）的契约文本"],
    ["输出", f"{st['types']} 类 · {st['sub_types']} 子类 · {st['content_fields']} 内容字段 · {st['meta_fields']} 元数据字段"],
    ["自动化", "改 `profile/*.json` 或 `catalog/*.json` 后重跑 `python adapt.py`，全部产物重新生成"],
    ["未做", "没有写任何知识元、没有写入任何史实、没有建关系与主题"],
])}

**产物体积**：类型契约、字段契约、机器 schema、完整提示词、紧凑提示词、本报告，共 6 份。

## 二、三套源体系怎么合并

{md_table(["源体系", "类数", "直接采用", "调整", "停用", "新增"],
          [[l["source"], l["count"],
            bullet_list([f"`{x}`" for x in l["adopted"]]),
            bullet_list([f"{a['from']}→{a['to']}" for a in l["adjusted"]]),
            bullet_list([f"`{x}`" for x in l["dropped"]]),
            bullet_list([f"`{x}`" for x in l["added"]])]
           for l in profile["lineage"]])}

三套体系的类数不同，但都不是本域的直接答案：15 类带艺术史负担，9 类把建筑塞进地点，8 类缺档案。本包把类型拆成「核心层 / 域层 / 扩展层」，本域按需启用，不追求与任何一套对齐。

## 三、适配决策

{md_table(["议题", "决定", "理由"],
          [[d["topic"], d["decision"], d["reason"]] for d in profile["decisions"]])}

## 四、停用类型的处置

{md_table(["停用", "中文", "理由", "替代路径"],
          [[f"`{d['id']}`", d["zh"], d["reason"], d["replacement"]] for d in disabled])}

## 五、扩展类型的验证条件

以下类型标为扩展层，本域预置，但需要用真实语料证明其必要性：

{md_table(["类型", "层", "转正条件", "降级路径"],
          [[f"`{e['id']}`", layer_zh[by_id[e['id']]["layer"]],
            f"语料中出现 ≥{profile['validation']['extension_min_instances']} 个可区分实例",
            e["demote"]]
           for e in ext])}

## 六、待你确认的三件事

1. **是否接受 {st['types']} 类**，尤其是扩展层还剩 {ext_txt}。要转正或降级，改 `profile` 的 `type_policy` 后在第四步记一条裁决，重跑即可，其余产物自动同步。
2. **语料以中文著作为主还是英文原著为主**。这决定 `name_en` 与 `term_zh` 的填写优先级，也决定译名争议的处理顺序。
3. **卡片按类型分目录，还是单库平铺**。这不影响本步的类型与字段契约，但会影响第三步的落盘结构与索引脚本。

## 七、本包明确不包含

- 任何知识元卡片、任何史实、任何示例人物或作品；
- 关系谓词表与主题层级（第二步）；
- 证据表与状态派生脚本（第二步）；
- 面向具体语料的抽取规则（等第三步的来源文本）。
""")

    return "\n".join(parts).rstrip() + "\n"


# ---------------------------------------------------------------- 主流程

def render_all(profile: dict, types_doc: dict, metadata: dict) -> dict[str, str]:
    active, disabled, _ = resolve(profile, types_doc)
    roles_doc = load_json(ROOT / "catalog" / "roles.json")
    admission = load_json(ROOT / "catalog" / "admission.json")
    digest = digest_of(profile, types_doc, metadata, roles_doc, admission)
    return {
        "01-type-contract.md": render_type_contract(profile, active, disabled, types_doc, metadata, digest),
        "02-field-contract.md": render_field_contract(profile, active, metadata, digest, roles_doc, admission),
        "03-schema.json": render_schema(profile, active, disabled, metadata, digest, roles_doc),
        "04-portable-prompt.md": render_portable_prompt(profile, active, metadata, digest, compact=False, roles_doc=roles_doc),
        "04b-portable-prompt.compact.md": render_portable_prompt(profile, active, metadata, digest, compact=True, roles_doc=roles_doc),
        "05-adaptation-report.md": render_report(profile, active, disabled, types_doc, metadata, digest),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="My-Agent KDS 域适配器")
    parser.add_argument("--profile", default="design-history", help="profile/ 下的域画像名，不含 .json")
    parser.add_argument("--check", action="store_true", help="只比对不写入；有漂移返回非零")
    args = parser.parse_args()

    profile = load_json(ROOT / "profile" / f"{args.profile}.json")
    types_doc = load_json(ROOT / "catalog" / "types.json")
    metadata = load_json(ROOT / "catalog" / "metadata.json")

    outputs = render_all(profile, types_doc, metadata)

    if args.check:
        drifted = []
        for name, content in outputs.items():
            path = BUILD / name
            if not path.exists() or path.read_text(encoding="utf-8") != content:
                drifted.append(name)
        if drifted:
            print("检测到漂移，以下文件与输入不一致：")
            for name in drifted:
                print(f"  - build/{name}")
            print("请运行 python adapt.py 重新生成。")
            return 1
        print(f"一致性检查通过：{len(outputs)} 个生成物与输入一致。")
        return 0

    BUILD.mkdir(parents=True, exist_ok=True)
    for name, content in outputs.items():
        (BUILD / name).write_text(content, encoding="utf-8", newline="\n")

    active, _, _ = resolve(profile, types_doc)
    st = stats(active, metadata)
    print(f"已生成 {len(outputs)} 个文件 → {BUILD}")
    print(f"域：{profile['domain']['name_zh']}｜类型 {st['types']}｜子类 {st['sub_types']}"
          f"｜内容字段 {st['content_fields']}｜元数据 {st['meta_fields']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
