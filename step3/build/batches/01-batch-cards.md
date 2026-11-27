# 第一批 10 张卡（第1章 史前时代）

按 `51b-catalog.json` 的 `to_build` 建卡：taxon 3 张、term 7 张（工业名 3 张 + 时期名 4 张）。
每张走完四步：卡片 → 9 列证据表 → 状态派生 → 机械门禁（G1–G13｜E1–E12｜S1–S6），错误 0、提示 0。

| # | 对象 | 卡 id | 类型/子类 | 陈述 | 证据 | evidence_status | confidence |
|---|---|---|---|---|---|---|---|
| 1 | 能人（Homo habilis） | `homo-habilis` | taxon/species | 6 | 5 | `source_backed` | `medium` |
| 2 | 智人（Homo sapiens） | `homo-sapiens` | taxon/species | 5 | 4 | `source_backed` | `low` |
| 3 | 穴居人（尼安德特人） | `homo-neanderthalensis` | taxon/subspecies | 6 | 5 | `source_backed` | `low` |
| 4 | 奥瑞纳（Aurignacian） | `aurignacian` | term/industry_name | 13 | 11 | `source_backed` | `medium` |
| 5 | 莫斯特（Mode 3） | `mousterian` | term/industry_name | 10 | 8 | `source_backed` | `low` |
| 6 | 绳文（Jomon） | `jomon` | term/industry_name | 13 | 11 | `source_backed` | `medium` |
| 7 | 石器时代 | `stone-age` | term/period_name | 9 | 7 | `source_backed` | `low` |
| 8 | 旧石器时代 | `paleolithic` | term/period_name | 10 | 8 | `source_backed` | `low` |
| 9 | 中石器时代 | `mesolithic` | term/period_name | 9 | 7 | `source_backed` | `low` |
| 10 | 新石器时代 | `neolithic` | term/period_name | 9 | 7 | `source_backed` | `low` |

逐字段的账在 `step6/build/62-status-report.md`，9 列证据表在 `step6/build/evidence/`。

<!-- ===== 文件：step3/build/units/taxons/homo-habilis.md　ku_id：units/taxons/homo-habilis ===== -->
---
title: 能人（Homo habilis）
name_en: Homo habilis
type: taxon
sub_type: species
role: subject
sources:
  - citation: 来源文件 MinerU_markdown_202611270003853_b9f34771.md，第1章 史前时代（书名与出版信息未载）
    location: §简介 ¶1；§最早的工具 ¶2
    doc_id: ch01
created: 2026-11-27
updated: 2026-11-27
aliases: []
status: active
evidence_status: source_backed
confidence: medium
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
    note: 依据第1章 §简介 ¶1 与 §最早的工具 ¶2 建卡；学名据括注
---

## 描述

**中文：** 生存在 260 万至 170 万年前旧石器时代早期的人科物种，被本书叙述为第一个工具制造者；与其及东非直立人、直立猿人相关的石器工具制造被称为奥杜韦文化。

**English:** A hominin species dated to 2.6–1.7 million years ago in the Lower Paleolithic, presented in this chapter as the first toolmaker; the stone industry associated with it and with East African Homo erectus is called the Oldowan.

## 知识主体

**名称**

| 字段 | 值 | 证据 |
|---|---|---|
| `taxon_name_original` | Homo habilis | S1 §简介 ¶1 |
| `taxon_name_zh` | 能人 | S1 §简介 ¶1 |

**基本信息**

| 字段 | 值 | 证据 |
|---|---|---|
| `rank` | 种（原文以「这一物种」指称） | S1 §简介 ¶1 |
| `existence_range` | 260 万年前至 170 万年前，旧石器时代早期 | S1 §简介 ¶1 |

**行为与技术证据**

| 字段 | 值 | 证据 |
|---|---|---|
| `behavior_evidence` | 被本书称为第一个工具制造者；与其相关的石器工具制造被考古学家称为奥杜韦文化，该文化得名于坦桑尼亚的奥杜韦峡谷 | S1 §简介 ¶1；§最早的工具 ¶2 |

**对象边界**

| 字段 | 值 | 证据 |
|---|---|---|
| `boundary_note` | 本卡是分类单元，不是某具化石个体，也不是「工具制造者」这一叙述角色；相关的石器工业建 term 卡，发现者建 person 卡 | S1 §简介 ¶1 |

## 来源语境

¶1 出现在全章开篇，用「被称为」引出中文名与括注学名，随后一句给出存续年代。原文没有给命名者、模式产地与体质特征，也没有讨论种属归属之争；本卡不补这些，缺项见「验证状态」。

## 关系

**与分类单元**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `predecessor_of` | 智人（`taxons/homo-sapiens.md`） | 人类祖先经石器时代的数个阶段逐渐进化成智人 [S1 §简介 ¶6] |

**与人物**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `associated_person` | 路易斯·利基（`persons/leakey.md`） | 与其相关的奥杜韦工具由利基在奥杜韦峡谷首次发现 [S1 §最早的工具 ¶2] |

## 验证状态

单源（S1 §简介 ¶1；§最早的工具 ¶2），`evidence_status` 为 `source_backed`。

未解决：源内未给命名者（authority）、地理分布与形态特征，三项均未录入而非标「未载」；学名只出现一次括注，未给命名年份。

## 参考文献

- 来源文件 `MinerU_markdown_202611270003853_b9f34771.md`，第1章 史前时代，「简介」第 1 段、「最早的工具」第 2 段。

<!-- ===== 文件：step3/build/units/taxons/homo-sapiens.md　ku_id：units/taxons/homo-sapiens ===== -->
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

