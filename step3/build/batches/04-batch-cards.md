# 第四批 4 张卡（第1章 史前时代 · 术语／观念／机构）

按 `51b-catalog.json` 的 `to_build` 建卡：term 2（Mode 1—Mode 5、狩猎者和采集者）+ concept 1（三时代体系）+ institution 1（丹麦国家博物馆）。
每张走完四步：卡片 → 9 列证据表 → 状态派生 → 机械门禁（G1–G13｜E1–E12｜S1–S6），错误 0、提示 0。

| # | 对象 | 卡 id | 类型/子类 | 陈述 | 证据 | evidence_status | confidence |
|---|---|---|---|---|---|---|---|
| 1 | Mode 1—Mode 5 | `mode-1-to-mode-5` | term/classification | 9 | 18 | `source_backed` | `low` |
| 2 | 三时代体系 | `three-age-system` | concept/doctrine | 8 | 11 | `source_backed` | `low` |
| 3 | 丹麦国家博物馆 | `national-museum-of-denmark` | institution/museum | 3 | 3 | `source_backed` | `low` |
| 4 | 狩猎者和采集者 | `hunters-and-gatherers` | term/social_form_name | 9 | 12 | `source_backed` | `low` |

四张卡全部单源、全部 `low`：缺口不在判读，在源内确实没有的字段。必填字段源内没有时**留空不录**，只降 `confidence`；写「未载」会变成有值无据的 hard gap，`S1` 立刻把整卡压到 `unverified`（第三批已实测）。

三处要说明：

1. `mode-1-to-mode-5` 的中文名「五阶段体系」只出现在章末「文献综述」¶3，该句 OCR 在段首断裂（作「三时代体系，石器时代内部划分为史前人类、人种以及石器时代工具制造的五阶段体系」）。本卡只把这三个字当名称用，不据该句推断体系的内部划分，判读备注里写明了这一点。
2. `national-museum-of-denmark` 全章只有 ¶10 一句提及，能成立的只有「名称」与「历史角色」两项，`founded`、`headquarters`、`functions` 三个必填字段全空。信息量最薄的一张卡，建卡价值在占位与暴露缺口。
3. `hunters-and-gatherers` 的 `time_range` 写成相对时段「石器时代定居生活开始之前」，因为 ¶5 只给相对关系，不换算成年代。

关系层这次动了四张老卡：`oldowan`、`acheulean`、`mousterian`、`aurignacian` 各补一条 `part_of` → 本批的 Mode 卡（配对 Mode 卡的 `includes_unit`）；`stone-age` 的 `part_of` 去掉「待建」。顺手补了第三批遗留的 2 处未配对：`pot-bce12000` 与 `ch01-fig04-bce3500` 各加一条 `derived_from`（配对 `clay`／`greenstone` 的 `source_of`）。`_pairwise_onepass.py` 现报 17 条已配对、0 条缺反向。

逐字段的账在 `step6/build/62-status-report.md`，9 列证据表在 `step6/build/evidence/{terms,concepts,institutions}/`。


<!-- ===== 文件：step3/build/units/terms/mode-1-to-mode-5.md　ku_id：units/terms/mode-1-to-mode-5 ===== -->
---
title: Mode 1—Mode 5（五阶段体系）
name_en: Modes 1–5
type: term
sub_type: classification
role: subject
sources:
  - citation: 来源文件 MinerU_markdown_202611270003853_b9f34771.md，第1章 史前时代（书名与出版信息未载）
    location: §最早的工具 ¶3；¶7–9；§文献综述 ¶3
    doc_id: ch01
created: 2026-11-27
updated: 2026-11-27
aliases: [五阶段体系, Modes]
status: active
evidence_status: source_backed
confidence: low
consensus: tentative
source_count: 1
process_ref: null
last_verified: null
review_due: null
disambiguation: 本卡是把石器技术按编号排序的序列，不是其中任一文化或技术；奥杜韦、阿舍利、莫斯特、奥瑞纳各另有 term 卡
links: []
location: null
tags: [史前, 石器, 技术分类]
conflicts: []
change_log:
  - date: 2026-11-27
    note: 依据第1章 §最早的工具 ¶3、¶7–9 与 §文献综述 ¶3 建卡；编号沿用原文不译，中文总称「五阶段体系」只见于章末断裂句，已在此说明而不据以补充内容
