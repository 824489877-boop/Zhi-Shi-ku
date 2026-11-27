# 第五批 8 张卡（第1章 史前时代 · 人物／群体／出版物）

按 `51b-catalog.json` 的 `to_build` 建卡。这是本章最后一批：建完 `to_build` 归零，45 个 admit 对象全部有卡。
本批全是「凭一句提及建卡」的类型——person 4（利基、托姆森、威尔逊、芒福德）+ group 1（阿纳姆地原住民艺术家）+ publication 3（《人类进化过程》《世界历史：新观点》《世界历史》）。
每张走完四步：卡片 → 9 列证据表 → 状态派生 → 机械门禁（G1–G13｜E1–E12｜S1–S6），错误 0、提示 0。

| # | 对象 | 卡 id | 类型/子类 | 陈述 | 事实 | 证据 | evidence_status | confidence |
|---|---|---|---|---|---|---|---|---|
| 1 | 路易斯·利基 | `leakey` | person/scholar | 7 | 6 | 7 | `source_backed` | `low` |
| 2 | 托姆森 | `thomsen` | person/scholar | 9 | 8 | 9 | `source_backed` | **`medium`** |
| 3 | 丹尼尔·威尔逊 | `daniel-wilson` | person/scholar | 8 | 7 | 8 | `source_backed` | `low` |
| 4 | 刘易斯·芒福德 | `mumford` | person/theorist | 3 | 2 | 3 | `source_backed` | `low` |
| 5 | 阿纳姆地原住民艺术家 | `arnhem-land-aboriginal-artists` | group/people | 5 | 4 | 5 | `source_backed` | `low` |
| 6 | 《人类进化过程》 | `transformations-of-man` | publication/monograph | 3 | 2 | 3 | `source_backed` | `low` |
| 7 | 《世界历史：新观点》 | `world-history-a-new-perspective` | publication/monograph | 2 | 1 | 2 | `source_backed` | `low` |
| 8 | 《世界历史》 | `world-history-roberts` | publication/monograph | 2 | 1 | 2 | `source_backed` | `low` |

八张卡合计 39 条陈述（31 条事实、5 条边界判定、3 条书目边界）、39 条证据、39 条陈述判读。

## 托姆森为什么是 `medium`

这是全库第一张 `medium`，值得单独说。`confidence` 只看**必填字段有没有缺口**：托姆森卡的八个必填字段（生卒、国籍、身份、活动时期、专业领域、贡献范围、主要贡献、对象边界）全部有源内直述，而出生地、学历、荣誉属条件／可选字段，缺失按契约不计缺口。零缺口 + 单源 → `medium`。

`high` 仍不可达：它要求每条事实陈述都有 ≥2 个独立性分组印证，本章只有一本书，这一档结构上不存在。所以本批的分布是 1 张 `medium`、7 张 `low`，差别全部来自「必填字段缺几个」，不是判读松紧。

## 三处需要说明的判断

1. **`《人类进化过程》` 的角色改判了，台账跟着改。** 准入台账原给 `role: subject`，建卡时判为 `source_document`：本章借它的「文化／文明」区分来界定「文明」一词的歧义，是据它立论，不是把它当研究对象。改判后 `C11`（台账 role 与卡 role 必须一致）立刻报错，于是把台账那一行的 role 一并改成 `source_document`，并在该行 note 里写明「原 subject、建卡时改判、理由是据以立论」——改判留在发生的地方，不藏在卡片里。
2. **芒福德卡只有 3 条陈述，5 个必填字段全空。** ¶5 对芒福德只有一句转述（他在书里怎么区分文明与文化），既没有生卒国籍，也没有称他「历史学家」这类身份。`sub_type: theorist` 是台账给的判断，不是源内用词，所以没有写成 `occupation`——宁可在必填字段上留缺口，不拿类型判断冒充事实。
3. **三本出版物只有书目身份。** 庞廷与罗伯茨那两本各只有一条事实陈述（原题），因为源内除了作者、译名、原题与「叙事范例」这一用途之外什么都没给。`内容与论证`「接受与研究」两节按本章实况整节省略，只留 `bibliographic_boundary` 说明覆盖范围。这是 `43-hard-cases.md` 里「出版物只有书目信息时整节省略」那条判例的第二次应用。

## 关系层：动了老卡，也暴露了两个契约缺口

**给老卡补的反向边（7 处）：** `olduvai-gorge`、`homo-habilis`、`three-age-system`、`national-museum-of-denmark`（2 处）、`hunters-and-gatherers` 去掉了「待建」标记；`oldowan` 新增一条 `discovered_by` → 利基；`arnhem-land` 原本「出边为空」的说明改成了「作品端仍空」，并新增 `location_of` → 本批的 group 卡。

