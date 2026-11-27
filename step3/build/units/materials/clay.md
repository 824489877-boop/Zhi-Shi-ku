---
title: 黏土（clay）
name_en: clay
type: material
sub_type: ceramic
role: subject
sources:
  - citation: 来源文件 MinerU_markdown_202611270003853_b9f34771.md，第1章 史前时代（书名与出版信息未载）
    location: §最早的工具 ¶15
    doc_id: ch01
created: 2026-11-27
updated: 2026-11-27
aliases: [泥土, 陶土]
status: active
evidence_status: source_backed
confidence: low
consensus: tentative
source_count: 1
process_ref: null
last_verified: null
review_due: null
disambiguation: 本卡是材料，不是陶罐这一器物（另建 work 卡），也不是制陶工艺
links: []
location: null
tags: [史前, 材料, 陶器, 新石器]
conflicts: []
change_log:
  - date: 2026-11-27
    note: 依据第1章 §最早的工具 ¶15 建卡；源内未给成分与产地，只给成器与装饰两项表现
---

## 描述

**中文：** 制陶所用的材料。源内只在一处直接评价它：绳文陶罐的器皿设计生成了一种物的恒定形态，这是对黏土这一材料的成功运用。在此之前，陶罐的用途已在找到泥土制造技术之前就被构想好了。

**English:** The material of which pottery is made. The chapter evaluates it in a single line: the vessel design of Jomon pots produced a constant form, and this was a successful use of clay as a material — a use conceived before the technique of working earth had been found.

## 知识主体

**名称**

| 字段 | 值 | 证据 |
|---|---|---|
| `material_name_zh` | 黏土（源内另作「泥土」） | S1 §最早的工具 ¶15 |

**成分与性能**

| 字段 | 值 | 证据 |
|---|---|---|
| `properties` | 可塑成器，成形后能保持恒定的形态（罐的基本形式自发明以来始终直立而少有改变）；表面可用绳子按压形成图案 | S1 §最早的工具 ¶15 |

**分期与应用**

| 字段 | 值 | 证据 |
|---|---|---|
| `development_period` | 陶器史与中国南部湖南 18000 年前的陶片相连，与中石器时代和新石器时代紧密相关；新石器时代陶器几乎普遍 | S1 §最早的工具 ¶15 |
| `applications` | 制陶，主要用来做饭和贮存东西 | S1 §最早的工具 ¶15 |

**意义与评价**

| 字段 | 值 | 证据 |
|---|---|---|
| `significance` | 对黏土的成功运用使器皿获得了恒定形态，这一形态自发明以来数世纪未变，陶罐因此可能仍是广泛应用的最古老的人工制品之一；源内据此把绳文陶罐判为早期工艺而非工具制造 | S1 §最早的工具 ¶15 |

**对象边界**

| 字段 | 值 | 证据 |
|---|---|---|
| `boundary_note` | 本卡是材料，不是器物（陶罐另建 work 卡，图1.05 陶制炊具另建 work 卡），也不是制陶这一工艺（procedure 待建）。「泥土制造技术」在原句里指制陶技术，不单指材料本身，故本卡不把技术内容并入 | S1 §最早的工具 ¶15 |

## 来源语境

¶15 的主线是陶器史而非材料学：先给两个年代坐标（湖南 18000 年前的陶片、绳文约公元前 12000 至前 300 年的样本），再讲陶罐在设计上的突破（不是行动的延伸而是装盛器皿，用途先于技术被构想），最后落到「对黏土这一材料的成功运用」。因此源内关于黏土本身的陈述只有一条正面评价与几条可由器物反推的性能，没有成分、产地、烧成温度或可塑性来源。本卡不补这些。

**一处措辞需要留意**：原句是「其用途在找到泥土制造技术前就已经构想好了」。这句话把「用途」放在「技术」之前，是设计史式的论断，不是材料史陈述；本卡只把它用作 `properties` 中「可塑成器」的语境，不据此推断黏土在更早时期已被使用。

## 关系

**与作品**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `source_of` | 陶罐（`works/pot-bce12000.md`） | 该器皿设计生成了一种物的恒定形态，这是对黏土这一材料的成功运用 [S1 §最早的工具 ¶15] |

**与技术**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `uses_procedure` | 制陶（`procedures/pottery.md`，待建） | 在这个时期陶器也几乎是很普遍的，而各个文化的技艺、材料和装饰都各有不同 [S1 §最早的工具 ¶15] |

## 验证状态

单源（S1 §最早的工具 ¶15），`evidence_status` 为 `source_backed`，`confidence` 为 `low`：`material_name_original` 与 `composition` 两项为必填字段而源内无原文名与成分陈述，`constraints` 源内亦无，三项均未录入，计三处缺口；`supply_economics` 为条件字段，源内无。

未解决：原文名、化学成分、产地、可塑性来源、烧成条件、原料限制六项源内均无；`properties` 是由「恒定形态」「绳压图案」两处器物陈述反推，非原文的材料性能描述，本卡已在值中保留这一层。

## 参考文献

- 来源文件 `MinerU_markdown_202611270003853_b9f34771.md`，第1章 史前时代，「最早的工具」第 15 段。