<!-- ===== 文件：step3/build/units/taxons/homo-neanderthalensis.md　ku_id：units/taxons/homo-neanderthalensis ===== -->
---
title: 穴居人（Neanderthal）
name_en: Neanderthal
type: taxon
sub_type: subspecies
role: subject
sources:
  - citation: 来源文件 MinerU_markdown_202611270003853_b9f34771.md，第1章 史前时代（书名与出版信息未载）
    location: §最早的工具 ¶7
    doc_id: ch01
created: 2026-11-27
updated: 2026-11-27
aliases: [尼安德特人]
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
    note: 依据第1章 §最早的工具 ¶7 建卡；name_en 取通行名，源内作「穴居人」并称其为「现代人或智人的一个亚种群」，未给学名，故知识主体不设 taxon_name_original 行
---

## 描述

**中文：** 被本书称为现代人或智人一个亚种群的古人类，最初出现于 60 万至 35 万年前，与智人共存 10 余万年，至约 3 万年前消失；与莫斯特（Mode 3）类型及勒瓦卢瓦技术相关。

**English:** An archaic human described in this chapter as a subspecies of modern humans or Homo sapiens, first appearing 600,000–350,000 years ago, coexisting with Homo sapiens for over 100,000 years and disappearing about 30,000 years ago; associated with the Mousterian (Mode 3) industry and the Levallois technique.

## 知识主体

**名称**

| 字段 | 值 | 证据 |
|---|---|---|
| `taxon_name_zh` | 穴居人 | S1 §最早的工具 ¶7 |

**基本信息**

| 字段 | 值 | 证据 |
|---|---|---|
| `rank` | 亚种（原文作「现代人或智人的一个亚种群」） | S1 §最早的工具 ¶7 |
| `existence_range` | 最初出现于 60 万至 35 万年前，约在之后 22 万年才完全形成；与智人共存 10 余万年，至约 3 万年前消失 | S1 §最早的工具 ¶7 |

**行为与技术证据**

| 字段 | 值 | 证据 |
|---|---|---|
| `behavior_evidence` | 与莫斯特（Mode 3）类型相关，该类型由勒瓦卢瓦技术的复杂工序制作 | S1 §最早的工具 ¶7 |

**分类争议**

| 字段 | 值 | 证据 |
|---|---|---|
| `taxonomic_debate` | 阶元归属只有一句：现代人或智人的一个亚种群；源内未讨论是否独立成种，也未给学名 | S1 §最早的工具 ¶7 |

**对象边界**

| 字段 | 值 | 证据 |
|---|---|---|
| `boundary_note` | 本卡是分类单元，不是社会群体或文化；与智人分建两卡，共存关系写在关系节；莫斯特与勒瓦卢瓦各建 term／procedure 卡 | S1 §最早的工具 ¶7 |

## 来源语境

¶7 的叙述目的是交代 Mode 3 的制作者，因此穴居人只作为「谁做的」出场：年代给得很细（出现、完全形成、共存、消失四个节点），体质与分布一句未提。四个年代节点里，「之后的 220,000 年才完全形成」以「之后」承接前句，指的是最初出现之后的 22 万年，本卡照此理解并在值中保留原表述。

## 关系

**与分类单元**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `part_of` | 智人（`taxons/homo-sapiens.md`） | 穴居人是现代人或智人的一个亚种群 [S1 §最早的工具 ¶7] |

**与技术**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `uses_procedure` | 勒瓦卢瓦技术（`procedures/levallois.md`） | 这种技术与穴居人有关 [S1 §最早的工具 ¶7] |

## 验证状态

单源（S1 §最早的工具 ¶7），`evidence_status` 为 `source_backed`，`confidence` 为 `low`：源内未给学名，`taxon_name_original` 无据可录，计一处软缺口。

未解决：学名、体质特征、地理分布三项源内均无；「完全形成」的时点只有相对表述，未折成绝对年代。

## 参考文献

- 来源文件 `MinerU_markdown_202611270003853_b9f34771.md`，第1章 史前时代，「最早的工具」第 7 段。

<!-- ===== 文件：step3/build/units/terms/aurignacian.md　ku_id：units/terms/aurignacian ===== -->
---
title: 奥瑞纳（Aurignacian）
name_en: Aurignacian
type: term
sub_type: industry_name
role: subject
sources:
  - citation: 来源文件 MinerU_markdown_202611270003853_b9f34771.md，第1章 史前时代（书名与出版信息未载）
    location: §最早的工具 ¶8；图1.03 图注
    doc_id: ch01
created: 2026-11-27
updated: 2026-11-27
aliases: [奥瑞纳文化, 奥瑞纳期]
status: active
evidence_status: source_backed
confidence: medium
consensus: tentative
source_count: 1
process_ref: null
last_verified: null
review_due: null
disambiguation: null
links: []
location: null
tags: [史前, 石器, 考古学文化]
conflicts: []
change_log:
  - date: 2026-11-27
    note: 依据第1章 §最早的工具 ¶8 建卡；正文年代与图1.03 图注口径不一致，已在「来源语境」并列记录
---

## 描述

**中文：** 与 Mode 4 工具相关的考古学文化，分布于 47,000 至 41,000 年前的欧洲和西南亚，代表器物是用精制岩心打造的长火石刀与骨、鹿角制工具，由迁徙至欧洲的智人制造，得名于法国南部村庄奥瑞纳克。

**English:** The archaeological culture associated with Mode 4 tools in Europe and southwest Asia between 47,000 and 41,000 years ago, represented by long flint blades struck from prepared cores and by tools of worked bone or antler; it was made by Homo sapiens migrating into Europe and is named after the village of Aurignac in southern France.