`_pairwise_onepass.py` 现报：有反向配对 17 条、对方卡未建 3 条（`pottery`／`grinding-polishing` 两张工序卡）、**缺反向配对 0 条**。

**两个新发现的缺口（已记录，未擅自改契约）：**

1. **`associated_*` 这一族没有逆谓词对。** 7 条边落在「无已知逆谓词」里，全是 `associated_person`／`associated_institution`：机构指人物、人物指机构、人物指物种、人物指术语，四种方向共用两个谓词。它们语义上是对称的（或至少是双向的），但受控表里没有配对定义，所以「双向配对」在这族谓词上**无法机械核对**，只能靠人写。
2. **没有「采用／依据某套分类体系」的谓词。** 源内明说威尔逊「以三时代系统为依据」，可受控 97 谓词里没有 `uses_concept`／`based_on` 这一对。本批不为凑边改用 `influenced_by`（那是影响，不是采用），这条关系只写在 `daniel-wilson` 卡的「验证状态」节里，等契约补词。

逐字段的账在 `step6/build/62-status-report.md`，9 列证据表在 `step6/build/evidence/{persons,groups,publications}/`。


<!-- ===== 文件：step3/build/units/persons/leakey.md　ku_id：units/persons/leakey ===== -->
---
title: 路易斯·利基（Louis Leakey）
name_en: Louis Leakey
type: person
sub_type: scholar
role: actor
sources:
  - citation: 来源文件 MinerU_markdown_202611270003853_b9f34771.md，第1章 史前时代（书名与出版信息未载）
    location: §最早的工具 ¶2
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
disambiguation: 本卡是考古学家路易斯·利基个人，不含其家族其他成员、研究团队与后继发掘
links: []
location: null
tags: [史前, 考古学家, 奥杜韦]
conflicts: []
change_log:
  - date: 2026-11-27
    note: 依据第1章 §最早的工具 ¶2 建卡；源内只给身份、发现行为与年代，生卒、出生地、国籍、学历、荣誉五项无据可录，一律留空不写「未载」
---

## 描述

**中文：** 考古学家，20 世纪 30 年代在坦桑尼亚的奥杜韦峡谷发现第一批奥杜韦类型的石器工具。

**English:** An archaeologist who in the 1930s found the first stone tools of the Oldowan type at Olduvai Gorge in Tanzania.

## 知识主体

**姓名**

| 字段 | 值 | 证据 |
|---|---|---|
| `name_original` | Louis Leakey | S1 §最早的工具 ¶2 |

**基本信息**

| 字段 | 值 | 证据 |
|---|---|---|
| `active_period` | 20 世纪 30 年代 | S1 §最早的工具 ¶2 |

**身份**

| 字段 | 值 | 证据 |
|---|---|---|
| `occupation` | 考古学家 | S1 §最早的工具 ¶2 |
| `expertise` | 考古学 | S1 §最早的工具 ¶2 |

**贡献**

| 字段 | 值 | 证据 |
|---|---|---|
| `contribution_scope` | 在奥杜韦峡谷发现第一批奥杜韦类型的石器工具；源内未载其其他工作，故不含团队分工、后继发掘与奥杜韦文化的命名（文化得名于峡谷，不归其个人） | S1 §最早的工具 ¶2 |
| `major_contributions` | 于 20 世纪 30 年代在坦桑尼亚的奥杜韦峡谷发现第一批奥杜韦类型的工具 | S1 §最早的工具 ¶2 |

**对象边界**

| 字段 | 值 | 证据 |
|---|---|---|
| `boundary_note` | 本卡是路易斯·利基个人：不含其家族其他成员与研究团队；奥杜韦文化是文化名（另建 term 卡），其命名归因于奥杜韦峡谷，不记作个人成就；源内把「能人」「东非直立人」「直立猿人」与他并列出现，本卡不替原文补出他与这三者的归属关系，也不把任一物种写成他的研究对象 | S1 §最早的工具 ¶2 |

## 来源语境

全章只有 ¶2 一段提到利基，且只在一句之内：他于 20 世纪 30 年代在奥杜韦峡谷发现第一批这类工具。同句前半把工具制造者写作「与『能人』以及亚种东非直立人、直立猿人相关」，这是来源对工具制造者的归组，不是对利基研究对象的陈述——本卡因此不设「研究对象」这类字段，也不把「东非直立人」拉进来（该对象在准入台账里明确挂起不建）。

源内没有给出他的名字拼写变体、生卒、出生地、国籍、学历与荣誉。本卡按「有据才录」处理，五处空缺不写「未载」，只降 `confidence`。

## 关系

**与术语**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `discoverer_of` | 奥杜韦文化（`terms/oldowan.md`） | 在奥杜韦峡谷，利基于 20 世纪 30 年代发现第一批这种类型的工具 [S1 §最早的工具 ¶2] |

