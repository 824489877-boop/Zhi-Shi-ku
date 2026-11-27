# 第三批 8 张卡（第1章 史前时代 · 地点／材料／工序）

按 `51b-catalog.json` 的 `to_build` 建卡：place 5（奥杜韦峡谷、英国湖区、兰代尔派克工场、拉斯科、阿纳姆地）+ material 2（黏土、绿岩）+ procedure 1（勒瓦卢瓦技术）。
每张走完四步：卡片 → 9 列证据表 → 状态派生 → 机械门禁（G1–G13｜E1–E12｜S1–S6），错误 0、提示 0。

| # | 对象 | 卡 id | 类型/子类 | 陈述 | 证据 | evidence_status | confidence |
|---|---|---|---|---|---|---|---|
| 1 | 奥杜韦峡谷 | `olduvai-gorge` | place/site | 5 | 5 | `source_backed` | `low` |
| 2 | 英国湖区 | `english-lake-district` | place/region | 5 | 5 | `source_backed` | `low` |
| 3 | 兰代尔派克斧头工场 | `langdale-pike-axe-factory` | place/site | 5 | 5 | `source_backed` | `low` |
| 4 | 拉斯科洞窟 | `lascaux` | place/site | 5 | 5 | `source_backed` | `low` |
| 5 | 阿纳姆地 | `arnhem-land` | place/region | 5 | 5 | `source_backed` | `low` |
| 6 | 黏土 | `clay` | material/ceramic | 6 | 6 | `source_backed` | `low` |
| 7 | 绿岩 | `greenstone` | material/stone | 7 | 7 | `source_backed` | `low` |
| 8 | 勒瓦卢瓦技术（Levallois） | `levallois` | procedure/craft_technique | 9 | 9 | `source_backed` | `low` |

配对的跨卡关系：湖区 `source_of` 绿岩 ↔ 绿岩 `derived_from` 湖区；湖区 `contains` 工场 ↔ 工场 `part_of` 湖区；工场 `production_site_of` 图1.04 ↔ 图1.04 `produced_at` 工场；峡谷 `name_source_of` 奥杜韦文化 ↔ 奥杜韦文化 `named_after` 峡谷；勒瓦卢瓦 `procedure_used_by` 莫斯特／穴居人 ↔ 两者 `uses_procedure`。

三类卡的必填字段里都有源内确实没有的项（place 的 `spatial_scope`、material 的 `material_name_original`／`composition`、procedure 的 `tools_equipment`／`constraints`），一律**留空不录**，只降 `confidence`；写「未载」会变成有值无据的 hard gap，把整卡压到 `unverified`——已实测：`olduvai-gorge` 加一行 `spatial_scope: 未载` 后，`S1` 立刻把整卡从 `source_backed` 打成 `unverified`。

`arnhem-land` 的关系节为空，是已知空缺（区内岩画源内无一处被单独命名），不是漏写。

逐字段的账在 `step6/build/62-status-report.md`，9 列证据表在 `step6/build/evidence/{places,materials,procedures}/`。

<!-- ===== 文件：step3/build/units/places/olduvai-gorge.md　ku_id：units/places/olduvai-gorge ===== -->
---
title: 奥杜韦峡谷（Olduvai Gorge）
name_en: Olduvai Gorge
type: place
sub_type: site
role: subject
sources:
  - citation: 来源文件 MinerU_markdown_202611270003853_b9f34771.md，第1章 史前时代（书名与出版信息未载）
    location: §最早的工具 ¶2；¶3
    doc_id: ch01
created: 2026-11-27
updated: 2026-11-27
aliases: [奥杜韦]
status: active
evidence_status: source_backed
confidence: low
consensus: tentative
source_count: 1
process_ref: null
last_verified: null
review_due: null
disambiguation: 本卡是坦桑尼亚的峡谷遗址，不是「奥杜韦文化」这一石器工业名
links: []
location: null
tags: [史前, 东非, 遗址, 考古学]
conflicts: []
change_log:
  - date: 2026-11-27
    note: 依据第1章 §最早的工具 ¶2 建卡；源内只给国别与得名、首次发现两项陈述，范围与坐标未给
---