## 知识主体

**名称**

| 字段 | 值 | 证据 |
|---|---|---|
| `term_original` | Aurignacian | S1 §最早的工具 ¶8 |
| `term_original_language` | 英语（据括注原文） | S1 §最早的工具 ¶8 |
| `term_zh` | 奥瑞纳 | S1 §最早的工具 ¶8 |
| `translation_status` | confirmed | S1 §最早的工具 ¶8 |
| `translation_note` | 源内作「奥瑞纳（Aurignacian）文化」，另处作「奥瑞纳期」；括注与中文一一对应，未出现第二种译法 | S1 §最早的工具 ¶8 |

**基本信息**

| 字段 | 值 | 证据 |
|---|---|---|
| `definition` | 与 Mode 4 工具相关的考古学文化，代表器物为精制岩心打造的长火石刀及骨、鹿角制工具 | S1 §最早的工具 ¶8 |
| `scope_note` | 分布于欧洲与西南亚；由那段时期迁徙到欧洲的智人制造 | S1 §最早的工具 ¶8 |
| `time_range` | 47,000 至 41,000 年前 | S1 §最早的工具 ¶8 |
| `characteristics` | 用精制岩心而非粗糙鳞片石打造长火石刀；另有骨头或鹿角制成的工具；伴出项链、手镯与象牙珠 | S1 §最早的工具 ¶8 |
| `etymology` | 命名源于其最早发现于法国南部的村庄奥瑞纳克 | S1 §最早的工具 ¶8 |

**历史用法**

| 字段 | 值 | 证据 |
|---|---|---|
| `usage_history` | 由迁徙至欧洲的智人制造；其工具所表现的自我意识水平被用来区分智人与早期物种及亚种群 | S1 §最早的工具 ¶8 |

**概念辨析**

| 字段 | 值 | 证据 |
|---|---|---|
| `distinctions` | 与莫斯特（Mode 3）相比以精制岩心取代粗糙鳞片石；编号 Mode 4，与 Mode 1—3、Mode 5 同列石器时代工具制造的五阶段体系 | S1 §最早的工具 ¶8 |

**对象边界**

| 字段 | 值 | 证据 |
|---|---|---|
| `boundary_note` | 本卡是考古学文化／工业名，不是单件器物（图1.03 另建 work 卡），也不是「奥瑞纳期」这一时段名 | S1 §最早的工具 ¶8 |

## 来源语境

¶8 是本卡唯一来源段。段内给了两个年代口径：正文作「47,000到41,000年前」，同页图1.03 图注作「公元前37,000至公元前28,000年间」。两者相差约七千年，本卡 `time_range` 取正文，图注口径不并入；这一分歧没有被来源调和，本卡也不替它调和。

## 关系

**与分类单元**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `created_by` | 智人（`taxons/homo-sapiens.md`） | 在那段时期迁徙到欧洲的智人制造了这些工具 [S1 §最早的工具 ¶8] |

**与术语**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `successor_of` | 莫斯特（`terms/mousterian.md`） | Mode 3 之后为 Mode 4，Mode 4 与奥瑞纳文化有关 [S1 §最早的工具 ¶7–8] |
| `part_of` | Mode 1—Mode 5（`terms/mode-1-to-mode-5.md`） | Mode 4 工具与 47,000 到 41,000 年前欧洲和西南亚的奥瑞纳文化有关 [S1 §最早的工具 ¶8] |

**与地点**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `named_after` | 奥瑞纳克村（`places/aurignac.md`，待建） | 对奥瑞纳期的命名源于其最早发现于法国南部的村庄奥瑞纳克 [S1 §最早的工具 ¶8] |

**与作品**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `exemplified_by` | 图1.03 奥瑞纳 Mode 4 长火石刀（`works/ch01-fig03-bce37000.md`） | 图1.03 即奥瑞纳 Mode 4 工具 [S1 §最早的工具 ¶8；图1.03 图注] |

## 验证状态

单源（S1 §最早的工具 ¶8；图1.03 图注），`evidence_status` 为 `source_backed`，`confidence` 为 `medium`：名称与器物组合字段齐备，未闭合字段为零。

**规则空白（照实记）**：正文与图注的年代相差约七千年，但现行 `confidence` 只算「空字段、未核值、未决判读」，来源内部冲突不在其列，所以这里不降级。冲突记在「来源语境」，不改判读、不改值。

未解决：正文与图注年代相差约七千年；源内未给该文化的结束年代、分布边界与地层序列。

## 参考文献

- 来源文件 `MinerU_markdown_202611270003853_b9f34771.md`，第1章 史前时代，「最早的工具」第 8 段；图1.03 图注。

<!-- ===== 文件：step3/build/units/terms/mousterian.md　ku_id：units/terms/mousterian ===== -->
---
title: 莫斯特（Mousterian）
name_en: Mousterian
type: term
sub_type: industry_name
role: subject
sources:
  - citation: 来源文件 MinerU_markdown_202611270003853_b9f34771.md，第1章 史前时代（书名与出版信息未载）
    location: §最早的工具 ¶7
    doc_id: ch01
created: 2026-11-27
updated: 2026-11-27
aliases: [莫斯特类型, Mode 3]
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
tags: [史前, 石器, 考古学文化]
conflicts: []
change_log:
  - date: 2026-11-27
    note: 依据第1章 §最早的工具 ¶7 建卡；Mode 3 是编号不是译名，记入 aliases 与 translation_note
---

## 描述

