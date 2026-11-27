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