**与地点**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `excavated_at` | 奥杜韦峡谷（`places/olduvai-gorge.md`） | 该文化得名于坦桑尼亚的奥杜韦峡谷，在那里利基发现第一批这种类型的工具 [S1 §最早的工具 ¶2] |

**与分类单元**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `associated_person` | 能人（`taxons/homo-habilis.md`） | 与其相关的奥杜韦工具由利基在奥杜韦峡谷首次发现 [S1 §最早的工具 ¶2] |

## 验证状态

单源（S1 §最早的工具 ¶2），`evidence_status` 为 `source_backed`，`confidence` 为 `low`：生卒与国籍两项必填字段无据可录，计两处软缺口。出生地、学历与训练、奖项与荣誉同缺，但按契约属条件／可选字段，不计缺口。

未解决：生卒年与国籍；名字的原文拼写变体；他的其他发掘与研究；与「东非直立人」「直立猿人」的具体关系（源内只并列，不陈述）。

## 参考文献

- 来源文件 `MinerU_markdown_202611270003853_b9f34771.md`，第1章 史前时代，「最早的工具」第 2 段。

<!-- ===== 文件：step3/build/units/persons/thomsen.md　ku_id：units/persons/thomsen ===== -->
---
title: 克里斯蒂安斯泰恩森·托姆森（Jurgensen Thomsen）
name_en: Jurgensen Thomsen
type: person
sub_type: scholar
role: actor
sources:
  - citation: 来源文件 MinerU_markdown_202611270003853_b9f34771.md，第1章 史前时代（书名与出版信息未载）
    location: §最早的工具 ¶10
    doc_id: ch01
created: 2026-11-27
updated: 2026-11-27
aliases: [托姆森]
status: active
evidence_status: source_backed
confidence: medium
consensus: tentative
source_count: 1
process_ref: null
last_verified: null
review_due: null
disambiguation: 本卡是丹麦考古学家托姆森个人，不是三时代体系本身（另建 concept 卡）
links: []
location: null
tags: [史前, 考古学家, 三时代体系]
conflicts: []
change_log:
  - date: 2026-11-27
    note: 依据第1章 §最早的工具 ¶10 建卡；birth_death、nationality、occupation、active_period 四项均有源内直述，出生地与学历无据可录；name_en 照录原文括注，不据外部资料改写拼法
---

## 描述

**中文：** 丹麦考古学家，19 世纪初系统总结了石器、青铜、铁三个时代，目的是为不同地区、不同时代制造的史前古器物建立一套分类体系。

**English:** A Danish archaeologist who, early in the nineteenth century, systematically defined the three ages of stone, bronze and iron in order to create a classification system for prehistoric artefacts made in different regions and periods.

## 知识主体

**姓名**

| 字段 | 值 | 证据 |
|---|---|---|
| `name_original` | Jurgensen Thomsen | S1 §最早的工具 ¶10 |

**基本信息**

| 字段 | 值 | 证据 |
|---|---|---|
| `birth_death` | 1788—1865 年 | S1 §最早的工具 ¶10 |
| `nationality` | 丹麦 | S1 §最早的工具 ¶10 |
| `active_period` | 19 世纪初 | S1 §最早的工具 ¶10 |

**身份**

| 字段 | 值 | 证据 |
|---|---|---|
| `occupation` | 考古学家 | S1 §最早的工具 ¶10 |
| `expertise` | 考古学；史前古器物分类 | S1 §最早的工具 ¶10 |

**贡献**

| 字段 | 值 | 证据 |
|---|---|---|
| `contribution_scope` | 系统总结石器、青铜、铁三个时代；并为此建立一套为不同地区、不同时代制造的史前古器物分类的体系 | S1 §最早的工具 ¶10 |
| `major_contributions` | 以按年代顺序排列群组的方法，使器物可按工具制造的时代特征归类，并让人们更好地理解制造石器的人类及其祖先 | S1 §最早的工具 ¶10 |

**对象边界**

| 字段 | 值 | 证据 |
|---|---|---|
| `boundary_note` | 本卡是托姆森个人：三时代体系另建 concept 卡，体系的内容与分期不写成本人传记；源内只说威尔逊在丹麦国家博物馆模仿他的古器排列方式，未说他本人在该馆任职，机构关系只作关联、不写职务；原文括注拼作 Jurgensen Thomsen，本卡照录，不据外部资料改成通行拼法 | S1 §最早的工具 ¶10 |

## 来源语境

¶10 一段之内给全了本卡的主要字段：身份（丹麦考古学家）、生卒（1788—1865 年）、时代（19 世纪初）、行为（系统总结三个时代）与目的（为跨地区、跨时代的史前古器物建立分类体系）。同一段接着说这类体系「让他能够基于外观、材料和其他因素将相似的史前古器物联系起来」，以及「按年代顺序排列群组的方法」带来的两点作用——这是对方法的说明，不是对他其他著作或职务的陈述。