**中文：** 由阿舍利石器演变而来的石器类型，编号 Mode 3，以勒瓦卢瓦技术的复杂工序为特征——把鳞片石石芯像龟甲一样通体磨光；该技术与穴居人有关。

**English:** A stone-tool type evolved from the Acheulean and designated Mode 3, characterised by the complex Levallois technique, in which a flake core is dressed all over like a tortoise shell; the technique is associated with the Neanderthals.

## 知识主体

**名称**

| 字段 | 值 | 证据 |
|---|---|---|
| `term_original` | Mousterian | S1 §最早的工具 ¶7 |
| `term_original_language` | 英语（据括注原文） | S1 §最早的工具 ¶7 |
| `term_zh` | 莫斯特 | S1 §最早的工具 ¶7 |
| `translation_status` | confirmed | S1 §最早的工具 ¶7 |
| `translation_note` | 源内作「莫斯特（Mousterian）类型」，并以「Mode 3」作同义编号；编号是体系档位，不是译名 | S1 §最早的工具 ¶7 |

**基本信息**

| 字段 | 值 | 证据 |
|---|---|---|
| `definition` | 由阿舍利石器演变而来的石器类型，特点是使用勒瓦卢瓦技术的复杂工序 | S1 §最早的工具 ¶7 |
| `characteristics` | 一种系统的方法，能把鳞片石石芯像龟甲一样通体磨光 | S1 §最早的工具 ¶7 |

**历史用法**

| 字段 | 值 | 证据 |
|---|---|---|
| `usage_history` | 制作者为穴居人；该类型由阿舍利石器演变而来 | S1 §最早的工具 ¶7 |

**概念辨析**

| 字段 | 值 | 证据 |
|---|---|---|
| `distinctions` | 与阿舍利（Mode 2）相比，其特点是以勒瓦卢瓦技术制作；在五阶段体系中编号 Mode 3，居奥杜韦（Mode 1）、阿舍利（Mode 2）之后，奥瑞纳（Mode 4）之前 | S1 §最早的工具 ¶7 |

**对象边界**

| 字段 | 值 | 证据 |
|---|---|---|
| `boundary_note` | 本卡是石器类型名，不是勒瓦卢瓦技术本身（procedure 另建卡），也不是穴居人（taxon 另建卡）；Mode 3 是别名不是独立对象 | S1 §最早的工具 ¶7 |

## 来源语境

¶7 是从「石器时代还有另外三种工具制造的技术」起头的总述段，莫斯特在其中占三句：定义（由阿舍利演变）、工艺（勒瓦卢瓦）、制作者（穴居人）。原文没有给年代、地域与器物组合，这些缺项本卡不补。段末四句转而讲穴居人与智人的共存年代，属 taxon 卡的内容。

## 关系

**与术语**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `successor_of` | 阿舍利（`terms/acheulean.md`） | 由阿舍利石器演变而来 [S1 §最早的工具 ¶7] |
| `predecessor_of` | 奥瑞纳（`terms/aurignacian.md`） | Mode 3 之后为 Mode 4，Mode 4 与奥瑞纳文化有关 [S1 §最早的工具 ¶7–8] |
| `part_of` | Mode 1—Mode 5（`terms/mode-1-to-mode-5.md`） | Mode 3，亦即莫斯特类型 [S1 §最早的工具 ¶7] |

**与技术**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `uses_procedure` | 勒瓦卢瓦技术（`procedures/levallois.md`） | 其特点是由一种被称为勒瓦卢瓦技术的复杂工序制作而成 [S1 §最早的工具 ¶7] |

**与分类单元**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `created_by` | 穴居人（`taxons/homo-neanderthalensis.md`） | 这种技术与穴居人有关 [S1 §最早的工具 ¶7] |

## 验证状态

单源（S1 §最早的工具 ¶7），`evidence_status` 为 `source_backed`，`confidence` 为 `low`：`scope_note` 未录（源内无地域陈述），计一处软缺口。

未解决：源内未给莫斯特的独立年代，`time_range` 未录（若填「未载」会把整卡压到 `unverified`，故留空并按缺口计）；地域、器物组合、命名来源三项源内亦无。

## 参考文献

- 来源文件 `MinerU_markdown_202611270003853_b9f34771.md`，第1章 史前时代，「最早的工具」第 7 段。

<!-- ===== 文件：step3/build/units/terms/jomon.md　ku_id：units/terms/jomon ===== -->
---
title: 绳文（Jomon）
name_en: Jomon
type: term
sub_type: industry_name
role: subject
sources:
  - citation: 来源文件 MinerU_markdown_202611270003853_b9f34771.md，第1章 史前时代（书名与出版信息未载）
    location: §最早的工具 ¶15；图1.05 图注
    doc_id: ch01
created: 2026-11-27
updated: 2026-11-27
aliases: [绳文文化, 绳文时代]
status: active
evidence_status: source_backed
confidence: medium
consensus: tentative
source_count: 1
process_ref: null
last_verified: null
review_due: null
disambiguation: null
links: []
location: null
tags: [史前, 陶器, 考古学文化]
conflicts: []
change_log:
  - date: 2026-11-27
    note: 依据第1章 §最早的工具 ¶15 与图1.05 图注建卡；兼指文化与时期，sub_type 取考古学文化，时期义写进 scope_note
---

## 描述

**中文：** 日本以绳文陶器为标志的早期文化，早期陶器样本的年代约当公元前 12000 至公元前 300 年，被普遍认为是世界上最古老的陶器之一；常见装饰为绳子按压形成的图案。

**English:** An early Japanese culture marked by Jomon pottery, whose early samples date to roughly 12,000–300 BCE and are widely regarded as among the world's oldest ceramics; the usual decoration consists of patterns pressed with cord.