## 描述

**中文：** 坦桑尼亚境内的一处峡谷，奥杜韦文化因之得名。20 世纪 30 年代，考古学家路易斯·利基在此发现第一批奥杜韦类型的工具，这批样品至今仍是现存最早可辨识的工具。

**English:** A gorge in Tanzania from which the Oldowan industry takes its name. In the 1930s the archaeologist Louis Leakey found there the first tools of this type, samples still regarded as the earliest identifiable tools in existence.

## 知识主体

**名称**

| 字段 | 值 | 证据 |
|---|---|---|
| `modern_name` | 奥杜韦峡谷，位于坦桑尼亚 | S1 §最早的工具 ¶2 |

**基本信息**

| 字段 | 值 | 证据 |
|---|---|---|
| `administrative_context` | 坦桑尼亚 | S1 §最早的工具 ¶2 |

**历史角色**

| 字段 | 值 | 证据 |
|---|---|---|
| `period_role` | 20 世纪 30 年代，路易斯·利基在此发现第一批奥杜韦类型的工具；奥杜韦文化由此得名，源内称这批样品是现存最早可辨识的工具 | S1 §最早的工具 ¶2；¶3 |

**与设计史的关系**

| 字段 | 值 | 证据 |
|---|---|---|
| `relation_to_design` | 既是奥杜韦文化的命名锚点，又是该文化工具的首次发现地；本章的工具史叙述由此处起步，后续阿舍利、莫斯特诸型的叙述都以它为时间与命名的参照 | S1 §最早的工具 ¶2；¶3 |

**对象边界**

| 字段 | 值 | 证据 |
|---|---|---|
| `boundary_note` | 本卡是峡谷这一遗址，不是「奥杜韦文化」（另建 term 卡）；也不是发现者路易斯·利基（另建 person 卡）。发现这一事件写在 `period_role`，不另建 event 卡 | S1 §最早的工具 ¶2 |

## 来源语境

¶2 的叙述目的不是介绍这处峡谷，而是给奥杜韦文化一个得名与发现的双重锚点：先说「被考古学家称为奥杜韦文化」，再说「得名于坦桑尼亚的奥杜韦峡谷」，最后说利基在 30 年代发现第一批样品。因此源内关于此地的全部陈述只有三项——国别、得名、首次发现，没有地貌、地层、面积或发掘史。¶3 另有一句把它放进传播叙述：奥杜韦文化在东非繁盛之后传到南非，南亚、西南亚与欧洲多地也发现同类工具。本卡不据此扩展为「东非起源中心」一类判断。

## 关系

**与术语**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `name_source_of` | 奥杜韦文化（`terms/oldowan.md`） | 该文化得名于坦桑尼亚的奥杜韦峡谷 [S1 §最早的工具 ¶2] |

**与人物**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `excavation_site_of` | 路易斯·利基（`persons/leakey.md`） | 在那里，考古学家路易斯·利基于20世纪30年代发现第一批这种类型的工具 [S1 §最早的工具 ¶2] |

## 验证状态

单源（S1 §最早的工具 ¶2；¶3），`evidence_status` 为 `source_backed`，`confidence` 为 `low`：`spatial_scope` 为必填字段而源内无范围陈述，未录入，计一处缺口；`historical_names` 与 `coordinates` 为条件字段，源内亦无。

未解决：峡谷的范围、坐标、地层序列与发掘经过四项源内均无；「20 世纪 30 年代」只到十年，未给具体年份。

## 参考文献

- 来源文件 `MinerU_markdown_202611270003853_b9f34771.md`，第1章 史前时代，「最早的工具」第 2、3 段。

<!-- ===== 文件：step3/build/units/places/english-lake-district.md　ku_id：units/places/english-lake-district ===== -->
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

<!-- ===== 文件：step3/build/units/places/langdale-pike-axe-factory.md　ku_id：units/places/langdale-pike-axe-factory ===== -->
---
title: 兰代尔派克斧头工场（Langdale Pike）
name_en: Langdale Pike axe factory
type: place
sub_type: site
role: subject
sources:
  - citation: 来源文件 MinerU_markdown_202611270003853_b9f34771.md，第1章 史前时代（书名与出版信息未载）
    location: 图1.04 图注；§最早的工具 ¶13
    doc_id: ch01