原文括注作 `Jurgensen Thomsen`，与通行的拼法不同。本卡按「原文括注照录」处理，`name_original` 与 `name_en` 都用原文写法，不改写、不并列第二拼法；这一点记在这里而不写进字段，是因为源内没有第二个拼法可并列。

## 关系

**与观念**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `introducer_of` | 三时代体系（`concepts/three-age-system.md`） | 石器时代是托姆森于 19 世纪初系统总结的三个时代之一，另两个是青铜时代和铁器时代 [S1 §最早的工具 ¶10] |

**与机构**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `associated_institution` | 丹麦国家博物馆（`institutions/national-museum-of-denmark.md`） | 威尔逊在丹麦国家博物馆模仿了托姆森的古器排列方式 [S1 §最早的工具 ¶10] |

## 验证状态

单源（S1 §最早的工具 ¶10），`evidence_status` 为 `source_backed`，`confidence` 为 `medium`：这是本批八张卡里唯一一张必填字段全部有据的卡。出生地、学历与训练、奖项与荣誉虽缺，但按契约属条件／可选字段，缺失不计缺口，故不降 `low`。

`medium` 而不是 `high`，是因为只有一个独立性分组：`high` 要求每条陈述都有 ≥2 个独立来源印证，本批语料只有一本书，这一档结构上不可达。

未解决：出生地；学历与师承；他任职的机构与职务（源内只由「威尔逊在丹麦国家博物馆模仿其排列方式」间接涉及该馆）；除三时代体系之外的其他工作；括注拼法与通行拼法的关系（源内不给，不作外部核对）。

## 参考文献

- 来源文件 `MinerU_markdown_202611270003853_b9f34771.md`，第1章 史前时代，「最早的工具」第 10 段。

<!-- ===== 文件：step3/build/units/persons/daniel-wilson.md　ku_id：units/persons/daniel-wilson ===== -->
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

<!-- ===== 文件：step3/build/units/persons/mumford.md　ku_id：units/persons/mumford ===== -->
---
title: 刘易斯·芒福德（Lewis Mumford）
name_en: Lewis Mumford
type: person
sub_type: theorist
role: actor
sources:
  - citation: 来源文件 MinerU_markdown_202611270003853_b9f34771.md，第1章 史前时代（书名与出版信息未载）
    location: §简介 ¶5
    doc_id: ch01
created: 2026-11-27
updated: 2026-11-27
aliases: [芒福德]
status: active
evidence_status: source_backed
confidence: low
consensus: tentative
source_count: 1
process_ref: null
last_verified: null
review_due: null
disambiguation: 本卡是刘易斯·芒福德个人，不是《人类进化过程》这本书（另建 publication 卡）
links: []
location: null
tags: [史前, 理论家, 文化与文明]
conflicts: []
change_log:
  - date: 2026-11-27
    note: 依据第1章 §简介 ¶5 建卡；源内只给著作与一处观点的转述，生卒、国籍、职业、活动时期、专业领域五项必填字段无据可录，留空不写「未载」；name_en 照原文括注 The Transformations of Man 的作者名为 Lewis Mumford，源内未出现该英文名
---

## 描述

**中文：** 在《人类进化过程》一书中把早期文明相关的活动视作文明的表现，并把文化定义为与组织化生活方式的分离。

**English:** The author who, in The Transformations of Man, treated the activities associated with early civilisation as the expression of civilisation, and defined culture as separation from an organised way of life.

## 知识主体

**贡献**

| 字段 | 值 | 证据 |
|---|---|---|
| `contribution_scope` | 提出文明与文化的区分：把早期文明相关的活动视作文明的表现，把文化定义为与组织化生活方式的分离；源内只转述这一处区分，未及其余学说 | S1 §简介 ¶5 |
| `major_contributions` | 在《人类进化过程》中把文化定义为与组织化生活方式的分离，而这种组织方式指狩猎者和采集者组成的小社会，这些小社会在石器时代定居生活开始前就已消亡 | S1 §简介 ¶5 |

**对象边界**

| 字段 | 值 | 证据 |
|---|---|---|
| `boundary_note` | 本卡是芒福德个人：《人类进化过程》另建 publication 卡，书的内容不整本并入本卡；源内只转述该书的一处区分，不据书名推断其余章节，也不把「文明」这一范畴写成他的发明；`name_en` 取自原文括注里的书名作者，源内未出现其英文名，故知识主体不设 `name_original` 行 | S1 §简介 ¶5 |

## 来源语境

¶5 提到芒福德只有一句，且整句是转述：他在《人类进化过程》里「将早期文明相关的活动视作文明的表现，将文化定义为与组织化生活方式的分离，这种组织方式指的是狩猎者和采集者组成的小社会，而这些小社会在石器时代定居生活开始前就已消亡」。本章借这一区分来界定「文明」一词的歧义，没有评价它，也没有引其他著作。