## 知识主体

**名称**

| 字段 | 值 | 证据 |
|---|---|---|
| `term_original` | Jomon | S1 §最早的工具 ¶15 |
| `term_original_language` | 日语（罗马字，据括注原文） | S1 §最早的工具 ¶15 |
| `term_zh` | 绳文 | S1 §最早的工具 ¶15 |
| `translation_status` | confirmed | S1 §最早的工具 ¶15 |
| `translation_note` | 源内作「绳文（Jomon）时代」「绳文文化」「绳文陶罐」；本卡取考古学文化义，时期义写进 `scope_note` | S1 §最早的工具 ¶15 |

**基本信息**

| 字段 | 值 | 证据 |
|---|---|---|
| `definition` | 日本以绳文陶器为标志的早期文化，陶器样本被普遍认为是世界上最古老的陶器之一 | S1 §最早的工具 ¶15 |
| `scope_note` | 兼指文化与时期：源内以「绳文时代」指相应时段，以「绳文文化时期」指文化所属阶段 | S1 §最早的工具 ¶15；图1.05 图注 |
| `time_range` | 约公元前 12000 年至公元前 300 年（据早期陶器样本的年代） | S1 §最早的工具 ¶15 |
| `characteristics` | 陶器常用绳子按压形成图案；罐的基本形式保持直立而表现形式多样；重复几何图形可能仅有装饰功能 | S1 §最早的工具 ¶15 |

**历史用法**

| 字段 | 值 | 证据 |
|---|---|---|
| `earliest_use` | 其早期陶器样本被普遍认为是世界上最古老的陶器之一 | S1 §最早的工具 ¶15 |
| `usage_history` | 绳文陶罐代表早期工艺而非工具制造：器皿设计生成了一种物的恒定形态，是对黏土这一材料的成功运用 | S1 §最早的工具 ¶15 |

**概念辨析**

| 字段 | 值 | 证据 |
|---|---|---|
| `distinctions` | 与矛、弓箭、扁斧不同，陶罐不是人类行动的延伸，而是装盛器皿，其用途在找到泥土制造技术前就已构想好 | S1 §最早的工具 ¶15 |

**对象边界**

| 字段 | 值 | 证据 |
|---|---|---|
| `boundary_note` | 本卡是考古学文化名，不是「绳文时代」这一时段（period_name 另建卡），也不是单件陶器（图1.05 另建 work 卡） | S1 §最早的工具 ¶15 |

## 来源语境

¶15 讲陶器，绳文在其中承担两件事：一是给陶器史一个早期样本的坐标（公元前约 12000—前 300 年），二是提供「工艺而非工具制造」的例证。原文把陶器史的起点推得更早（湖南 18000 年前的陶片），所以绳文的年代只是样本年代，不是陶器起源年代。

## 关系

**与作品**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `exemplified_by` | 图1.05 陶制炊具（`works/ch01-fig05-bce5000.md`） | 图1.05 为早期绳文文化时期的陶制炊具 [S1 图1.05 图注] |

**与材料**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `uses_procedure` | 陶器制作（`procedures/pottery.md`，待建） | 该器皿设计生成了一种物的恒定形态，这是对黏土这一材料的成功运用 [S1 §最早的工具 ¶15] |

## 验证状态

单源（S1 §最早的工具 ¶15；图1.05 图注），`evidence_status` 为 `source_backed`。

未解决：年代区间只是陶器样本的年代，文化与时代的起止未分别给出；「绳文」一名的由来（是否即绳压纹样）源内未讲，`etymology` 未录。

## 参考文献

- 来源文件 `MinerU_markdown_202611270003853_b9f34771.md`，第1章 史前时代，「最早的工具」第 15 段；图1.05 图注。

<!-- ===== 文件：step3/build/units/terms/stone-age.md　ku_id：units/terms/stone-age ===== -->
---
title: 石器时代（Stone Age）
name_en: Stone Age
type: term
sub_type: period_name
role: subject
sources:
  - citation: 来源文件 MinerU_markdown_202611270003853_b9f34771.md，第1章 史前时代（书名与出版信息未载）
    location: §简介 ¶5；§最早的工具 ¶10–11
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
disambiguation: null
links: []
location: null
tags: [史前, 分期的单位]
conflicts: []
change_log:
  - date: 2026-11-27
    note: 依据第1章 §简介 ¶5 与 §最早的工具 ¶10–11 建卡；name_en 取通行英文名，源内未出现原文名，故知识主体不设 term_original 行
---

## 描述

**中文：** 以石头、青铜、铁三种原料划分的三时代体系中的第一个时代，由丹麦考古学家托姆森于 19 世纪初系统总结，内部再分为旧石器、中石器、新石器三段。

**English:** The first of the three ages distinguished by the use of stone, bronze and iron, systematised by the Danish archaeologist Thomsen in the early nineteenth century and internally divided into the Paleolithic, Mesolithic and Neolithic.

## 知识主体

**名称**

| 字段 | 值 | 证据 |
|---|---|---|
| `term_zh` | 石器时代 | S1 §最早的工具 ¶10 |
| `translation_note` | 源内只出现中文名，未给原文名；本卡不按英文回填 `term_original`，name_en 为通行英文名 | S1 §最早的工具 ¶10 |

**基本信息**

