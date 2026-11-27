---
title: 拉斯科洞窟（Lascaux）
name_en: Lascaux
type: place
sub_type: site
role: subject
sources:
  - citation: 来源文件 MinerU_markdown_202611270003853_b9f34771.md，第1章 史前时代（书名与出版信息未载）
    location: §洞穴和岩石绘画 ¶2；§文献综述 ¶1
    doc_id: ch01
created: 2026-11-27
updated: 2026-11-27
aliases: [拉斯科]
status: active
evidence_status: source_backed
confidence: low
consensus: tentative
source_count: 1
process_ref: null
last_verified: null
review_due: null
disambiguation: 本卡是洞窟这一空间实体，不是洞内壁画（另建 work/rock_art 卡）
links: []
location: null
tags: [史前, 旧石器, 法国, 洞窟, 岩画]
conflicts: []
change_log:
  - date: 2026-11-27
    note: 依据第1章 §洞穴和岩石绘画 ¶2 与 §文献综述 ¶1 建卡；洞窟本体与被绘制的壁画分建两卡
---

## 描述

**中文：** 法国西南部的一处洞窟，与佩什摩尔、哥姆洞穴以及西班牙北部的阿尔塔米拉、卡斯蒂约并列，是受到最多关注的首批岩画发现地之一。洞内壁画属旧石器时代晚期，约公元前 40000 至公元前 10000 年。

**English:** A cave in southwest France which, together with Pech Merle, Font-de-Gaume and, in northern Spain, Altamira and El Castillo, is among the first rock-art sites to have drawn the most attention; its paintings belong to the Upper Paleolithic, roughly 40,000–10,000 BCE.

## 知识主体

**名称**

| 字段 | 值 | 证据 |
|---|---|---|
| `modern_name` | 拉斯科（Lascaux），位于法国西南部 | S1 §洞穴和岩石绘画 ¶2 |

**基本信息**

| 字段 | 值 | 证据 |
|---|---|---|
| `administrative_context` | 法国西南部 | S1 §洞穴和岩石绘画 ¶2 |

**历史角色**

| 字段 | 值 | 证据 |
|---|---|---|
| `period_role` | 洞内壁画属旧石器时代晚期，约公元前 40000 至公元前 10000 年，远早于新石器时代定居文化的开始；是源内所列获得最多关注的首批岩画地点之一 | S1 §洞穴和岩石绘画 ¶2 |

**与设计史的关系**

| 字段 | 值 | 证据 |
|---|---|---|
| `relation_to_design` | 洞窟本身不是被设计的造物，进入设计史的是洞内壁画：源内把它与阿尔塔米拉并举，作为旧石器洞穴壁画的代表，也是讨论图像起源与「看图说话」形式时的参照点 | S1 §洞穴和岩石绘画 ¶2；§文献综述 ¶1 |

**对象边界**

| 字段 | 值 | 证据 |
|---|---|---|
| `boundary_note` | 本卡是洞窟这一空间实体，不是洞内壁画（壁画另建 work/rock_art 卡）；也不与阿尔塔米拉合并——源内只说两者同类，未说同一处 | S1 §洞穴和岩石绘画 ¶2；§文献综述 ¶1 |

## 来源语境

拉斯科在两节里各出现一次，作用不同。§洞穴和岩石绘画 ¶2 把它放进「首批被发现、获得最多关注」的名单：先提瓦隆蓬达尔克，再列举佩什摩尔、拉斯科、哥姆洞穴与西班牙的阿尔塔米拉、卡斯蒂约，随后统一给出这批地点的年代与归属。§文献综述 ¶1 则是在讲撒哈拉阿杰尔高原时回指一句「与拉斯科洞窟壁画和阿尔塔米拉壁画一样，这些图画描绘了人类和动物」，用类比说明阿杰尔高原的题材。

需要注明的是，§文献综述 ¶1 这一段在来源文件中被 OCR 接错：它开头是另一段（洞穴绘画节末段）的残句「以便证实石器时代、青铜时代和铁器时代的 据富有想象力的形式组合而来」，中间才转入撒哈拉。所以 ¶1 里关于拉斯科的那句，语境是阿杰尔高原而非拉斯科本身，本卡只取它作为「同类并举」的旁证，不据此给拉斯科添加题材描述。洞窟的位置、发现经过与壁画内容，源内均未展开。

## 关系

**与作品**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `location_of` | 洞穴壁画（`works/cave-painting-bce40000.md`） | 学者们将它们的起源归于旧石器时代晚期；更准确地说要追溯到大约公元前40000年到公元前10000年 [S1 §洞穴和岩石绘画 ¶2] |
| `associated_work` | 阿杰尔高原岩画（`works/tassili-rock-art-bce2500.md`） | 与拉斯科洞窟壁画和阿尔塔米拉壁画一样，这些图画描绘了人类和动物 [S1 §文献综述 ¶1] |

## 验证状态

单源（S1 §洞穴和岩石绘画 ¶2；§文献综述 ¶1），`evidence_status` 为 `source_backed`，`confidence` 为 `low`：`spatial_scope` 为必填字段而源内无范围陈述，未录入，计一处缺口；`coordinates` 与 `historical_names` 为条件字段，源内亦无。

未解决：洞窟的规模、发现年份与发现者、壁画的具体数量与题材分布四项源内均无；`associated_work` 一条只是题材类比，不是同一性判断，已按此措辞登记。

## 参考文献

- 来源文件 `MinerU_markdown_202611270003853_b9f34771.md`，第1章 史前时代，「洞穴和岩石绘画」第 2 段；「文献综述」第 1 段。
