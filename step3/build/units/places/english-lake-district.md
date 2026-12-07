---
title: 英国湖区（English Lake District）
name_en: Lake District
type: place
sub_type: region
role: subject
sources:
  - citation: 来源文件 MinerU_markdown_202611270003853_b9f34771.md，第1章 史前时代（书名与出版信息未载）
    location: §最早的工具 ¶13；图1.04 图注
    doc_id: ch01
created: 2026-11-27
updated: 2026-11-27
aliases: [湖区]
status: active
evidence_status: source_backed
confidence: low
consensus: tentative
source_count: 1
process_ref: null
last_verified: null
review_due: null
disambiguation: 本卡是英国的区域，不是其境内的兰代尔派克斧头工场
links: []
location: null
tags: [史前, 新石器, 英国, 区域, 硬石开采]
conflicts: []
change_log:
  - date: 2026-11-27
    note: 依据第1章 §最早的工具 ¶13 与图1.04 图注建卡；与兰代尔派克工场分建两卡（区域／生产点）
---

## 描述

**中文：** 英国的一处区域，新石器时代是提取硬石以生产抛光斧头和扁斧的诸多地区之一。区内的绿岩为兰代尔斧子制造提供原材料。

**English:** A region of Britain that in the Neolithic was one of several areas where hard stone was extracted to make polished axes and adzes; greenstone from within it supplied the raw material for Langdale axes.

## 知识主体

**名称**

| 字段 | 值 | 证据 |
|---|---|---|
| `modern_name` | 英国湖区 | S1 §最早的工具 ¶13 |

**基本信息**

| 字段 | 值 | 证据 |
|---|---|---|
| `administrative_context` | 英国 | S1 §最早的工具 ¶13 |

**历史角色**

| 字段 | 值 | 证据 |
|---|---|---|
| `period_role` | 新石器时代，是提取硬石来生产抛光斧头和扁斧的诸多地区之一；区内绿岩为兰代尔斧子制造提供原材料 | S1 §最早的工具 ¶13 |

**与设计史的关系**

| 字段 | 值 | 证据 |
|---|---|---|
| `relation_to_design` | 作为硬石原料的产地进入器物生产链：绿岩自此处输出，成为兰代尔斧子的原料，图1.04 的绿岩斧即该链条的成品一端 | S1 §最早的工具 ¶13；图1.04 图注 |

**对象边界**

| 字段 | 值 | 证据 |
|---|---|---|
| `boundary_note` | 本卡是区域级空间单元，不是其境内的生产点（兰代尔派克斧头工场另建 place 卡）；也不是绿岩这一材料（另建 material 卡）。区域给的是「诸多地区之一」这一层，工场给的是具体产出 | S1 §最早的工具 ¶13 |

## 来源语境

¶13 讲新石器时代的石器工艺，湖区在其中只是一个状语：「在英国湖区，绿岩为兰代尔斧子制造提供原材料，因为湖区是提取硬石来生产抛光斧头和扁斧的诸多地区之一」。这一句同时给了三件事——地点、原料、功能定位，但没有给范围、地貌、开采方式或产量。原文把它与「中欧」「早期东南亚」并列在扁斧的分布叙述里，说明它在段中承担的职责是「硬石从哪儿来」，不是「这是一处什么样的地方」。

## 关系

**与材料**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `source_of` | 绿岩（`materials/greenstone.md`） | 在英国湖区，绿岩为兰代尔斧子制造提供原材料 [S1 §最早的工具 ¶13] |

**与地点**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `location_of` | 图1.04 绿岩斧（`works/ch01-fig04-bce3500.md`） | 在英国湖区，绿岩为兰代尔斧子制造提供原材料（反向补边） [S1 §最早的工具 ¶13] |
| `contains` | 兰代尔派克斧头工场（`places/langdale-pike-axe-factory.md`） | 绿岩斧，兰代尔派克斧头工场产品 [S1 图1.04 图注；§最早的工具 ¶13] |

**与技术**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `location_of` | 石器的打磨与抛光（`procedures/grinding-polishing.md`，待建） | 湖区是提取硬石来生产抛光斧头和扁斧的诸多地区之一 [S1 §最早的工具 ¶13] |

## 验证状态

单源（S1 §最早的工具 ¶13；图1.04 图注），`evidence_status` 为 `source_backed`，`confidence` 为 `low`：`spatial_scope` 为必填字段而源内无范围陈述，未录入，计一处缺口；`coordinates` 与 `historical_names` 为条件字段，源内亦无。

未解决：区域范围、开采方式、开采时段与产量四项源内均无；「诸多地区之一」未列出其余地区，本卡不补。

## 参考文献

- 来源文件 `MinerU_markdown_202611270003853_b9f34771.md`，第1章 史前时代，「最早的工具」第 13 段；图1.04 图注。