created: 2026-11-27
updated: 2026-11-27
aliases: [兰代尔派克, 兰代尔斧头工场]
status: active
evidence_status: source_backed
confidence: low
consensus: tentative
source_count: 1
process_ref: null
last_verified: null
review_due: null
disambiguation: 本卡是生产点，不是所在的英国湖区（区域另建卡），也不是其产品绿岩斧
links: []
location: null
tags: [史前, 新石器, 英国, 生产点, 石器]
conflicts: []
change_log:
  - date: 2026-11-27
    note: 依据图1.04 图注与 §最早的工具 ¶13 建卡；年代只由图注给出，正文未给该工场自身的年代
---

## 描述

**中文：** 英国湖区境内的一处斧头生产点，新石器时代以绿岩制造斧子，图1.04 的绿岩斧即其产品。源内给出的年代范围为公元前 3500 至公元前 2100 年，只系于该图注。

**English:** An axe-production site within the English Lake District, where greenstone was worked into axes in the Neolithic; the greenstone axe of figure 1.04 is one of its products. The date range 3500–2100 BCE is given only in that figure caption.

## 知识主体

**名称**

| 字段 | 值 | 证据 |
|---|---|---|
| `modern_name` | 兰代尔派克（Langdale Pike）斧头工场，位于英国湖区 | S1 图1.04 图注；§最早的工具 ¶13 |

**基本信息**

| 字段 | 值 | 证据 |
|---|---|---|
| `administrative_context` | 英国湖区（英格兰） | S1 图1.04 图注；§最早的工具 ¶13 |

**历史角色**

| 字段 | 值 | 证据 |
|---|---|---|
| `period_role` | 新石器时代，公元前 3500 至公元前 2100 年；以绿岩为原料制造斧子 | S1 图1.04 图注；§最早的工具 ¶13 |

**与设计史的关系**

| 字段 | 值 | 证据 |
|---|---|---|
| `relation_to_design` | 处在「原料—工场—成品」这条链的中段：绿岩自湖区取得，在此加工成斧，图1.04 的绿岩斧是链条末端的实物；它是源内唯一被点名的硬石斧生产点，故成为新石器抛光石器工艺的示例地点 | S1 图1.04 图注；§最早的工具 ¶13 |

**对象边界**

| 字段 | 值 | 证据 |
|---|---|---|
| `boundary_note` | 本卡是具体生产点，不是所在的区域（英国湖区另建 place 卡）；也不是其产品（图1.04 绿岩斧另建 work 卡）。源内没有成员、章程、职务或雇佣的任何陈述，故不按 institution 建卡；「工场」在此指生产地点，不指组织 | S1 图1.04 图注；§最早的工具 ¶13 |

## 来源语境

这处工场的全部信息来自两处：图1.04 的图注（「绿岩斧，兰代尔派克（Langdale Pike）斧头工场产品。新石器时代，公元前 3500—公元前 2100 年」）与正文 ¶13 的一句「绿岩为兰代尔斧子制造提供原材料」。正文提的是「兰代尔斧子」这一产品名，图注才给出工场全称与年代。两处合起来只够回答三个问题：在哪、做什么、什么年代。产量、工匠人数、开采方式、产品去向，源内一概没有。年代只在图注出现一次，正文未复述，本卡据此把 `period_role` 的证据同时挂在两处，而不把图注年代当作正文的年代。

## 关系

**与地点**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `part_of` | 英国湖区（`places/english-lake-district.md`） | 在英国湖区，绿岩为兰代尔斧子制造提供原材料 [S1 §最早的工具 ¶13] |

**与作品**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `production_site_of` | 图1.04 绿岩斧（`works/ch01-fig04-bce3500.md`） | 绿岩斧，兰代尔派克（Langdale Pike）斧头工场产品 [S1 图1.04 图注] |

## 验证状态

单源（S1 图1.04 图注；§最早的工具 ¶13），`evidence_status` 为 `source_backed`，`confidence` 为 `low`：`spatial_scope` 为必填字段而源内无范围陈述，未录入，计一处缺口；`coordinates` 与 `historical_names` 为条件字段，源内亦无。