因此本卡只有两行陈述：能成立的是他做了什么区分，不能成立的是他是谁——源内既没有生卒、国籍，也没有称他「历史学家」或「社会学家」这类身份。`sub_type: theorist` 是准入台账给的类型判断，不是源内用词；本卡不把它写成 `occupation` 的值，宁可在必填字段上留缺口。

## 关系

**与出版物**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `author_of` | 《人类进化过程》（`publications/transformations-of-man.md`） | 刘易斯·芒福德在《人类进化过程》（The Transformations of Man）一书中将早期文明相关的活动视作文明的表现 [S1 §简介 ¶5] |

**与术语**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `associated_person` | 狩猎者和采集者（`terms/hunters-and-gatherers.md`） | 他把文化定义为与组织化生活方式的分离，那种组织方式是狩猎者和采集者组成的小社会 [S1 §简介 ¶5] |

## 验证状态

单源（S1 §简介 ¶5），`evidence_status` 为 `source_backed`，`confidence` 为 `low`：生卒、国籍、身份／职业、活动时期、专业领域五项必填字段无据可录，计五处软缺口。

未解决：他是谁——生卒、国籍、职业与活动时期全无；他的其他著作与主张；「文明／文化」这一区分是他首次提出还是转述他人（源内只说「在……一书中」，不给来源链）；`theorist` 这一子类在源内没有对应说法。

这张卡是本批信息量最薄的一张，建卡的价值不在内容而在两件事：一是把 ¶5 那句转述固定成可回查的陈述，二是把「只凭一句转述能建到什么程度」显式暴露出来——再补就得换来源，不是改判读能解决的。

## 参考文献

- 来源文件 `MinerU_markdown_202611270003853_b9f34771.md`，第1章 史前时代，「简介」第 5 段。

<!-- ===== 文件：step3/build/units/groups/arnhem-land-aboriginal-artists.md　ku_id：units/groups/arnhem-land-aboriginal-artists ===== -->
---
title: 阿纳姆地原住民艺术家（Aboriginal artists of Arnhem Land）
name_en: Aboriginal artists of Arnhem Land
type: group
sub_type: people
role: actor
sources:
  - citation: 来源文件 MinerU_markdown_202611270003853_b9f34771.md，第1章 史前时代（书名与出版信息未载）
    location: §洞穴和岩石绘画 ¶1
    doc_id: ch01
created: 2026-11-27
updated: 2026-11-27
aliases: [原住民艺术家]
status: active
evidence_status: source_backed
confidence: low
consensus: tentative
source_count: 1
process_ref: null
last_verified: null
review_due: null
disambiguation: 本卡是按地域与创作身份界定的群体，不是单个艺术家，也不是阿纳姆地这一地区
links: []
location: null
tags: [史前, 岩画, 群体]
conflicts: []
change_log:
  - date: 2026-11-27
    note: 依据第1章 §洞穴和岩石绘画 ¶1 建卡；源内只以「原住民艺术家们」这一合称指认，无自称、族名与人数，故 group_name_original 留空
---

## 描述

**中文：** 澳大利亚北部阿纳姆地的原住民艺术家群体，在本区域留下数百处岩画遗迹、上千幅图画，其中大多数是绘画。

**English:** The Aboriginal artists of Arnhem Land in northern Australia, to whom the region's several hundred rock-art sites and more than a thousand images — most of them paintings — are attributed.

## 知识主体

**名称**

| 字段 | 值 | 证据 |
|---|---|---|
| `group_name_zh` | 原住民艺术家（源内作「原住民艺术家们」） | S1 §洞穴和岩石绘画 ¶1 |

**归属与规模**

| 字段 | 值 | 证据 |
|---|---|---|
| `membership_rule` | 居于澳大利亚北部阿纳姆地的原住民，且以创作岩画为身份标记；源内只用「原住民艺术家们」这一合称，未给任何内部分层或入组标准 | S1 §洞穴和岩石绘画 ¶1 |

**分布与生计**

| 字段 | 值 | 证据 |
|---|---|---|
| `region` | 澳大利亚北部阿纳姆地 | S1 §洞穴和岩石绘画 ¶1 |

**表述与研究**

| 字段 | 值 | 证据 |
|---|---|---|
| `representation` | 以「原住民艺术家们创造的数百处遗迹、上千幅图画」这一区域计数出现，出自本章作者对考古发现的转述；未见其自称、族名、语言名或任何组织名称 | S1 §洞穴和岩石绘画 ¶1 |

**对象边界**