| 字段 | 值 | 证据 |
|---|---|---|
| `definition` | 托姆森系统总结的三个时代之一，另两个时代是青铜时代和铁器时代 | S1 §最早的工具 ¶10 |
| `scope_note` | 其结束在时间上大致与可称为「文明」社会的出现一致 | S1 §简介 ¶5 |
| `time_range` | 内部三分：旧石器时代 200 万年前至公元前 10000 年；中石器时代 公元前 10000 至前 7000 年；新石器时代 公元前 7000 至前 2300 年 | S1 §最早的工具 ¶11 |
| `characteristics` | 以石制工具为标志；持续时间比其后两个时代长很多 | S1 §最早的工具 ¶11 |

**历史用法**

| 字段 | 值 | 证据 |
|---|---|---|
| `usage_history` | 托姆森用它为不同地区、不同时代制造的史前古器物分类，并依年代顺序排列群组 | S1 §最早的工具 ¶10 |

**概念辨析**

| 字段 | 值 | 证据 |
|---|---|---|
| `distinctions` | 与青铜时代、铁器时代并列而非包含；三者以原料划分，石器时代居首 | S1 §最早的工具 ¶10 |

**对象边界**

| 字段 | 值 | 证据 |
|---|---|---|
| `boundary_note` | 本卡是时代总名，三个子时段各建卡；它也不是「史前」这一更大范畴，后者还含青铜与铁器时代 | S1 §最早的工具 ¶10–11 |

## 来源语境

¶10 讲三时代体系的由来与用途，¶11 讲石器时代内部为什么再分三段。原文对「石器时代」本身没有单句定义，本卡的 `definition` 由 ¶10 首句改写而来，`time_range` 由 ¶11 三个分段合成，两处都不是原文字面但都可逐句回查。

## 关系

**与术语**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `includes_unit` | 旧石器时代（`terms/paleolithic.md`） | 学者将石器时代进一步划分为三个部分，即旧石器时代、中石器时代和新石器时代 [S1 §最早的工具 ¶11] |
| `includes_unit` | 中石器时代（`terms/mesolithic.md`） | 同上，三段之首为中石器时代 [S1 §最早的工具 ¶11] |
| `includes_unit` | 新石器时代（`terms/neolithic.md`） | 同上，三段之末为新石器时代 [S1 §最早的工具 ¶11] |

**与概念**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `part_of` | 三时代体系（`concepts/three-age-system.md`） | 石器时代是托姆森系统总结的三个时代之一 [S1 §最早的工具 ¶10] |

## 验证状态

单源（S1 §简介 ¶5；§最早的工具 ¶10–11），`evidence_status` 为 `source_backed`，`confidence` 为 `low`：源内未给原文名，`term_original`、`term_original_language`、`translation_status` 三项无据可录，按缺口规则计三处软缺口。

未解决：原文名、三时代体系的提出年份与影响史三项源内均未给；`time_range` 是三个分段的合成，源内没有把 200 万年前至公元前 2300 年作为一个整段写过。

## 参考文献

- 来源文件 `MinerU_markdown_202611270003853_b9f34771.md`，第1章 史前时代，「简介」第 5 段、「最早的工具」第 10–11 段。

<!-- ===== 文件：step3/build/units/terms/paleolithic.md　ku_id：units/terms/paleolithic ===== -->
---
title: 旧石器时代（Paleolithic）
name_en: Paleolithic
type: term
sub_type: period_name
role: subject
sources:
  - citation: 来源文件 MinerU_markdown_202611270003853_b9f34771.md，第1章 史前时代（书名与出版信息未载）
    location: §简介 ¶1；§最早的工具 ¶11–12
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
disambiguation: null
links: []
location: null
tags: [史前, 分期的单位]
conflicts: []
change_log:
  - date: 2026-11-27
    note: 依据第1章 §简介 ¶1 与 §最早的工具 ¶11–12 建卡；name_en 取通行英文名，源内未出现原文名，故知识主体不设 term_original 行
---

## 描述

**中文：** 石器时代三段中的第一段，从 200 万年前延伸到公元前 10000 年，内部又分早期、中期和晚期；第一个工具制造者「能人」生存在其早期。

**English:** The first of the three divisions of the Stone Age, running from two million years ago to 10,000 BCE and itself divided into Lower, Middle and Upper phases; the first toolmaker, Homo habilis, lived in its Lower phase.

## 知识主体

**名称**

| 字段 | 值 | 证据 |
|---|---|---|
| `term_zh` | 旧石器时代 | S1 §最早的工具 ¶11 |
| `translation_note` | 源内只出现中文名，未给原文名；本卡不按英文回填 `term_original`，name_en 为通行英文名 | S1 §最早的工具 ¶11 |

**基本信息**

| 字段 | 值 | 证据 |
|---|---|---|
| `definition` | 石器时代三段中的第一段，内部又分为早期、中期和晚期 | S1 §最早的工具 ¶11 |
| `scope_note` | 与中石器时代、新石器时代合为石器时代三分；各地时段延续数千年，社会与科技特点各不相同 | S1 §最早的工具 ¶11 |
| `time_range` | 200 万年前至公元前 10000 年 | S1 §最早的工具 ¶11 |
| `characteristics` | 内部再分早期、中期与晚期三个相位 | S1 §最早的工具 ¶11 |

**历史用法**

| 字段 | 值 | 证据 |
|---|---|---|
| `earliest_use` | 第一个工具制造者「能人」生存在旧石器时代早期 | S1 §简介 ¶1 |
| `usage_history` | 旧石器时代晚期已经存在一些分散的定居者，故第一个定居社会不始于新石器时代 | S1 §最早的工具 ¶12 |

**概念辨析**

| 字段 | 值 | 证据 |
|---|---|---|
| `distinctions` | 与中石器时代以公元前 10000 年为界，起点上溯至 200 万年前，是三段中最早也最长的一段 | S1 §最早的工具 ¶11 |

