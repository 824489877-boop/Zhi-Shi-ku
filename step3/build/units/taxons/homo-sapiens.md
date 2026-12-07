---
title: 智人（Homo sapiens）
name_en: Homo sapiens
type: taxon
sub_type: species
role: subject
sources:
  - citation: 来源文件 MinerU_markdown_202611270003853_b9f34771.md，第1章 史前时代（书名与出版信息未载）
    location: §简介 ¶6；§最早的工具 ¶7–9；§石器时代的迁徙 ¶1
    doc_id: ch01
created: 2026-11-27
updated: 2026-11-27
aliases: [现代人]
status: active
evidence_status: source_backed
confidence: low
consensus: tentative
source_count: 1
process_ref: null
last_verified: null
review_due: null
disambiguation: null
links: []
location: null
tags: [史前, 人科, 分类单元]
conflicts: []
change_log:
  - date: 2026-11-27
    note: 依据第1章 §简介 ¶6、§最早的工具 ¶7–9 与 §石器时代的迁徙 ¶1 建卡；name_en 取通行学名，源内未出现该括注，故知识主体不设 taxon_name_original 行
---

## 描述

**中文：** 由人类祖先经石器时代诸阶段进化而来的物种，起源于约 20 万年前，学会创造和制作工具，制造了奥瑞纳与细石器工具、项链与象牙珠，并自非洲扩散至世界各地。

**English:** The species into which human ancestors evolved over the stages of the Stone Age, originating about 200,000 years ago; it learned to make tools, produced Aurignacian and microlithic implements as well as necklaces and ivory beads, and spread from Africa across the world.

## 知识主体

**名称**

| 字段 | 值 | 证据 |
|---|---|---|
| `taxon_name_zh` | 智人 | S1 §简介 ¶6 |

**基本信息**

| 字段 | 值 | 证据 |
|---|---|---|
| `existence_range` | 起源于约 20 万年前；与穴居人共存 10 余万年，至约 3 万年前穴居人消失 | S1 §最早的工具 ¶7 |

**分布与形态**

| 字段 | 值 | 证据 |
|---|---|---|
| `geographic_range` | 起源非洲，后移民至世界各地，未与当地早期物种发生基因混合 | S1 §石器时代的迁徙 ¶1 |

**行为与技术证据**

| 字段 | 值 | 证据 |
|---|---|---|
| `behavior_evidence` | 学会创造和制作工具；制造 Mode 4 与 Mode 5 工具、项链、手镯与象牙珠；工具所表现的自我意识水平被用来区分其与早期物种及亚种群 | S1 §简介 ¶6；§最早的工具 ¶8–9 |

**对象边界**

| 字段 | 值 | 证据 |
|---|---|---|
| `boundary_note` | 本卡是物种，不含穴居人（另建 taxon 卡）；「现代人」是同一对象的同义表述，不另建卡；「人类祖先」在源内另指更早物种，不作别名 | S1 §最早的工具 ¶7 |

## 来源语境

源内对智人的叙述分散在三节：¶6 讲进化与工具，¶7 讲与穴居人的年代关系，¶8–9 讲 Mode 4／Mode 5，迁徙节 ¶1 讲「走出非洲」的 DNA 证据。原文用「现代人的祖先智人」「智人是从非洲移民出来到世界各地居住的物种」两种说法，本卡按物种建卡，不区分「早期现代人」这一层。

## 关系

**与分类单元**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `contains` | 穴居人（`taxons/homo-neanderthalensis.md`） | 穴居人是现代人或智人的一个亚种群（源内措辞；按域内层属关系处理，不作生物分类断言）（反向补边） [S1 §最早的工具 ¶7] |
| `creator_of` | 图1.03 奥瑞纳 Mode 4 长火石刀（`works/ch01-fig03-bce37000.md`） | 在那段时期迁徙到欧洲的智人制造了这些工具（反向补边） [S1 §最早的工具 ¶8] |
| `successor_of` | 能人（`taxons/homo-habilis.md`） | 经过石器时代的数个阶段，人类祖先逐渐进化成智人 [S1 §简介 ¶6] |

**与术语**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `creator_of` | 奥瑞纳（`terms/aurignacian.md`） | 迁徙到欧洲的智人制造了 Mode 4 奥瑞纳工具 [S1 §最早的工具 ¶8] |

## 验证状态

单源（S1 §简介 ¶6；§最早的工具 ¶7–9；§石器时代的迁徙 ¶1），`evidence_status` 为 `source_backed`，`confidence` 为 `low`：源内未出现 `Homo sapiens` 这一学名，`taxon_name_original` 无据可录，按缺口规则计一处软缺口。

未解决：学名、体质形态、阶元（是否含亚种）三项源内均未给；与穴居人共存的起止只有「10 余万年」「约 3 万年前」两个粗粒度数字。

## 参考文献

- 来源文件 `MinerU_markdown_202611270003853_b9f34771.md`，第1章 史前时代，「简介」第 6 段、「最早的工具」第 7–9 段、「石器时代的迁徙」第 1 段。