未解决：工场范围、工匠人数、开采与粗加工方式、产品流通范围四项源内均无；年代只由图注给出，正文未复述，本卡未把它升格为正文陈述。

## 参考文献

- 来源文件 `MinerU_markdown_202611270003853_b9f34771.md`，第1章 史前时代，图1.04 图注；「最早的工具」第 13 段。

<!-- ===== 文件：step3/build/units/places/lascaux.md　ku_id：units/places/lascaux ===== -->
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

<!-- ===== 文件：step3/build/units/places/arnhem-land.md　ku_id：units/places/arnhem-land ===== -->
---
title: 阿纳姆地（Arnhem Land）
name_en: Arnhem Land
type: place
sub_type: region
role: subject
sources:
  - citation: 来源文件 MinerU_markdown_202611270003853_b9f34771.md，第1章 史前时代（书名与出版信息未载）
    location: §洞穴和岩石绘画 ¶1
    doc_id: ch01
created: 2026-11-27
updated: 2026-11-27
aliases: [阿纳姆地]
status: active
evidence_status: source_backed
confidence: low
consensus: tentative
source_count: 1
process_ref: null
last_verified: null
review_due: null
disambiguation: 本卡是澳大利亚北部的区域，不是其中某一处具体遗址或某幅岩画
links: []
location: null
tags: [史前, 澳大利亚, 区域, 岩画]
conflicts: []
change_log:
  - date: 2026-11-27
    note: 依据第1章 §洞穴和岩石绘画 ¶1 建卡；源内只说区域级数量与图像类型，未点名任何单个遗址
---

## 描述

**中文：** 澳大利亚北部的一处区域，岩石艺术尤其丰富。原住民艺术家在此创造了数百处遗迹，包含上千幅图画，其中大多数是绘画。

**English:** A region of northern Australia exceptionally rich in rock art, where Aboriginal artists produced several hundred sites containing, by the chapter's account, more than a thousand images, most of them paintings.

## 知识主体

**名称**

| 字段 | 值 | 证据 |
|---|---|---|
| `modern_name` | 阿纳姆地（Arnhem Land），位于澳大利亚北部 | S1 §洞穴和岩石绘画 ¶1 |

**基本信息**

| 字段 | 值 | 证据 |
|---|---|---|
| `administrative_context` | 澳大利亚北部 | S1 §洞穴和岩石绘画 ¶1 |

**历史角色**

| 字段 | 值 | 证据 |
|---|---|---|
| `period_role` | 岩石艺术极丰富：原住民艺术家创造的遗迹有数百处，图画上千幅，其中大多数为绘画；与中央邦礼堂洞穴石刻、欧莱里地区石刻同列于源内的早期岩石艺术举例 | S1 §洞穴和岩石绘画 ¶1 |

**与设计史的关系**

| 字段 | 值 | 证据 |
|---|---|---|
| `relation_to_design` | 作为图像密度最高的区域之一进入叙述：源内用它说明叙事性图像在史前已广泛分布，而不只在欧洲洞穴；它本身不是造物，进入设计史的是区内的图画 | S1 §洞穴和岩石绘画 ¶1 |

**对象边界**

| 字段 | 值 | 证据 |
|---|---|---|
| `boundary_note` | 本卡是区域级空间单元，不是其中任一遗址（源内未点名，故不建 site 卡），也不是某幅具体岩画（不另建 work 卡）。「数百处遗迹」是区域内的计数，不拆分 | S1 §洞穴和岩石绘画 ¶1 |

## 来源语境

¶1 的论点是「洞穴与岩石上的叙事性描绘是人类制作的首批图像」，阿纳姆地在段末出场，承担的是反例位置上的正面证据：先说时代与位置仍有争议，再举中央邦礼堂洞穴的石刻（至少 29 万年，或可达 70 万年）与欧莱里地区的几何石刻，最后说「澳大利亚北部阿纳姆地的岩石艺术尤其丰富」。句式是「尤其丰富」，后面接两个数量（数百处遗迹、上千幅图画）与一个类型判断（大多数是绘画）。所以源内给的是区域级的密度与类型，不是任何一处遗址的名称、年代或图像内容。