**对象边界**

| 字段 | 值 | 证据 |
|---|---|---|
| `boundary_note` | 本卡是石器时代三段中的第一段，不是整个石器时代；早期／中期／晚期是其内部相位，不另建卡 | S1 §最早的工具 ¶11 |

## 来源语境

¶11 是石器时代内部三分的总述段，旧石器时代在其中只占两句：起止年代与内部三分。¶12 补了一句「旧石器时代晚期已有分散定居者」，用来纠正「定居始于新石器」的直觉。原文没有给该段的石器技术特征，`characteristics` 因此只写内部相位，不写工艺。

## 关系

**与术语**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `part_of` | 石器时代（`terms/stone-age.md`） | 学者将石器时代进一步划分为三个部分，即旧石器时代、中石器时代和新石器时代 [S1 §最早的工具 ¶11] |
| `predecessor_of` | 中石器时代（`terms/mesolithic.md`） | 旧石器时代从 200 万年前延伸到公元前 10000 年，中石器时代自公元前 10000 年起 [S1 §最早的工具 ¶11] |

## 验证状态

单源（S1 §简介 ¶1；§最早的工具 ¶11–12），`evidence_status` 为 `source_backed`，`confidence` 为 `low`：源内未给原文名，`term_original`、`term_original_language`、`translation_status` 三项无据可录，计三处软缺口。

未解决：原文名与早／中／晚三期的各自年代源内均未给；「200 万年前」与其他段落的 260 万年（能人存续起点）不是同一口径，本卡不调和。

## 参考文献

- 来源文件 `MinerU_markdown_202611270003853_b9f34771.md`，第1章 史前时代，「简介」第 1 段、「最早的工具」第 11–12 段。

<!-- ===== 文件：step3/build/units/terms/mesolithic.md　ku_id：units/terms/mesolithic ===== -->
---
title: 中石器时代（Mesolithic）
name_en: Mesolithic
type: term
sub_type: period_name
role: subject
sources:
  - citation: 来源文件 MinerU_markdown_202611270003853_b9f34771.md，第1章 史前时代（书名与出版信息未载）
    location: §最早的工具 ¶11；¶13；¶15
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
disambiguation: null
links: []
location: null
tags: [史前, 分期的单位]
conflicts: []
change_log:
  - date: 2026-11-27
    note: 依据第1章 §最早的工具 ¶11、¶13、¶15 建卡；name_en 取通行英文名，源内未出现原文名，故知识主体不设 term_original 行
---

## 描述

**中文：** 石器时代三段中的中段，公元前 10000 年至公元前 7000 年；上承旧石器时代，下接新石器时代。源内关于该段自身的陈述很少，只在与扁斧、陶器的关系中被提及。

**English:** The middle of the three divisions of the Stone Age, from 10,000 to 7,000 BCE, following the Paleolithic and preceding the Neolithic; the chapter says little about the period itself and mentions it mainly in connection with the adze and with pottery.

## 知识主体

**名称**

| 字段 | 值 | 证据 |
|---|---|---|
| `term_zh` | 中石器时代 | S1 §最早的工具 ¶11 |
| `translation_note` | 源内只出现中文名，未给原文名；本卡不按英文回填 `term_original`，name_en 为通行英文名 | S1 §最早的工具 ¶11 |

**基本信息**

| 字段 | 值 | 证据 |
|---|---|---|
| `definition` | 石器时代三段中的第二段，介于旧石器时代与新石器时代之间 | S1 §最早的工具 ¶11 |
| `scope_note` | 与旧石器、新石器合为石器时代三分；各地时段延续数千年，社会与科技特点各不相同 | S1 §最早的工具 ¶11 |
| `time_range` | 公元前 10000 年至公元前 7000 年 | S1 §最早的工具 ¶11 |
| `characteristics` | 源内只给两条间接特征：扁斧自中石器时代后期一直被使用；陶器史与中石器时代、新石器时代紧密相关 | S1 §最早的工具 ¶13；¶15 |

**历史用法**

| 字段 | 值 | 证据 |
|---|---|---|
| `usage_history` | 中欧的扁斧从中石器时代后期一直被使用，后期并未随该段结束而中断 | S1 §最早的工具 ¶13 |

**概念辨析**

| 字段 | 值 | 证据 |
|---|---|---|
| `distinctions` | 与旧石器时代以公元前 10000 年为界，与新石器时代以公元前 7000 年为界，是三段中唯一两端都由相邻段界定的时段 | S1 §最早的工具 ¶11 |

**对象边界**

| 字段 | 值 | 证据 |
|---|---|---|
| `boundary_note` | 本卡是时段名，不是文化名；源内未给该时段特有的器物组合或技术标志，`characteristics` 只登记间接关联 | S1 §最早的工具 ¶11 |

## 来源语境

¶11 给年代，¶13 与 ¶15 都只是顺带提到：讲扁斧时说它从中石器时代后期起沿用，讲陶器时说陶器史与该段紧密相关。原文没有给中石器的定义性特征（如细石器、食物加工），本卡不补。

## 关系

**与术语**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `part_of` | 石器时代（`terms/stone-age.md`） | 学者将石器时代进一步划分为三个部分，即旧石器时代、中石器时代和新石器时代 [S1 §最早的工具 ¶11] |
| `successor_of` | 旧石器时代（`terms/paleolithic.md`） | 中石器时代是从公元前 10000 年到公元前 7000 年 [S1 §最早的工具 ¶11] |
| `predecessor_of` | 新石器时代（`terms/neolithic.md`） | 新石器时代为公元前 7000 年到公元前 2300 年 [S1 §最早的工具 ¶11] |