| 字段 | 值 | 证据 |
|---|---|---|
| `boundary_note` | 本卡是按地域与创作身份界定的群体：不是单个艺术家（另属 person 层），不是阿纳姆地这一地区（另建 place 卡），也不是岩画作品本身——源内未单独命名任何一处遗址或一幅图画，故无对应的 works 卡；「数百处遗迹、上千幅图画」是区域计数，不据此估算人数或户数 | S1 §洞穴和岩石绘画 ¶1 |

## 来源语境

¶1 提到这群人只有一句：「澳大利亚北部阿纳姆地的岩石艺术尤其丰富，在那里发现了原住民艺术家们创造的数百处遗迹，不夸张地说，包含上千幅图画，其中大多数都是绘画。」这句在本节里的作用是举例，用来支持「关于第一批岩画的时代和位置考古学界仍有争议」这一背景，不是对这群人的专题叙述。

因此本卡能写的只有三件事：他们居于何处（阿纳姆地）、被归为什么身份（原住民艺术家）、被归了什么作品（数百处遗迹、上千幅图画）。人数、语言、族属细分、创作年代、作画动机，源内一概没有。`membership_rule` 一行的措辞也因此偏窄——只写「地域 + 创作身份」，因为源内只给到这一层。

## 关系

**与地点**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `located_at` | 阿纳姆地（`places/arnhem-land.md`） | 澳大利亚北部阿纳姆地的岩石艺术尤其丰富，在那里发现了原住民艺术家们创造的数百处遗迹 [S1 §洞穴和岩石绘画 ¶1] |

## 验证状态

单源（S1 §洞穴和岩石绘画 ¶1），`evidence_status` 为 `source_backed`，`confidence` 为 `low`：`group_name_original` 一项必填字段无据可录，计一处软缺口。构成与规模、存续时段、生计、内部组织同缺，但按契约属条件字段，不计缺口。

未解决：这群人的自称与族属；人数与户数；语言；创作的具体年代（源内只给区域岩画的年代争议，不给阿纳姆地岩画的年代）；哪些图画属绘画、哪些属石刻（源内只说「大多数都是绘画」）；艺术家与作品之间的对应关系——没有一件作品被单独命名，所以本卡在关系层只有地点一条边。

## 参考文献

- 来源文件 `MinerU_markdown_202611270003853_b9f34771.md`，第1章 史前时代，「洞穴和岩石绘画」第 1 段。

<!-- ===== 文件：step3/build/units/publications/transformations-of-man.md　ku_id：units/publications/transformations-of-man ===== -->
---
title: 《人类进化过程》（The Transformations of Man）
name_en: The Transformations of Man
type: publication
sub_type: monograph
role: source_document
sources:
  - citation: 来源文件 MinerU_markdown_202611270003853_b9f34771.md，第1章 史前时代（书名与出版信息未载）
    location: §简介 ¶5
    doc_id: ch01
created: 2026-11-27
updated: 2026-11-27
aliases: [人类进化过程]
status: active
evidence_status: source_backed
confidence: low
consensus: tentative
source_count: 1
process_ref: null
last_verified: null
review_due: null
disambiguation: 本卡是芒福德的这本书，不是芒福德本人（另建 person 卡）
links: []
location: null
tags: [史前, 专著, 文化与文明]
conflicts: []
change_log:
  - date: 2026-11-27
    note: 依据第1章 §简介 ¶5 建卡；原题名照原文括注；出版者、出版地、出版年、语言、内容结构、接受情况六项必填字段无据可录，留空不写「未载」；「内容与论证」「接受与研究」两节按本章实况整节省略，仅留一处被转述的论点
---

## 描述

**中文：** 刘易斯·芒福德的专著。本章转述它的一处区分：把早期文明相关的活动视作文明的表现，把文化定义为与组织化生活方式的分离。

**English:** A monograph by Lewis Mumford. The chapter transmits one distinction from it: the activities associated with early civilisation are treated as the expression of civilisation, while culture is defined as separation from an organised way of life.

## 知识主体

**题名**

| 字段 | 值 | 证据 |
|---|---|---|
| `title_original` | The Transformations of Man | S1 §简介 ¶5 |

**内容与论证**

| 字段 | 值 | 证据 |
|---|---|---|
| `core_arguments` | 把早期文明相关的活动视作文明的表现；把文化定义为与组织化生活方式的分离，而那种组织方式指狩猎者和采集者组成的小社会，这些小社会在石器时代定居生活开始前就已消亡 | S1 §简介 ¶5 |

**对象边界**

| 字段 | 值 | 证据 |
|---|---|---|
| `bibliographic_boundary` | 源内只给书名（并附原题）、作者与一处论点的转述，未给出版者、版次、出版地、出版年与页码；本卡不据书名推断其余章节，也不与芒福德的其他著作合并；本章对它的用法是「借以界定文明的歧义」，不是整本评述 | S1 §简介 ¶5 |

## 来源语境