原文用「不夸张地说」引出「上千幅图画」，这是作者的措辞而非统计口径，本卡照录并保留该限定，不改写成确数。

## 关系

**与群体**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `location_of` | 阿纳姆地原住民艺术家（`groups/arnhem-land-aboriginal-artists.md`） | 澳大利亚北部阿纳姆地的岩石艺术尤其丰富，在那里发现了原住民艺术家们创造的数百处遗迹 [S1 §洞穴和岩石绘画 ¶1] |

**尚无作品端**

作品层仍是空的，这是**已知的空缺，不是漏写**：区内岩画在源内只有区域级计数（数百处遗迹、上千幅图画），没有任何一处遗址或一幅作品被单独命名，因此没有可连的 works 卡；「首批图像的起源问题」也不宜用 `part_of`——区域不是问题的组成部分。补上 `creation_site_of` 一类边的先决条件，是先有 `works/` 下的具体岩画卡或 `places/` 下的遗址卡，两者源内目前都无据。

## 验证状态

单源（S1 §洞穴和岩石绘画 ¶1），`evidence_status` 为 `source_backed`，`confidence` 为 `low`：`spatial_scope` 为必填字段而源内无范围陈述，未录入，计一处缺口；`coordinates` 与 `historical_names` 为条件字段，源内亦无。

未解决：区域面积、岩画的年代跨度、具体遗址名与图像题材四项源内均无；「数百处」「上千幅」是作者的概略说法，不是统计数。

## 参考文献

- 来源文件 `MinerU_markdown_202611270003853_b9f34771.md`，第1章 史前时代，「洞穴和岩石绘画」第 1 段。

<!-- ===== 文件：step3/build/units/materials/clay.md　ku_id：units/materials/clay ===== -->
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

<!-- ===== 文件：step3/build/units/materials/greenstone.md　ku_id：units/materials/greenstone ===== -->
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

<!-- ===== 文件：step3/build/units/procedures/levallois.md　ku_id：units/procedures/levallois ===== -->
---
title: 勒瓦卢瓦技术（Levallois technique）
name_en: Levallois technique
type: procedure
sub_type: craft_technique
role: subject
sources:
  - citation: 来源文件 MinerU_markdown_202611270003853_b9f34771.md，第1章 史前时代（书名与出版信息未载）
    location: §最早的工具 ¶7
    doc_id: ch01
created: 2026-11-27
updated: 2026-11-27
aliases: [勒瓦卢瓦]
status: active
evidence_status: source_backed
confidence: low
consensus: tentative
source_count: 1
process_ref: null
last_verified: null
review_due: null
disambiguation: 本卡是工序，不是莫斯特（Mode 3）这一石器类型，也不是使用它的穴居人
links: []
location: null
tags: [史前, 石器, 工序, 旧石器]
conflicts: []
change_log:
  - date: 2026-11-27
    note: 依据第1章 §最早的工具 ¶7 建卡；源内只有一句工序描述（通体磨光如龟甲），步骤与工具均未展开
---

## 描述

**中文：** 一种复杂工序，源内称其为系统的方法：能把鳞片石石芯像龟甲一样通体磨光。莫斯特（Mode 3）类型即以此法制作，其使用者为穴居人。

**English:** A complex procedure described in the chapter as a systematic method by which a flake core is dressed all over like a tortoise shell. The Mousterian (Mode 3) industry was made by this method, and its practitioners were the Neanderthals.

## 知识主体

**名称**

| 字段 | 值 | 证据 |
|---|---|---|
| `action_name` | 勒瓦卢瓦技术（Levallois technique） | S1 §最早的工具 ¶7 |

**基本信息**

| 字段 | 值 | 证据 |
|---|---|---|
| `purpose` | 制作莫斯特（Mode 3）类型的石器；该类型的特点是「由这种复杂工序制作而成」 | S1 §最早的工具 ¶7 |
| `historical_context` | 莫斯特类型由阿舍利石器演变而来，勒瓦卢瓦是它的标志性工序；在五阶段体系中处于 Mode 3，前接 Mode 2 阿舍利、后接 Mode 4 奥瑞纳；使用者为穴居人 | S1 §最早的工具 ¶7 |