---

## 描述

**中文：** 以 Mode 1 至 Mode 5 五个编号依次指称石器时代工具制造技术的序列：Mode 1 是奥杜韦工具更具时代感的名称，Mode 2 是阿舍利石器，Mode 3 是莫斯特类型，Mode 4 与奥瑞纳文化相关，Mode 5 是细石器。编号的用处是把奥杜韦工具与阿舍利工具以及奥杜韦文化之后的诸文化区分开。

**English:** A numbered series from Mode 1 to Mode 5 designating successive stone-tool technologies: Mode 1 as the more period-specific name for Oldowan tools, Mode 2 for the Acheulean, Mode 3 for the Mousterian type, Mode 4 for the Aurignacian, and Mode 5 for microliths. The numbering serves to distinguish Oldowan tools from Acheulean tools and from the cultures that followed the Oldowan.

## 知识主体

**名称**

| 字段 | 值 | 证据 |
|---|---|---|
| `term_original` | Mode 1、Mode 2、Mode 3、Mode 4、Mode 5，源内逐号加引号书写，另以 Modes 指奥杜韦文化之后的其余文化 | S1 §最早的工具 ¶3；¶7–9 |
| `term_zh` | 五阶段体系 | S1 §文献综述 ¶3 |
| `translation_note` | 编号 Mode 1—5 原样沿用，未译；章末以「五阶段体系」总称该序列，该句 OCR 断裂（作「三时代体系，石器时代内部划分为史前人类、人种以及石器时代工具制造的五阶段体系」），本卡只取这一名称，不据该句推断体系内部的划分 | S1 §文献综述 ¶3 |

**基本信息**

| 字段 | 值 | 证据 |
|---|---|---|
| `definition` | 以 Mode 1 至 Mode 5 五个编号依次指称石器时代工具制造技术的序列：Mode 1 即奥杜韦工具更具时代感的名称，Mode 2 即阿舍利石器，Mode 3 即莫斯特类型，Mode 4 与奥瑞纳文化相关，Mode 5 即细石器 | S1 §最早的工具 ¶3；¶7–9 |
| `scope_note` | 用于把奥杜韦工具与阿舍利石器 Mode 2 以及奥杜韦文化之后的其他文化 Modes 相区分 | S1 §最早的工具 ¶3 |
| `characteristics` | 逐号对应五项技术：Mode 1 奥杜韦；Mode 2 阿舍利；Mode 3 莫斯特类型，以勒瓦卢瓦工序制作并与穴居人相关；Mode 4 与奥瑞纳文化相关，代表为精制岩心打造的长火石刀及骨、鹿角工具；Mode 5 为细石器，用作矛等武器的尖端与箭头 | S1 §最早的工具 ¶3；¶7–9 |

**历史用法**

| 字段 | 值 | 证据 |
|---|---|---|
| `usage_history` | ¶7 起依次用 Mode 3、Mode 4、Mode 5 叙述奥杜韦与阿舍利之后的三种技术：Mode 3 由阿舍利演变而来，Mode 5 为智人所发明 | S1 §最早的工具 ¶7；¶9 |

**概念辨析**

| 字段 | 值 | 证据 |
|---|---|---|
| `distinctions` | 编号不是文化名：Mode 1 是奥杜韦工具「更具时代感的名称」，Mode 3 是莫斯特类型的编号，Mode 4 与奥瑞纳文化「有关」；同一档位上编号名与文化名并用 | S1 §最早的工具 ¶3；¶7–8 |

**对象边界**

| 字段 | 值 | 证据 |
|---|---|---|
| `boundary_note` | 本卡是编号序列，不是任一具体技术（奥杜韦、阿舍利、莫斯特、奥瑞纳各建 term 卡，Mode 5 细石器的工序卡待建）；也不等于石器时代的三段分期，后者按旧、中、新石器划分 | S1 §最早的工具 ¶3；¶11 |

## 来源语境

¶3 交代 Mode 1 的用处：把奥杜韦工具与阿舍利 Mode 2 及之后的 Modes 区分开。¶7 交代 Mode 3 即莫斯特类型，及其勒瓦卢瓦工序与穴居人的关系；¶8 交代 Mode 4 与奥瑞纳文化及该文化的年代；¶9 交代 Mode 5 细石器与复合工具、弓箭。原文没有给这一编号体系的提出者、命名规则与地域限定，Mode 4 与 Mode 5 之间也没有过渡叙述。

