---
title: 丹尼尔·威尔逊（Daniel Wilson）
name_en: Daniel Wilson
type: person
sub_type: scholar
role: actor
sources:
  - citation: 来源文件 MinerU_markdown_202611270003853_b9f34771.md，第1章 史前时代（书名与出版信息未载）
    location: §最早的工具 ¶10
    doc_id: ch01
created: 2026-11-27
updated: 2026-11-27
aliases: [威尔逊]
status: active
evidence_status: source_backed
confidence: low
consensus: tentative
source_count: 1
process_ref: null
last_verified: null
review_due: null
disambiguation: 本卡是考古学家丹尼尔·威尔逊个人，不是三时代体系，也不是他 1851 年的那本专著（源内无题名，未建 publication 卡）
links: []
location: null
tags: [史前, 考古学家, 史前一词]
conflicts: []
change_log:
  - date: 2026-11-27
    note: 依据第1章 §最早的工具 ¶10 建卡；国籍一项源内以「在苏格兰」引出、随即又说他在丹麦国家博物馆，两处并列，故留空不判；专著因无题名与出版信息未建卡
---

## 描述

**中文：** 考古学家，以三时代系统为依据，在丹麦国家博物馆模仿托姆森的古器排列方式，并于 1851 年发表专著，向以英语为母语的公众介绍「史前」一词。

**English:** An archaeologist who, following the three-age system, imitated Thomsen's arrangement of antiquities at the National Museum of Denmark and in 1851 published a monograph introducing the word "prehistoric" to an English-speaking public.

## 知识主体

**姓名**

| 字段 | 值 | 证据 |
|---|---|---|
| `name_original` | Daniel Wilson | S1 §最早的工具 ¶10 |

**基本信息**

| 字段 | 值 | 证据 |
|---|---|---|
| `birth_death` | 1816—1892 年 | S1 §最早的工具 ¶10 |
| `active_period` | 19 世纪中叶 | S1 §最早的工具 ¶10 |

**身份**

| 字段 | 值 | 证据 |
|---|---|---|
| `occupation` | 考古学家 | S1 §最早的工具 ¶10 |
| `expertise` | 考古学 | S1 §最早的工具 ¶10 |

**贡献**

| 字段 | 值 | 证据 |
|---|---|---|
| `contribution_scope` | 以三时代系统为依据，在丹麦国家博物馆模仿托姆森的古器排列方式；1851 年发表专著，向以母语为英语的大众介绍「史前」一词 | S1 §最早的工具 ¶10 |
| `major_contributions` | 于 1851 年发表一本专著，在其中向以母语为英语的大众介绍「史前」一词 | S1 §最早的工具 ¶10 |

**对象边界**

| 字段 | 值 | 证据 |
|---|---|---|
| `boundary_note` | 本卡是威尔逊个人：三时代体系另建 concept 卡，「史前」一词属术语层，均不并入本卡；那本专著源内只给发表年份与用途，无题名、出版者与页码，故不建 publication 卡，也不据年份去补书名；源内先以「在苏格兰」引出他，随即写他在丹麦国家博物馆模仿托姆森，两处并列的矛盾照录，本卡不据此判其国籍，也不替原文调和 | S1 §最早的工具 ¶10 |

## 来源语境

¶10 的后半段是本卡的全部依据，一句之内给了四件事：职业（考古学家）、生卒（1816—1892 年）、两件行为（以三时代系统为依据在丹麦国家博物馆模仿托姆森的古器排列方式；1851 年发表专著，向英语读者介绍「史前」一词）。

这一句有两处需要留在明面上：

1. **地点的并列。** 句子以「在苏格兰」起头，落点却在「在丹麦国家博物馆」。按字面读，两个地点分属两个分句的状语，源内没有解释二者关系（是出生地、任职地，还是转述时的跳脱）。本卡的 `nationality` 因此留空——写「苏格兰」是替原文择一，写「丹麦」更是无据。
2. **专著的单薄。** 源内只有年份与用途，没有题名。1851 年这个数字因此只进 `active_period` 与贡献字段，不用于建 publication 卡；若他章给出书名，再按 `publication/monograph` 补建。

## 关系

**与机构**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `associated_institution` | 丹麦国家博物馆（`institutions/national-museum-of-denmark.md`） | 威尔逊在丹麦国家博物馆模仿了托姆森的古器排列方式 [S1 §最早的工具 ¶10] |

## 验证状态

单源（S1 §最早的工具 ¶10），`evidence_status` 为 `source_backed`，`confidence` 为 `low`：国籍一项必填字段无据可录，计一处软缺口。出生地、学历与训练、奖项与荣誉同缺，但按契约属条件／可选字段，不计缺口。

未解决：国籍与出生地（「在苏格兰」与「在丹麦国家博物馆」的并列未解）；学历与师承；那本专著的题名、出版者与内容；他与托姆森之间是私淑、通信还是当面交流（源内只说「模仿」）。

另有一处**关系层缺口**，不属本卡字段：源内明说威尔逊「以三时代系统为依据」，但受控谓词表里没有表达「采用／依据某套分类体系」的一对（`uses_concept`／`used_by` 之类）。本卡不为凑边而改用 `influenced_by` 或 `part_of`，这条关系记在这里，并列入本批的契约缺口清单。

## 参考文献

- 来源文件 `MinerU_markdown_202611270003853_b9f34771.md`，第1章 史前时代，「最早的工具」第 10 段。