## 验证状态

单源（S1 §最早的工具 ¶11、¶13、¶15），`evidence_status` 为 `source_backed`，`confidence` 为 `low`：源内未给原文名，三项名称字段无据可录；且该段的 `characteristics` 只能写间接关联，本身接近空值。

未解决：该段的定义性技术与器物组合源内未给；原文名、地域差异亦无。这一张是十张里信息量最薄的，建卡的价值在于占位与暴露缺口，不在于内容。

## 参考文献

- 来源文件 `MinerU_markdown_202611270003853_b9f34771.md`，第1章 史前时代，「最早的工具」第 11、13、15 段。

<!-- ===== 文件：step3/build/units/terms/neolithic.md　ku_id：units/terms/neolithic ===== -->
---
title: 新石器时代（Neolithic）
name_en: Neolithic
type: term
sub_type: period_name
role: subject
sources:
  - citation: 来源文件 MinerU_markdown_202611270003853_b9f34771.md，第1章 史前时代（书名与出版信息未载）
    location: §简介 ¶4；§最早的工具 ¶11–13；¶15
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
disambiguation: null
links: []
location: null
tags: [史前, 分期的单位, 定居与农业]
conflicts: []
change_log:
  - date: 2026-11-27
    note: 依据第1章 §简介 ¶4 与 §最早的工具 ¶11–13、¶15 建卡；name_en 取通行英文名，源内未出现原文名，故知识主体不设 term_original 行
---

## 描述

**中文：** 石器时代三段中的最后一段，公元前 7000 年至公元前 2300 年，是从狩猎采集的游牧群体转向耕作、驯养与定居社群的转换期；本书的史前史叙述以新石器时期定居生活为起点。

**English:** The last of the three divisions of the Stone Age, 7,000–2,300 BCE, the period of transition from nomadic hunting-and-gathering groups to settled communities practising cultivation and animal husbandry; the chapter's account of prehistory begins with Neolithic settlement.

## 知识主体

**名称**

| 字段 | 值 | 证据 |
|---|---|---|
| `term_zh` | 新石器时代 | S1 §最早的工具 ¶11 |
| `translation_note` | 源内只出现中文名，未给原文名；本卡不按英文回填 `term_original`，name_en 为通行英文名 | S1 §最早的工具 ¶11 |

**基本信息**

| 字段 | 值 | 证据 |
|---|---|---|
| `definition` | 从狩猎和采集者的游牧群体到以耕作粮食、驯养动物和建造固定居所的定居社群的转换时期 | S1 §最早的工具 ¶12 |
| `scope_note` | 本书史前史叙述以新石器时期定居生活为起点，而非从旧石器时代讲起 | S1 §简介 ¶4 |
| `time_range` | 公元前 7000 年至公元前 2300 年 | S1 §最早的工具 ¶11 |
| `characteristics` | 对玄武岩、绿岩等不适合做片刀的石头进行打磨和抛光；典型扁斧为复合型工具；陶器几乎普遍 | S1 §最早的工具 ¶13；¶15 |

**历史用法**

| 字段 | 值 | 证据 |
|---|---|---|
| `usage_history` | 定居、农业与驯养在这一段成为主要生活方式，并为后来城市空间组织提供先例 | S1 §最早的工具 ¶12 |

**概念辨析**

| 字段 | 值 | 证据 |
|---|---|---|
| `distinctions` | 与中石器时代以公元前 7000 年为界；标志不是石器工艺而是定居与农业的转换，故第一个定居社会并不始于本段 | S1 §最早的工具 ¶11–12 |

**对象边界**

| 字段 | 值 | 证据 |
|---|---|---|
| `boundary_note` | 本卡是时段名，不是具体文化（绳文等另建 term 卡），也不是「新石器革命」一类概念（源内无此词）；打磨抛光石器是该段的技术表现，另建 procedure 卡 | S1 §最早的工具 ¶11–13 |

## 来源语境

¶12 是本卡的主段，讲转换的实质与「第一个定居社会不在此段」这一纠正；¶13 讲石器工艺（磨制与抛光、扁斧），¶15 讲陶器普遍。¶11 只给年代。原文没有给该段的地域差异细目，只泛说各地社会与科技特点不同。

## 关系

**与术语**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `part_of` | 石器时代（`terms/stone-age.md`） | 学者将石器时代进一步划分为三个部分，即旧石器时代、中石器时代和新石器时代 [S1 §最早的工具 ¶11] |
| `successor_of` | 中石器时代（`terms/mesolithic.md`） | 新石器时代为公元前 7000 年到公元前 2300 年 [S1 §最早的工具 ¶11] |

**与技术**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `uses_procedure` | 石器的打磨与抛光（`procedures/grinding-polishing.md`，待建） | 新石器时代，工具制造者开始对玄武岩和绿岩等不适合做片刀的石头进行打磨和抛光 [S1 §最早的工具 ¶13] |

## 验证状态

单源（S1 §简介 ¶4；§最早的工具 ¶11–13、¶15），`evidence_status` 为 `source_backed`，`confidence` 为 `low`：源内未给原文名，三项名称字段无据可录，计三处软缺口。

未解决：原文名；定居与农业在该段内部的时间序列；各地脱离石器时代的时间差（原文只说「一些地方落后于其他地区几千年」）。

## 参考文献

- 来源文件 `MinerU_markdown_202611270003853_b9f34771.md`，第1章 史前时代，「简介」第 4 段、「最早的工具」第 11–13、15 段。