章末「文献综述」出现「五阶段体系」一词（¶3），该句在段首即断裂，本卡只把它当名称用，不据它推断五阶段与其他分期体系的关系。

## 关系

**与术语**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `includes_unit` | 奥杜韦文化（`terms/oldowan.md`） | 奥杜韦工具另一个更具时代感的名称是 Mode 1 [S1 §最早的工具 ¶3] |
| `includes_unit` | 阿舍利（`terms/acheulean.md`） | Mode 1 用以与阿舍利石器 Mode 2 相区分 [S1 §最早的工具 ¶3] |
| `includes_unit` | 莫斯特（`terms/mousterian.md`） | Mode 3，亦即莫斯特类型 [S1 §最早的工具 ¶7] |
| `includes_unit` | 奥瑞纳（`terms/aurignacian.md`） | Mode 4 工具与 47,000 到 41,000 年前欧洲和西南亚的奥瑞纳文化有关 [S1 §最早的工具 ¶8] |

## 验证状态

单源（S1 §最早的工具 ¶3、¶7–9；§文献综述 ¶3），`evidence_status` 为 `source_backed`，`confidence` 为 `low`：源内未给原文语言与译名状态，`term_original_language`、`translation_status` 两项必填字段无据可录，计两处软缺口。`etymology` 亦无据，但属条件字段，未录不计缺口。

未解决：编号体系的提出者与命名规则；Mode 5 与 Mode 4 之间的衔接；「五阶段体系」一句的完整原文（OCR 断裂）；该编号与旧、中、新三段分期的对应关系（源内只在两处分别叙述，未合并说明）。

## 参考文献

- 来源文件 `MinerU_markdown_202611270003853_b9f34771.md`，第1章 史前时代，「最早的工具」第 3、7–9、11 段，「文献综述」第 3 段。

<!-- ===== 文件：step3/build/units/concepts/three-age-system.md　ku_id：units/concepts/three-age-system ===== -->
---
title: 三时代体系（Three-Age System）
name_en: Three-Age System
type: concept
sub_type: doctrine
role: subject
sources:
  - citation: 来源文件 MinerU_markdown_202611270003853_b9f34771.md，第1章 史前时代（书名与出版信息未载）
    location: §简介 ¶5；§最早的工具 ¶10–11；§文献综述 ¶3
    doc_id: ch01
created: 2026-11-27
updated: 2026-11-27
aliases: [三个时代]
status: active
evidence_status: source_backed
confidence: low
consensus: tentative
source_count: 1
process_ref: null
last_verified: null
review_due: null
disambiguation: 本卡是分期体系，不是石器时代本身（term 另建卡），也不是「史前」这一范畴
links: []
location: null
tags: [史前, 分期, 考古学史]
conflicts: []
change_log:
  - date: 2026-11-27
    note: 依据第1章 §简介 ¶5 与 §最早的工具 ¶10 建卡；name_en 取通行英文名，源内未出现原文名，故知识主体不设 concept_original 行
---

## 描述

**中文：** 按石头、青铜、铁三种原材料的使用，把「能人」与人类工具制造分离成三个时期的划分系统；由丹麦考古学家托姆森于 19 世纪初系统总结，用于把不同地区、不同时代制造的史前古器物归入同一序列。石器时代内部再分旧、中、新三段，即在此框架内进行。

**English:** A tripartite scheme dividing the making of tools by the use of stone, bronze and iron, systematised in the early nineteenth century by the Danish archaeologist Thomsen in order to classify prehistoric antiquities made in different regions and periods within one sequence. The internal division of the Stone Age into Palaeolithic, Mesolithic and Neolithic belongs to this framework.

## 知识主体

**名称**

| 字段 | 值 | 证据 |
|---|---|---|
| `concept_zh` | 三时代体系；正文另作「三个时代」 | S1 §文献综述 ¶3；§最早的工具 ¶10 |

**命题与构成**

| 字段 | 值 | 证据 |
|---|---|---|
| `proposition` | 人类早期的工具与器物可按主要原料分为石器、青铜、铁三个相继的时代，据此可把不同地区、不同时代制造的史前古器物归入同一序列 | S1 §简介 ¶5；§最早的工具 ¶10 |
| `constituent_terms` | 石器时代、青铜时代、铁器时代 | S1 §最早的工具 ¶10 |