本章对这本书只有一句话，且是间接引述：¶5 说「刘易斯·芒福德在《人类进化过程》（The Transformations of Man）一书中将早期文明相关的活动视作文明的表现，将文化定义为与组织化生活方式的分离……」。「一书中」这个说法表明本章没有直接引文，也没有页码，所以本卡不设 `pages`、`edition` 一类字段。

**「内容与论证」「接受与研究」两节为什么这么薄。** 按出版物契约，这两节本该有内容结构、核心论点、方法、提出的概念与接受影响五项。本章只提供其中一项：一处被转述的论点。其余四项若强写，只能靠书名与作者声望推测——那正是本库明令禁止的做法（见 `43-hard-cases.md` 关于「出版物只有书目信息时整节省略」的判例）。故本卡只留 `core_arguments` 一行，其余留空，由 `confidence: low` 承担后果。

## 关系

**与人物**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `authored_by` | 刘易斯·芒福德（`persons/mumford.md`） | 刘易斯·芒福德在《人类进化过程》（The Transformations of Man）一书中将早期文明相关的活动视作文明的表现 [S1 §简介 ¶5] |

## 验证状态

单源（S1 §简介 ¶5），`evidence_status` 为 `source_backed`，`confidence` 为 `low`：出版者、出版地、出版年、语言、内容结构、接受与影响六项必填字段无据可录，计六处软缺口。版次、卷期、页数、标识符、方法、提出的概念六项条件字段同缺，按契约不计缺口。

未解决：出版信息全无（出版者、地点、年份、版次、语言）；全书结构与论证方法；「文化／文明」这一区分在书中的位置与上下文；出版后的接受与引用；原题是否即为初版题名。

## 参考文献

- 来源文件 `MinerU_markdown_202611270003853_b9f34771.md`，第1章 史前时代，「简介」第 5 段。

<!-- ===== 文件：step3/build/units/publications/world-history-a-new-perspective.md　ku_id：units/publications/world-history-a-new-perspective ===== -->
---
title: 《世界历史：新观点》（World History: A New Perspective）
name_en: World History: A New Perspective
type: publication
sub_type: monograph
role: source_document
sources:
  - citation: 来源文件 MinerU_markdown_202611270003853_b9f34771.md，第1章 史前时代（书名与出版信息未载）
    location: §文献综述 ¶3
    doc_id: ch01
created: 2026-11-27
updated: 2026-11-27
aliases: [世界历史：新观点]
status: active
evidence_status: source_backed
confidence: low
consensus: tentative
source_count: 1
process_ref: null
last_verified: null
review_due: null
disambiguation: 本卡是庞廷的这一本，与罗伯茨的《世界历史》是两本书，不合并
links: []
location: null
tags: [史前, 专著, 世界史叙事]
conflicts: []
change_log:
  - date: 2026-11-27
    note: 依据第1章 §文献综述 ¶3 建卡；源内只给作者、译名与原题，属书目级信息，出版信息与内容结构一概无据，「内容与论证」「接受与研究」两节整节省略
---

## 描述

**中文：** 克莱夫·庞廷的专著，本章把它列为「世界历史叙事的一个范例」，并说明借鉴了它的叙事框架。

**English:** A monograph by Clive Ponting, cited by the chapter as an example of world-history narrative whose framework the author drew on.

## 知识主体

**题名**

| 字段 | 值 | 证据 |
|---|---|---|
| `title_original` | World History: A New Perspective | S1 §文献综述 ¶3 |

**对象边界**

| 字段 | 值 | 证据 |
|---|---|---|
| `bibliographic_boundary` | 源内只给作者、译名与原题，并说明它是「世界历史叙事的一个范例」、其框架被本章借鉴；未给出版者、出版地、出版年、版次与页码。本卡不据题名推断其分期方案或史料范围，也不与罗伯茨的《世界历史》合并——两本在源内并列出现，是两个书目身份 | S1 §文献综述 ¶3 |

## 来源语境

本章对它只有半句：¶3 说「作为世界历史叙事的一个范例，我借鉴了克莱夫·庞廷（Clive Ponting）的《世界历史：新观点》（World History: A New Perspective）和 J. M. 罗伯茨（J. M. Roberts）的《世界历史》（History of the World）这两本书」。

这半句给的是三件事：作者、译名、原题；加一句用途（叙事范例、框架被借鉴）。它没有给任何具体主张，也没有给章节结构，所以本卡只有题名与书目边界两行陈述。

**「内容与论证」「接受与研究」两节为什么整节省略。** 源内没有可写的论点、方法或接受情况。按契约这两节各有必填字段，缺失照规矩留空并降 `confidence`，不靠题名补写。这两本书因此和上一张《人类进化过程》不同：那张至少有一处被转述的论点，这两张只有书目身份。

## 关系

**（暂无已建卡端点）**

