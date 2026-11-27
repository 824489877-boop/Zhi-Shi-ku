---
title: 绿岩（greenstone）
name_en: greenstone
type: material
sub_type: stone
role: subject
sources:
  - citation: 来源文件 MinerU_markdown_202611270003853_b9f34771.md，第1章 史前时代（书名与出版信息未载）
    location: §最早的工具 ¶13；图1.04 图注
    doc_id: ch01
created: 2026-11-27
updated: 2026-11-27
aliases: [绿岩]
status: active
evidence_status: source_backed
confidence: low
consensus: tentative
source_count: 1
process_ref: null
last_verified: null
review_due: null
disambiguation: 本卡是石料，不是产地（英国湖区、兰代尔派克工场另建 place 卡）
links: []
location: null
tags: [史前, 材料, 石料, 新石器, 磨制石器]
conflicts: []
change_log:
  - date: 2026-11-27
    note: 依据第1章 §最早的工具 ¶13 与图1.04 图注建卡；源内只给加工特性与一处产地，未给成分
---

## 描述

**中文：** 一种不适合做片刀的石料。新石器时代，工具制造者开始对玄武岩和绿岩这类石头进行打磨和抛光；英国湖区的绿岩为兰代尔斧子的制造提供原材料，图1.04 的绿岩斧即其成品。

**English:** A stone unsuited to flake blades. In the Neolithic, toolmakers began to grind and polish stones of this kind, including basalt and greenstone; greenstone from the English Lake District supplied the raw material for Langdale axes, of which the axe in figure 1.04 is a product.

## 知识主体

**名称**

| 字段 | 值 | 证据 |
|---|---|---|
| `material_name_zh` | 绿岩 | S1 §最早的工具 ¶13 |

**成分与性能**

| 字段 | 值 | 证据 |
|---|---|---|
| `properties` | 不适合做片刀，故不走打片路线，而用打磨和抛光成形 | S1 §最早的工具 ¶13 |

**分期与应用**

| 字段 | 值 | 证据 |
|---|---|---|
| `development_period` | 新石器时代开始被大规模磨制使用；图1.04 的绿岩斧属新石器时代，公元前 3500 至公元前 2100 年 | S1 §最早的工具 ¶13；图1.04 图注 |
| `applications` | 制造兰代尔斧子；与玄武岩同类，用于抛光斧头和扁斧 | S1 §最早的工具 ¶13；图1.04 图注 |

**约束与代价**

| 字段 | 值 | 证据 |
|---|---|---|
| `constraints` | 不宜打片，只能用打磨与抛光加工；产地有限，源内只举出英国湖区一处 | S1 §最早的工具 ¶13 |

**意义与评价**

| 字段 | 值 | 证据 |
|---|---|---|
| `significance` | 是「不适合做片刀的石料」被重新纳入工艺的例证：石料性能决定了加工路线从打片转向磨制，并因此形成湖区硬石开采与斧头工场这一条生产链 | S1 §最早的工具 ¶13；图1.04 图注 |

**对象边界**

| 字段 | 值 | 证据 |
|---|---|---|
| `boundary_note` | 本卡是石料，不是产地（英国湖区与兰代尔派克工场各建 place 卡），也不是由其制成的器物（图1.04 绿岩斧另建 work 卡）。玄武岩在源内与绿岩并提，但未展开，故不另建卡，只在此记其同类关系 | S1 §最早的工具 ¶13 |

## 来源语境

¶13 的论证结构是「性能→路线→产地→器物」：先说新石器时代工具制造者开始对「不适合做片刀的石头」打磨抛光，再说英国湖区绿岩为兰代尔斧子提供原料，最后说湖区是提取硬石生产抛光斧头与扁斧的诸多地区之一。绿岩在这一串里承担的是「性能决定的材料」这一角色，因此源内给它的全部信息就是三条：不宜打片、宜磨制、产地之一是湖区。成分、颜色、硬度、产地数量都没有。

图1.04 图注补了两个具体值：工场名（兰代尔派克）与年代（公元前 3500—2100 年）。这两个值属于器物与工场，本卡只在 `development_period` 与 `applications` 里作为应用实例引用，不把它们当作绿岩本身的年代——一种石料没有「年代」。

## 关系

**与地点**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `derived_from` | 英国湖区（`places/english-lake-district.md`） | 在英国湖区，绿岩为兰代尔斧子制造提供原材料 [S1 §最早的工具 ¶13] |

**与技术**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `uses_procedure` | 石器的打磨与抛光（`procedures/grinding-polishing.md`，待建） | 工具制造者开始对玄武岩和绿岩等不适合做片刀的石头进行打磨和抛光 [S1 §最早的工具 ¶13] |

**与作品**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `source_of` | 图1.04 绿岩斧（`works/ch01-fig04-bce3500.md`） | 绿岩斧，兰代尔派克（Langdale Pike）斧头工场产品 [S1 图1.04 图注] |

## 验证状态

单源（S1 §最早的工具 ¶13；图1.04 图注），`evidence_status` 为 `source_backed`，`confidence` 为 `low`：`material_name_original` 与 `composition` 两项为必填字段而源内无原文名与成分陈述，均未录入，计两处缺口；`supply_economics` 为条件字段，源内无。

未解决：原文名、矿物成分、颜色与硬度、除湖区外的其他产地四项源内均无；`constraints` 中「产地有限」一句只是「源内只举出一处」的转写，不等于世上只有一处，已按此措辞保留。

## 参考文献

- 来源文件 `MinerU_markdown_202611270003853_b9f34771.md`，第1章 史前时代，「最早的工具」第 13 段；图1.04 图注。