**语境与分期**

| 字段 | 值 | 证据 |
|---|---|---|
| `context` | 出现于史前史分期的争论中：争论的中心是把「能人」和人类工具制造分离成三个时期的系统；托姆森的目的是找到一个为不同地区、不同时代制造的史前古器物进行分类的体系 | S1 §简介 ¶5；§最早的工具 ¶10 |
| `period` | 19 世纪初由托姆森系统总结 | S1 §最早的工具 ¶10 |

**演变与影响**

| 字段 | 值 | 证据 |
|---|---|---|
| `evolution` | 威尔逊以三时代系统为依据，在丹麦国家博物馆模仿托姆森的古器排列方式，并于 1851 年发表专著，向以英语为母语的大众介绍「史前」一词 | S1 §最早的工具 ¶10 |
| `impact` | 按年代顺序排列群组，使相似的史前古器物得以依外观、材料与其他因素联系并归类，实现按工具制造的时代特征归类，也让人们更好地理解制造石器的人类及其祖先 | S1 §最早的工具 ¶10 |

**对象边界**

| 字段 | 值 | 证据 |
|---|---|---|
| `boundary_note` | 本卡是分期体系，不是石器时代本身（term 另建卡），也不是「史前」这一范畴；石器时代内部再分旧、中、新三段，属该体系的下一层划分，另见石器时代卡 | S1 §最早的工具 ¶10–11 |

## 来源语境

¶5 把它放在「史前史划分的争论」里，只说这个系统按石头、青铜、铁三种原料划分三个时期，并顺带指出石器时代的结束大致与「文明」社会的出现一致。¶10 是主段：提出者（托姆森，1788—1865）、时间（19 世纪初）、目的（为不同地区不同时代的古器物找一个分类体系）、方法（依外观与材料联系相似器物、按年代排列群组）与后续（威尔逊 1851）。¶11 只在体系内部再分石器时代。

章末「文献综述」¶3 以「三时代体系」起句，但该句 OCR 断裂，本卡只把它当作该名称的一次出现，不据它补充内容。

## 关系

**与术语**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `contains` | 石器时代（`terms/stone-age.md`） | 石器时代是托姆森系统总结的三个时代之一，另两个时代是青铜时代和铁器时代 [S1 §最早的工具 ¶10] |

**与人物**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `introduced_by` | 托姆森（`persons/thomsen.md`） | 石器时代是丹麦考古学家、克里斯蒂安斯泰恩森·托姆森于19世纪初系统总结的三个时代之一 [S1 §最早的工具 ¶10] |

## 验证状态

单源（S1 §简介 ¶5；§最早的工具 ¶10–11），`evidence_status` 为 `source_backed`，`confidence` 为 `low`：源内未给该体系的原文表述，`concept_original` 无据可录；源内亦未给具名批评与反驳，`critiques` 无据可录，计两处软缺口。

未解决：原文表述；该体系被修订或取代的时间；除威尔逊之外的接受史；争论各方对三分的具体异议（¶5 只说争论围绕这一系统，未列论据）。

## 参考文献

- 来源文件 `MinerU_markdown_202611270003853_b9f34771.md`，第1章 史前时代，「简介」第 5 段，「最早的工具」第 10–11 段，「文献综述」第 3 段。

<!-- ===== 文件：step3/build/units/institutions/national-museum-of-denmark.md　ku_id：units/institutions/national-museum-of-denmark ===== -->
---
title: 丹麦国家博物馆（National Museum of Denmark）
name_en: National Museum of Denmark
type: institution
sub_type: museum
role: actor
sources:
  - citation: 来源文件 MinerU_markdown_202611270003853_b9f34771.md，第1章 史前时代（书名与出版信息未载）
    location: §最早的工具 ¶10
    doc_id: ch01
created: 2026-11-27
updated: 2026-11-27
aliases: []
status: active
evidence_status: source_backed
confidence: low
consensus: tentative
source_count: 1
process_ref: null
last_verified: null
review_due: null
disambiguation: 本卡是机构，不是其馆舍建筑，也不是托姆森的古器排列方式或三时代体系本身
links: []
location: null
tags: [史前, 博物馆, 丹麦, 考古学史]
conflicts: []
change_log:
  - date: 2026-11-27
    note: 依据第1章 §最早的工具 ¶10 建卡；源内对本馆只有一句提及（威尔逊在此模仿托姆森的古器排列方式），成立年、馆址、职能与藏品均未载，故知识主体只登记名称与历史角色两项