本卡出边为空，是**已知的空缺，不是漏写**。源内点名了作者克莱夫·庞廷，但准入台账未把这位作者列为可建卡对象（本章对他只有姓名与一本书名，无任何关于其人的陈述），因此 `authored_by` 没有可指向的卡。等该作者在他章有实质陈述、按 `person` 建卡后，再补这一条边。

## 验证状态

单源（S1 §文献综述 ¶3），`evidence_status` 为 `source_backed`，`confidence` 为 `low`：出版者、出版地、出版年、语言、内容结构、核心论点、接受与影响七项必填字段无据可录，计七处软缺口。版次、卷期、页数、标识符、方法、提出的概念六项条件字段同缺，按契约不计缺口。

未解决：全部出版信息；全书的分期方案与论证方法；本章借鉴的是哪一部分框架（源内只说「一个范例」）；出版后的接受与引用；作者的身份与生平（台账未准入）。

## 参考文献

- 来源文件 `MinerU_markdown_202611270003853_b9f34771.md`，第1章 史前时代，「文献综述」第 3 段。

<!-- ===== 文件：step3/build/units/publications/world-history-roberts.md　ku_id：units/publications/world-history-roberts ===== -->
---
title: 《世界历史》（History of the World）
name_en: History of the World
type: publication
sub_type: monograph
role: source_document
sources:
  - citation: 来源文件 MinerU_markdown_202611270003853_b9f34771.md，第1章 史前时代（书名与出版信息未载）
    location: §文献综述 ¶3
    doc_id: ch01
created: 2026-11-27
updated: 2026-11-27
aliases: [世界历史]
status: active
evidence_status: source_backed
confidence: low
consensus: tentative
source_count: 1
process_ref: null
last_verified: null
review_due: null
disambiguation: 本卡是罗伯茨的这一本，与庞廷的《世界历史：新观点》是两本书，不合并
links: []
location: null
tags: [史前, 专著, 世界史叙事]
conflicts: []
change_log:
  - date: 2026-11-27
    note: 依据第1章 §文献综述 ¶3 建卡；源内只给作者、译名与原题，属书目级信息，出版信息与内容结构一概无据，「内容与论证」「接受与研究」两节整节省略
---

## 描述

**中文：** J. M. 罗伯茨的专著，本章把它与庞廷的那本并列，作为所借鉴的世界历史叙事范例。

**English:** A monograph by J. M. Roberts, cited alongside Ponting's book as an example of world-history narrative drawn on by the chapter.

## 知识主体

**题名**

| 字段 | 值 | 证据 |
|---|---|---|
| `title_original` | History of the World | S1 §文献综述 ¶3 |

**对象边界**

| 字段 | 值 | 证据 |
|---|---|---|
| `bibliographic_boundary` | 源内只给作者、译名与原题，与庞廷的《世界历史：新观点》并列，同被列为「世界历史叙事的一个范例」；未给出版者、出版地、出版年、版次与页码。本卡不据题名推断其分期方案或史料范围，也不因两书译名都含「世界历史」而合并为一个书目身份 | S1 §文献综述 ¶3 |

## 来源语境

本章对它同样只有半句，且与庞廷那本同处一句：「……我借鉴了克莱夫·庞廷（Clive Ponting）的《世界历史：新观点》（World History: A New Perspective）和 J. M. 罗伯茨（J. M. Roberts）的《世界历史》（History of the World）这两本书」。

需要注意：两本书的中译名都作「世界历史」，源内用括注的原题区分。本卡照录原题 `History of the World`，不把中译名当成唯一标识，也不与庞廷那本合并。

**「内容与论证」「接受与研究」两节为什么整节省略。** 源内没有给这本书的任何主张、方法或接受情况。按契约这两节各有必填字段，缺失照规矩留空并降 `confidence`。

## 关系

**（暂无已建卡端点）**

本卡出边为空，是**已知的空缺，不是漏写**。源内点名了作者 J. M. 罗伯茨，但准入台账未把这位作者列为可建卡对象（本章对他只有姓名与一本书名），因此 `authored_by` 没有可指向的卡。等该作者在他章有实质陈述、按 `person` 建卡后，再补这一条边。

## 验证状态

单源（S1 §文献综述 ¶3），`evidence_status` 为 `source_backed`，`confidence` 为 `low`：出版者、出版地、出版年、语言、内容结构、核心论点、接受与影响七项必填字段无据可录，计七处软缺口。版次、卷期、页数、标识符、方法、提出的概念六项条件字段同缺，按契约不计缺口。

未解决：全部出版信息；全书的分期方案与论证方法；本章借鉴的是哪一部分框架；出版后的接受与引用；与庞廷那本在叙述框架上的具体差别（源内只并列，不比较）；作者的身份与生平（台账未准入）。

## 参考文献

- 来源文件 `MinerU_markdown_202611270003853_b9f34771.md`，第1章 史前时代，「文献综述」第 3 段。