**参与角色**

| 字段 | 值 | 证据 |
|---|---|---|
| `roles` | 操作者为穴居人；源内只说「这种技术与穴居人有关」，未给工匠身份、分工或传授关系 | S1 §最早的工具 ¶7 |

**步骤**

| 字段 | 值 | 证据 |
|---|---|---|
| `process_steps` | 对鳞片石石芯作通体修整，使其外形如龟甲；该工序完成后所得石器即属莫斯特类型 | S1 §最早的工具 ¶7 |
| `operating_mechanism` | 以系统的方法在剥片之前对整个石核作通体修理，而不是随手敲下碎片；源内把这种「通体」处理当作它区别于更早打片法的要点 | S1 §最早的工具 ¶7 |

**投入与产出**

| 字段 | 值 | 证据 |
|---|---|---|
| `inputs` | 鳞片石的石芯 | S1 §最早的工具 ¶7 |
| `outputs` | 莫斯特（Mode 3）类型的石器 | S1 §最早的工具 ¶7 |

**对象边界**

| 字段 | 值 | 证据 |
|---|---|---|
| `boundary_note` | 本卡是工序，不是石器类型（莫斯特另建 term 卡），也不是使用者（穴居人另建 taxon 卡），亦非石料（鳞片石在源内未作独立对象，故不建 material 卡）。「通体磨光」在原句里是对石芯修理程度的描述，不是新石器时代的「磨制」工艺，两者不合并 | S1 §最早的工具 ¶7 |

## 来源语境

¶7 是一段总述：「奥杜韦和阿舍利工具都是在石器时代制造的，而石器时代还有另外三种工具制造的技术」，随后依次交代 Mode 3、Mode 4、Mode 5。勒瓦卢瓦在这一段里只占两句：一句说莫斯特「由一种被称为勒瓦卢瓦技术的复杂工序制作而成」，一句说「该技术是一种系统的方法，它能将鳞片石石芯像龟甲一样通体磨光」。第三句转向穴居人，末四句讲共存年代，已属 taxon 卡的内容。

因此本卡的 `process_steps` 只有一步，`tools_equipment` 与 `constraints` 无据可录——源内没写用什么锤、施加多大力量、石核需具备什么条件。这不是漏查：¶3 讲奥杜韦时提到「球面的石锤」，¶5 讲阿舍利时提到「锤石、骨头、鹿角和木材」，两处都不属于勒瓦卢瓦。本卡不把邻近段落的工具信息挪用过来。

**一处术语陷阱**：「通体磨光」的「磨」是修整石核之意，与 ¶13 新石器时代的「打磨和抛光」不是同一工艺。若按字面把两者合并，会得出「勒瓦卢瓦属于磨制石器」的错误结论。本卡在 `boundary_note` 中已标明这一区分。

## 关系

**与术语**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `procedure_used_by` | 莫斯特（`terms/mousterian.md`） | 莫斯特（Mousterian）类型……其特点是由一种被称为勒瓦卢瓦技术（Levallois technique）的复杂工序制作而成 [S1 §最早的工具 ¶7] |

**与分类单元**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `procedure_used_by` | 穴居人（`taxons/homo-neanderthalensis.md`） | 这种技术与穴居人有关 [S1 §最早的工具 ¶7] |

## 验证状态

单源（S1 §最早的工具 ¶7），`evidence_status` 为 `source_backed`，`confidence` 为 `low`：`tools_equipment` 与 `constraints` 两项为必填字段而源内无工具与限制陈述，均未录入，计两处缺口；`period_developed`、`quality_criteria` 为条件字段，源内无独立年代与质量标准，列作未录入的条件字段，不计缺口。

未解决：所用工具（锤的类型与材质）、石核的选料标准、单件耗时、失败率、传授方式五项源内均无；`process_steps` 只能写到「通体修整」这一层，源内没有剥片、修刃等后续步骤。

## 参考文献

- 来源文件 `MinerU_markdown_202611270003853_b9f34771.md`，第1章 史前时代，「最早的工具」第 7 段。