---

## 描述

**中文：** 丹麦的博物馆。本章只有一句提及：威尔逊以三时代系统为依据，在此模仿托姆森的古器排列方式。同句还说他于 1851 年发表专著，向以英语为母语的大众介绍「史前」一词。成立年、馆址城市、藏品范围与职能，原文均未交代。

**English:** A museum in Denmark, mentioned once in this chapter: Wilson, following the three-age system, imitated Thomsen's arrangement of antiquities there. The same sentence adds that he published a monograph in 1851 introducing the term "prehistoric" to English-speaking readers. Nothing is said about its founding, its city, its collections or its functions.

## 知识主体

**名称**

| 字段 | 值 | 证据 |
|---|---|---|
| `official_name` | 丹麦国家博物馆 | S1 §最早的工具 ¶10 |

**基本信息**

| 字段 | 值 | 证据 |
|---|---|---|
| `historical_role` | 19 世纪中叶，威尔逊以三时代系统为依据，在该馆模仿托姆森的古器排列方式 | S1 §最早的工具 ¶10 |

**对象边界**

| 字段 | 值 | 证据 |
|---|---|---|
| `boundary_note` | 本卡是机构，不是馆舍建筑（源内未给建筑信息），也不是托姆森的古器排列方式或三时代体系本身；源内对本馆只有一句提及，其余一概不补 | S1 §最早的工具 ¶10 |

## 来源语境

¶10 的主干是托姆森与三时代体系，本馆只作为威尔逊模仿排列方式的场所出现一次。该句把「在苏格兰」与「在丹麦国家博物馆」并列（「在苏格兰，考古学家丹尼尔·威尔逊……在丹麦国家博物馆模仿了托姆森的古器排列方式」），源内未说明两者的空间关系，本卡不替它调和，也不据此推断威尔逊的任职或国籍。

## 关系

**与人物**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `associated_person` | 丹尼尔·威尔逊（`persons/daniel-wilson.md`） | 威尔逊以三时代系统为依据，在丹麦国家博物馆模仿了托姆森的古器排列方式 [S1 §最早的工具 ¶10] |
| `associated_person` | 托姆森（`persons/thomsen.md`） | 被模仿的是托姆森的古器排列方式 [S1 §最早的工具 ¶10] |

## 验证状态

单源（S1 §最早的工具 ¶10），`evidence_status` 为 `source_backed`，`confidence` 为 `low`：`founded`、`headquarters`、`functions` 三项必填字段源内无据，计三处软缺口；`organizational_scope`、`collections`、`publishing_program` 等条件字段同样无从录，但非必填，不计缺口。

这是本章信息量最薄的一张卡，建卡的价值在于占位与暴露缺口，不在于内容。

未解决：成立年与对外开放年；馆址城市；藏品范围与分类方式；职能与隶属；托姆森在该馆的职务；「在苏格兰」与「在丹麦国家博物馆」的关系。

## 参考文献

- 来源文件 `MinerU_markdown_202611270003853_b9f34771.md`，第1章 史前时代，「最早的工具」第 10 段。

<!-- ===== 文件：step3/build/units/terms/hunters-and-gatherers.md　ku_id：units/terms/hunters-and-gatherers ===== -->
---
title: 狩猎者和采集者（Hunter-Gatherers）
name_en: hunter-gatherers
type: term
sub_type: social_form_name
role: subject
sources:
  - citation: 来源文件 MinerU_markdown_202611270003853_b9f34771.md，第1章 史前时代（书名与出版信息未载）
    location: §简介 ¶5；§最早的工具 ¶12
    doc_id: ch01
created: 2026-11-27
updated: 2026-11-27
aliases: []
status: active
evidence_status: source_backed
confidence: low
consensus: tentative
source_count: 1
process_ref: null
last_verified: null
review_due: null
disambiguation: 本卡是社会形态名（泛称），不是某一具体族群，也不是物种名
links: []
location: null
tags: [史前, 社会形态, 生计方式]
conflicts: []
change_log:
  - date: 2026-11-27
    note: 依据第1章 §简介 ¶5 与 §最早的工具 ¶12 建卡；name_en 取通行英文名，源内只出现中文名，故知识主体不设 term_original 行
---

## 描述

**中文：** 以狩猎和采集为生、组成小社会而尚未定居的群体。源内两处用法略有差别：芒福德说这类「狩猎者和采集者组成的小社会」在石器时代定居生活开始前就已消亡；叙述新石器时代时则称其为转向耕作、驯养与定居之前的「游牧群体」。

**English:** Groups living by hunting and gathering, organised in small societies and not yet settled. The chapter uses the phrase in two ways: Mumford's small societies of hunters and gatherers, which had disappeared before settled life began in the Stone Age, and the nomadic groups from which the Neolithic transition to cultivation, domestication and fixed dwellings is dated.

## 知识主体

**名称**

| 字段 | 值 | 证据 |
|---|---|---|
| `term_zh` | 狩猎者和采集者 | S1 §简介 ¶5 |
| `translation_note` | 源内只出现中文名，未给原文名；本卡不按英文回填 `term_original`，name_en 为通行英文名 | S1 §简介 ¶5 |

**基本信息**

| 字段 | 值 | 证据 |
|---|---|---|
| `definition` | 以狩猎和采集为生、组成小社会而尚未定居的群体；源内两处分别作「狩猎者和采集者组成的小社会」与「狩猎和采集者的游牧群体」 | S1 §简介 ¶5；§最早的工具 ¶12 |
| `scope_note` | 本章用它指石器时代定居生活开始之前的群体；据芒福德，这类小社会在石器时代定居生活开始前就已消亡 | S1 §简介 ¶5 |
| `time_range` | 石器时代定居生活开始之前 | S1 §简介 ¶5 |
| `characteristics` | 组成小社会，以狩猎和采集为生，游牧而不定居；与耕作粮食、驯养动物、建造固定居所的定居社群相对 | S1 §简介 ¶5；§最早的工具 ¶12 |

**历史用法**

| 字段 | 值 | 证据 |
|---|---|---|
| `usage_history` | 本章两处用法：芒福德以它界定与组织化生活方式分离的文化，叙述新石器时代时以它指转换前的游牧群体 | S1 §简介 ¶5；§最早的工具 ¶12 |

**概念辨析**

| 字段 | 值 | 证据 |
|---|---|---|
| `distinctions` | 与定居社群相对：后者耕作粮食、驯养动物、建造固定居所，前者为狩猎采集的游牧群体 | S1 §最早的工具 ¶12 |

**对象边界**

| 字段 | 值 | 证据 |
|---|---|---|
| `boundary_note` | 本卡是社会形态名（泛称），不是某一具体族群或艺术家群体（阿纳姆地原住民艺术家另建 group 卡），也不是物种名（智人、穴居人另建 taxon 卡），更不是「文化」这一更宽的范畴 | S1 §简介 ¶5 |

## 来源语境

¶5 只有一句相关：芒福德把文化定义为与「组织化生活方式的分离」，而他把这种组织方式指为「狩猎者和采集者组成的小社会」，并说这些小社会在石器时代定居生活开始前已消亡——这是芒福德的判断，不是本章的考订。¶12 换个说法，把新石器时代说成从「狩猎和采集者的游牧群体」到定居社群的转换期。原文没有给这类群体的地域分布、人口规模、工具组合或内部组织。

## 关系

**与人物**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `associated_person` | 刘易斯·芒福德（`persons/mumford.md`） | 芒福德将文化定义为与组织化生活方式的分离，这种组织方式指的是狩猎者和采集者组成的小社会 [S1 §简介 ¶5] |

## 验证状态

单源（S1 §简介 ¶5；§最早的工具 ¶12），`evidence_status` 为 `source_backed`，`confidence` 为 `low`：源内只出现中文名，`term_original`、`term_original_language`、`translation_status` 三项无据可录，计三处软缺口。

未解决：原文名；所指群体的地域与规模；「小社会」的规模下限；这类群体与新石器时代定居社群之间的过渡形态（源内只给两端，不给中间）；芒福德「已消亡」一说在本章没有其他依据。

## 参考文献

- 来源文件 `MinerU_markdown_202611270003853_b9f34771.md`，第1章 史前时代，「简介」第 5 段，「最早的工具」第 12 段。
