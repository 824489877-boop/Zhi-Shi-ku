# 第二批 12 张卡（第1章 史前时代 · 器物与图像）

按 `51b-catalog.json` 的 `to_build` 建卡：work 12 张——图版单件 4（图1.01／1.03／1.04／1.05）+ 另有专名的单件 1（候姆皋弓）+ 型制 7（手斧、陶罐、镰刀、扁斧、独木舟、洞穴壁画、阿杰尔高原岩画）。
每张走完四步：卡片 → 9 列证据表 → 状态派生 → 机械门禁（G1–G13｜E1–E12｜S1–S6），错误 0、提示 0。

| # | 对象 | 卡 id | 类型/子类 | 陈述 | 证据 | evidence_status | confidence |
|---|---|---|---|---|---|---|---|
| 1 | 手斧（型制） | `handaxe-bce1700000` | work/tool | 12 | 11 | `source_backed` | `medium` |
| 2 | 图1.01 奥杜韦砍斫器 | `ch01-fig01-undated` | work/tool | 15 | 8 | `unverified` | `low` |
| 3 | 图1.03 奥瑞纳 Mode 4 长火石刀 | `ch01-fig03-bce37000` | work/tool | 15 | 10 | `unverified` | `low` |
| 4 | 图1.04 绿岩斧（兰代尔派克产品） | `ch01-fig04-bce3500` | work/tool | 15 | 10 | `unverified` | `low` |
| 5 | 图1.05 陶制炊具 | `ch01-fig05-bce5000` | work/ceramics | 15 | 10 | `unverified` | `low` |
| 6 | 陶罐（型制） | `pot-bce12000` | work/ceramics | 13 | 12 | `source_backed` | `medium` |
| 7 | 独木舟 | `dugout-canoe-bce9000` | work/vehicle | 11 | 10 | `source_backed` | `low` |
| 8 | 候姆皋弓（Holmgaard bow） | `holmgaard-bow-bce9000` | work/weapon | 14 | 9 | `unverified` | `low` |
| 9 | 镰刀 | `sickle-18000bp` | work/tool | 11 | 10 | `source_backed` | `low` |
| 10 | 扁斧 | `adze-bce7000` | work/tool | 11 | 10 | `source_backed` | `low` |
| 11 | 洞穴壁画 | `cave-painting-bce40000` | work/rock_art | 12 | 11 | `source_backed` | `low` |
| 12 | 阿杰尔高原岩画 | `tassili-rock-art-bce2500` | work/rock_art | 11 | 10 | `source_backed` | `low` |

图版类卡的 `dimensions`、`visual_features`、`collection_current` 一律 `未核`：`step3/source/` 只有 `chapter-01.md`，**图像文件没有随来源提供**，这不是没查，是查不了。型制卡的 `attribution_status` 不录（器类无单一作者），列为未录入的必填字段。

逐字段的账在 `step6/build/62-status-report.md`，9 列证据表在 `step6/build/evidence/works/`。

<!-- ===== 文件：step3/build/units/works/handaxe-bce1700000.md　ku_id：units/works/handaxe-bce1700000 ===== -->
---
title: 手斧（型制）
name_en: handaxe
type: work
sub_type: tool
role: subject
sources:
  - citation: 来源文件 MinerU_markdown_202611270003853_b9f34771.md，第1章 史前时代（书名与出版信息未载）
    location: §最早的工具 ¶4–6；图1.02 图注
    doc_id: ch01
created: 2026-11-27
updated: 2026-11-27
aliases: [手斧型制, 阿舍利手斧（器类）]
status: active
evidence_status: source_backed
confidence: medium
consensus: tentative
source_count: 1
process_ref: null
last_verified: null
review_due: null
disambiguation: 本卡是手斧这一器类的型制，不是任何一件手斧；图1.02 所示单件另建卡
links: []
location: null
tags: [史前, 石器, 手斧, 型制]
conflicts: []
change_log:
  - date: 2026-11-27
    note: 依据第1章 §最早的工具 ¶4–6 建卡；源内只给中文器名，name_en 为通行英文名
---

## 描述

**中文：** 阿舍利（Mode 2）工业中的砍斫器形，按心形、锥形、卵形三种形状划分；多以鹅卵石或圆石打制，亦有火石、石英等天然岩石，石头的两端经对称处理，故称两面器。用途为推测：伐取木材、切肉、刮切兽皮；另有研究者认为许多手斧具象征目的。

**English:** The chopping implement of the Acheulean (Mode 2) industry, classified into three shapes — cordate, pointed and ovate; struck mostly from pebbles or cobbles, sometimes from flint or quartz, and symmetrically worked at both ends, hence the name biface. Its use is inferred: felling wood, cutting meat, scraping hides; some researchers argue many handaxes served symbolic ends.

## 知识主体

**题名**

| 字段 | 值 | 证据 |
|---|---|---|
| `title_original` | 手斧 | S1 §最早的工具 ¶4 |

**基本信息**

| 字段 | 值 | 证据 |
|---|---|---|
| `date` | 属阿舍利（Mode 2）工具；该类工具自 170 万年前开始传播到非洲以及亚洲、欧洲的大多数地方 | S1 §最早的工具 ¶4 |
| `medium_material` | 多为鹅卵石或圆石；亦有以火石、石英等天然岩石打制者 | S1 §最早的工具 ¶5 |
| `technique` | 用锤石击打成形；除锤石外也用骨头、鹿角和木材制作斧子；石头的两端经对称处理，故称两面器 | S1 §最早的工具 ¶5 |
| `format_structure` | 三种形制：心形（似梨、带圆头）、锥形（尖头）、卵形（浑圆，刃部与把手间无明显区分） | S1 §最早的工具 ¶4 |

**图像与信息**

| 字段 | 值 | 证据 |
|---|---|---|
| `visual_features` | 两面经对称加工，轮廓完整；所制成的形状比奥杜韦时期的工具更具目的性 | S1 §最早的工具 ¶5 |

**创作者**

| 字段 | 值 | 证据 |
|---|---|---|
| `attribution_status` | 由智人之前的原始人创造；具体制作者不详 | S1 §最早的工具 ¶4 |

**创作过程**

| 字段 | 值 | 证据 |
|---|---|---|
| `production_context` | 制作者被认为能预先设想若干步骤：先把粗糙的石头外形塑造成成品，再考虑从原石剥下大块鳞片石、切削成小片备用 | S1 §最早的工具 ¶5 |

**功能与使用**

| 字段 | 值 | 证据 |
|---|---|---|
| `function_use` | 用途为推测：多种用途并存，可用于伐取木材、切肉、刮切兽皮 | S1 §最早的工具 ¶6 |

**评价与分析**

| 字段 | 值 | 证据 |
|---|---|---|
| `design_analysis` | 两面对称加工与三种定形要求制作者预先设想步骤，这是与奥杜韦工具的技术分界；科恩与米森另认为许多手斧的技巧、设计与对称性超出使用需求，且有的大到或小到不宜实用，故可能具象征目的，或为男性展示之用 | S1 §最早的工具 ¶5；§最早的工具 ¶6 |
| `significance` | 手斧是阿舍利工业的代表器形，Mode 1 与 Mode 2 的区分即由它体现；其是否具象征功能，学界仍有分歧 | S1 §最早的工具 ¶4 |

**对象边界**

| 字段 | 值 | 证据 |
|---|---|---|
| `instance_boundary` | 本卡是手斧器类的型制，不是任何一件手斧；图1.02 所示单件另建 work 卡，同型制实物不重复建卡 | S1 §最早的工具 ¶4；图1.02 图注 |

## 来源语境

¶4 讲手斧的形制分类与阿舍利得名，¶5 讲材料、锤子与两面加工，¶6 讲用途推测与象征说。原文对手斧没有单句定义，本卡的 `format_structure` 取 ¶4 末句的三种形制描述。源内没有任何手斧尺寸数字，只有 ¶6「一些斧头在实际使用时不是太大就是太小」这一相对说法，故尺寸一项不录。

## 关系

**与术语**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `part_of` | 阿舍利（`terms/acheulean.md`） | 与「Mode 2」工具相关的是以心形、锥形、卵形等形状划分的几种类型的手斧 [S1 §最早的工具 ¶4] |

**与作品**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `exemplified_by` | 图1.02 阿舍利手斧（`works/ch01-fig02-bce500000.md`） | 图1.02 即阿舍利手斧 [S1 图1.02 图注] |

**与技术**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `uses_procedure` | 两面对称打制（`procedures/bifacial-flaking.md`，待建） | 阿舍利工具在石头的两端经过了对称处理，因此人们用两面器这个名称来描绘其特征 [S1 §最早的工具 ¶5] |

## 验证状态

单源（S1 §最早的工具 ¶4–6；图1.02 图注），`evidence_status` 为 `source_backed`，`confidence` 为 `medium`：核心字段全部有原文支撑，无未闭合字段。

未解决：源内无手斧的尺寸、数量与地域分布数据，`dimensions`、`collection_current`、`image_assets` 三项条件字段未录入（器类无单件属性，本章亦无此项）；「一些斧头过大或过小」只有定性说法，未折成数值。

## 参考文献

- 来源文件 `MinerU_markdown_202611270003853_b9f34771.md`，第1章 史前时代，「最早的工具」第 4–6 段；图1.02 图注。

<!-- ===== 文件：step3/build/units/works/ch01-fig01-undated.md　ku_id：units/works/ch01-fig01-undated ===== -->
---
title: 图1.01 奥杜韦砍斫器（玛卡龚杜雷出土）
name_en: Oldowan chopper from Melka Kunrure
type: work
sub_type: tool
role: subject
sources:
  - citation: 来源文件 MinerU_markdown_202611270003853_b9f34771.md，第1章 史前时代（书名与出版信息未载）
    location: 图1.01 图注；§最早的工具 ¶3、¶5
    doc_id: ch01
created: 2026-11-27
updated: 2026-11-27
aliases: [图1.01]
status: active
evidence_status: unverified
confidence: low
consensus: tentative
source_count: 1
process_ref: null
last_verified: null
review_due: null
disambiguation: 本卡是图1.01 所示一件砍斫器，不是奥杜韦工业，也不是「砍斫器」型制
links: []
location: null
tags: [史前, 石器, 奥杜韦, 埃塞俄比亚]
conflicts: []
change_log:
  - date: 2026-11-27
    note: 依据图1.01 图注与 §最早的工具 ¶3 建卡；图像文件未随来源提供，可见项记未核
---

## 描述

**中文：** 图1.01 所示的一件奥杜韦文化砍斫器，出土于埃塞俄比亚的玛卡龚杜雷（Melka Kunrure）。属 Mode 1 工业：以球面石锤击打岩心，剥下薄鳞片石作刃，留下岩心作砍器。图注未给年代，尺寸与收藏地亦未载。

**English:** An Oldowan chopper shown in figure 1.01, excavated at Melka Kunrure in Ethiopia. It belongs to the Mode 1 industry: a spherical hammerstone was struck against a core to detach thin flakes for cutting, leaving the core itself as a chopping tool. The caption gives no date, dimensions or present location.

## 知识主体

**题名**

| 字段 | 值 | 证据 |
|---|---|---|
| `title_original` | 玛卡龚杜雷（Melka Kunrure）出土的奥杜韦文化砍斫器 | S1 图1.01 图注 |

**基本信息**

| 字段 | 值 | 证据 |
|---|---|---|
| `date` | 未核 | 未核 |
| `medium_material` | 岩心（鹅卵石或圆石）；原料多半是溪流或河流中找到的光滑岩心 | S1 §最早的工具 ¶3 |
| `technique` | 用球面的石锤击打岩心，去除其断裂处的碎片（薄鳞片石）；鳞片石作刃，岩心留作砍器 | S1 §最早的工具 ¶3 |
| `dimensions` | 未核 | 未核 |
| `format_structure` | 未核 | 未核 |

**图像与信息**

| 字段 | 值 | 证据 |
|---|---|---|
| `visual_features` | 未核 | 未核 |
| `image_assets` | images/c27ed73127f7fc6e92dac37dff0cbdfe39cd030d6a2012291aa6eaa5c956574d.jpg；图1.01；版权信息 Didier Descouens／Wikimedia Commons；图像文件缺失 | S1 图1.01 图注 |

**创作者**

| 字段 | 值 | 证据 |
|---|---|---|
| `attribution_status` | 未核 | 未核 |

**创作过程**

| 字段 | 值 | 证据 |
|---|---|---|
| `production_context` | 出土于埃塞俄比亚的玛卡龚杜雷；同类工具在奥杜韦峡谷由路易斯·利基在 20 世纪 30 年代首次发现 | S1 图1.01 图注 |

**功能与使用**

| 字段 | 值 | 证据 |
|---|---|---|
| `function_use` | 岩心用来砍东西；同时剥下的鳞片石以锋利边缘切割 | S1 §最早的工具 ¶3 |

**收藏与现状**

| 字段 | 值 | 证据 |
|---|---|---|
| `collection_current` | 未核 | 未核 |

**评价与分析**

| 字段 | 值 | 证据 |
|---|---|---|
| `design_analysis` | 打制只为取得可用刃口与砍面，岩心本身即成器；工序短于阿舍利的两面对称加工，器形的目的性也弱于后者 | S1 §最早的工具 ¶3；§最早的工具 ¶5 |
| `significance` | 是奥杜韦工业的一件出土实例；该工业的样品是现存最早可辨识的工具 | S1 §最早的工具 ¶3 |

**对象边界**

| 字段 | 值 | 证据 |
|---|---|---|
| `instance_boundary` | 本卡是图1.01 所示一件砍斫器，不等于奥杜韦工业（term 卡），也不等于砍斫器型制；同型制实物不重复建卡 | S1 图1.01 图注 |

## 来源语境

图注只给器名、出土地与国别，没有年代、尺寸与收藏信息。正文 ¶3 讲奥杜韦工业的原料与打制方法，图注中的这件器物正是那段工艺叙述的图例（源文在 ¶3 末以「图1.01」括注指向本图）。图像文件未随来源提供，故本卡不描述刃部形态与器身尺寸。

## 关系

**与术语**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `instantiates` | 奥杜韦（`terms/oldowan.md`） | 图1.01 为奥杜韦文化砍斫器 [S1 图1.01 图注] |

**与地点**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `located_at` | 玛卡龚杜雷（`places/melka-kunrure.md`，待建） | 玛卡龚杜雷（Melka Kunrure）出土 [S1 图1.01 图注] |

**与作品**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `variant_of` | 手斧（`works/handaxe-bce1700000.md`） | 同为石核类砍斫工具，阿舍利在手斧上另加两面对称处理 [S1 §最早的工具 ¶5] |

## 验证状态

单源（S1 图1.01 图注；§最早的工具 ¶3、¶5），`evidence_status` 为 `unverified`：`date`、`dimensions`、`format_structure`、`visual_features`、`attribution_status`、`collection_current` 六项未核，整卡按最低取值。

未解决：年代、尺寸、形制、制作者、收藏地五项源内均无；图像文件未随来源提供，可见特征无法核对。这五项补齐（或取得图版）之前，本卡不到 `source_backed`。

## 参考文献

- 来源文件 `MinerU_markdown_202611270003853_b9f34771.md`，第1章 史前时代，图1.01 图注；「最早的工具」第 3、5 段。

<!-- ===== 文件：step3/build/units/works/ch01-fig03-bce37000.md　ku_id：units/works/ch01-fig03-bce37000 ===== -->
---
title: 图1.03 奥瑞纳 Mode 4 长火石刀
name_en: Aurignacian Mode 4 long flint blade
type: work
sub_type: tool
role: subject
sources:
  - citation: 来源文件 MinerU_markdown_202611270003853_b9f34771.md，第1章 史前时代（书名与出版信息未载）
    location: 图1.03 图注；§最早的工具 ¶8
    doc_id: ch01
created: 2026-11-27
updated: 2026-11-27
aliases: [图1.03]
status: active
evidence_status: unverified
confidence: low
consensus: tentative
source_count: 1
process_ref: null
last_verified: null
review_due: null
disambiguation: 本卡是图1.03 所示一件长火石刀，不是奥瑞纳文化，也不是 Mode 4 器类
links: []
location: null
tags: [史前, 石器, 奥瑞纳, 火石]
conflicts: []
change_log:
  - date: 2026-11-27
    note: 依据图1.03 图注与 §最早的工具 ¶8 建卡；图注年代与正文年代不一致，两说并列
---

## 描述

**中文：** 图1.03 所示的一件奥瑞纳 Mode 4 工具，即用精制岩心而非粗糙鳞片石打造的长火石刀。图注年代为公元前 37,000 至前 28,000 年，正文同段作 47,000 至 41,000 年前，两说不一致。制作者为迁徙到欧洲的智人。

**English:** A Mode 4 Aurignacian tool shown in figure 1.03: a long flint blade struck from a prepared core rather than from a rough flake. The caption dates it to 37,000–28,000 BCE while the adjacent text gives 47,000–41,000 years ago; the two do not agree. It was made by Homo sapiens migrating into Europe.

## 知识主体

**题名**

| 字段 | 值 | 证据 |
|---|---|---|
| `title_original` | 奥瑞纳Mode4工具 | S1 图1.03 图注 |

**基本信息**

| 字段 | 值 | 证据 |
|---|---|---|
| `date` | 图注作公元前 37,000 至前 28,000 年；正文同段作 47,000 至 41,000 年前 | S1 图1.03 图注；§最早的工具 ¶8 |
| `medium_material` | 火石 | S1 §最早的工具 ¶8 |
| `technique` | 用精制岩心打造，不用粗糙鳞片石 | S1 §最早的工具 ¶8 |
| `dimensions` | 未核 | 未核 |
| `format_structure` | 长刀形（长火石刀）；同工业的代表器物还有用处理过的骨头或鹿角制成的工具 | S1 §最早的工具 ¶8 |

**图像与信息**

| 字段 | 值 | 证据 |
|---|---|---|
| `visual_features` | 未核 | 未核 |
| `image_assets` | images/5e918fd0b320121cc10929d2749f87c2cab91b328eba954e94f6fe8e0f6d8bfc.jpg；图1.03；版权信息 Didier Descouens／Wikimedia Commons；图像文件缺失 | S1 图1.03 图注 |

**创作者**

| 字段 | 值 | 证据 |
|---|---|---|
| `attribution_status` | 由那段时期迁徙到欧洲的智人制造 | S1 §最早的工具 ¶8 |

**创作过程**

| 字段 | 值 | 证据 |
|---|---|---|
| `production_context` | Mode 4 阶段的产物，与 47,000 至 41,000 年前欧洲和西南亚的奥瑞纳文化相关 | S1 §最早的工具 ¶8 |

**功能与使用**

| 字段 | 值 | 证据 |
|---|---|---|
| `function_use` | 未核 | 未核 |

**收藏与现状**

| 字段 | 值 | 证据 |
|---|---|---|
| `collection_current` | 未核 | 未核 |

**评价与分析**

| 字段 | 值 | 证据 |
|---|---|---|
| `design_analysis` | 以精制岩心取代粗糙鳞片石，工序比 Mode 3 更复杂；工具所表现的自我意识水平被用来区分智人与早期物种及亚种群 | S1 §最早的工具 ¶8 |
| `significance` | 是 Mode 4 的代表器物，图注以它标示奥瑞纳期的年代 | S1 图1.03 图注；§最早的工具 ¶8 |

**对象边界**

| 字段 | 值 | 证据 |
|---|---|---|
| `instance_boundary` | 本卡是图1.03 所示一件长火石刀，不是奥瑞纳文化（term 卡），也不是 Mode 4 器类；同型制实物不重复建卡 | S1 图1.03 图注 |

## 来源语境

图注与正文对同一件器物的年代给了两个口径：图注作「公元前37,000至公元前28,000年间」，正文作「47,000到41,000年前」，相差约七千年。本卡把两说并列在 `date` 两行，不替来源调和，也不取平均。原图在正文 ¶8 中以括注引作 Mode 4 的图例。图像文件未随来源提供，故不描述刃部形态与尺寸。

## 关系

**与术语**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `instantiates` | 奥瑞纳（`terms/aurignacian.md`） | 图1.03 为奥瑞纳 Mode4 工具 [S1 图1.03 图注 ；§最早的工具 ¶8] |

**与分类单元**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `created_by` | 智人（`taxons/homo-sapiens.md`） | 在那段时期迁徙到欧洲的智人制造了这些工具 [S1 §最早的工具 ¶8] |

**与技术**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `uses_procedure` | 精制岩心打片（`procedures/prepared-core.md`，待建） | 其代表是用精制岩心而非粗糙鳞片石打造而成的长火石刀 [S1 §最早的工具 ¶8] |

## 验证状态

单源（S1 图1.03 图注；§最早的工具 ¶8），`evidence_status` 为 `unverified`：`dimensions`、`visual_features`、`function_use`、`collection_current` 四项未核，整卡按最低取值。

未解决：尺寸、可见特征、用途、收藏地四项源内均无；图像文件未随来源提供。另有一处来源内部冲突：图注年代与正文年代相差约七千年，本卡并列记录，不判孰是。

## 参考文献

- 来源文件 `MinerU_markdown_202611270003853_b9f34771.md`，第1章 史前时代，图1.03 图注；「最早的工具」第 8 段。

<!-- ===== 文件：step3/build/units/works/ch01-fig04-bce3500.md　ku_id：units/works/ch01-fig04-bce3500 ===== -->
---
title: 图1.04 绿岩斧（兰代尔派克工场产品）
name_en: Greenstone axe from Langdale Pike
type: work
sub_type: tool
role: subject
sources:
  - citation: 来源文件 MinerU_markdown_202611270003853_b9f34771.md，第1章 史前时代（书名与出版信息未载）
    location: 图1.04 图注；§最早的工具 ¶13
    doc_id: ch01
created: 2026-11-27
updated: 2026-11-27
aliases: [图1.04, 兰代尔斧]
status: active
evidence_status: unverified
confidence: low
consensus: tentative
source_count: 1
process_ref: null
last_verified: null
review_due: null
disambiguation: 本卡是图1.04 所示一件绿岩斧，不是兰代尔派克工场，也不是扁斧型制
links: []
location: null
tags: [史前, 石器, 新石器, 绿岩, 英国]
conflicts: []
change_log:
  - date: 2026-11-27
    note: 依据图1.04 图注与 §最早的工具 ¶13 建卡；图像文件未随来源提供，可见项记未核
---

## 描述

**中文：** 图1.04 所示的一件绿岩斧，为兰代尔派克（Langdale Pike）斧头工场产品，新石器时代，公元前 3500 至前 2100 年。绿岩属不适合做片刀的硬石，新石器时代的工具制造者改以打磨和抛光成形；原料出自英国湖区，那里是提取硬石生产抛光斧头与扁斧的诸多地区之一。

**English:** A greenstone axe shown in figure 1.04, a product of the Langdale Pike axe workshops, Neolithic, 3500–2100 BCE. Greenstone is a hard stone unsuited to flake blades, so Neolithic toolmakers ground and polished it instead; the raw material comes from the English Lake District, one of several regions where hard stone was quarried for polished axes and adzes.

## 知识主体

**题名**

| 字段 | 值 | 证据 |
|---|---|---|
| `title_original` | 绿岩斧，兰代尔派克（Langdale Pike）斧头工场产品 | S1 图1.04 图注 |

**基本信息**

| 字段 | 值 | 证据 |
|---|---|---|
| `date` | 新石器时代，公元前 3500 至前 2100 年 | S1 图1.04 图注 |
| `medium_material` | 绿岩；原料出自英国湖区 | S1 §最早的工具 ¶13 |
| `technique` | 打磨与抛光（新石器时代对不适合做片刀的硬石采用此法） | S1 §最早的工具 ¶13 |
| `dimensions` | 未核 | 未核 |
| `format_structure` | 抛光石斧的斧头，属硬石磨制器类 | S1 §最早的工具 ¶13 |

**图像与信息**

| 字段 | 值 | 证据 |
|---|---|---|
| `visual_features` | 未核 | 未核 |
| `image_assets` | images/37bc99d435ca44ebff064542ff9a0729bebfc9c852c01d8978abca5ba07dcefa.jpg；图1.04；版权信息 Portable Antiquities Scheme, Foreman；图像文件缺失 | S1 图1.04 图注 |

**创作者**

| 字段 | 值 | 证据 |
|---|---|---|
| `attribution_status` | 兰代尔派克斧头工场产品（工场制作，非具名个人） | S1 图1.04 图注 |

**创作过程**

| 字段 | 值 | 证据 |
|---|---|---|
| `production_context` | 英国湖区是提取硬石来生产抛光斧头和扁斧的诸多地区之一，绿岩为兰代尔斧子的制造提供原材料 | S1 §最早的工具 ¶13 |

**功能与使用**

| 字段 | 值 | 证据 |
|---|---|---|
| `function_use` | 未核 | 未核 |

**收藏与现状**

| 字段 | 值 | 证据 |
|---|---|---|
| `collection_current` | 未核 | 未核 |

**评价与分析**

| 字段 | 值 | 证据 |
|---|---|---|
| `design_analysis` | 针对不适合做片刀的硬石改用打磨抛光，是新石器时代石器工艺的转向；图注标出工场归属，说明原料产地与制作地点可追溯 | S1 §最早的工具 ¶13；图1.04 图注 |
| `significance` | 新石器时代磨制石斧的一件实例，图注以它兼示产地、工场与年代 | S1 图1.04 图注 |

**对象边界**

| 字段 | 值 | 证据 |
|---|---|---|
| `instance_boundary` | 本卡是图1.04 所示一件绿岩斧，不是兰代尔派克工场（place 另建，用 produced_at 连接），也不是扁斧（work 型制另建）；斧与扁斧靠刃向与装柄方式区分 | S1 图1.04 图注；§最早的工具 ¶13 |

## 来源语境

图注给器名、工场归属、时代与年代，正文 ¶13 给原料产地与工艺（打磨、抛光）。图注所标「斧头」，与同段讲扁斧的两句是两件不同的东西：斧刃纵向，扁斧带横向石片，本卡只记斧。图像文件未随来源提供，故不描述刃部与器身尺寸。

## 关系

**与地点**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `produced_at` | 兰代尔派克斧头工场（`places/langdale-pike-axe-factory.md`） | 兰代尔派克（Langdale Pike）斧头工场产品 [S1 图1.04 图注] |
| `located_at` | 英国湖区（`places/english-lake-district.md`） | 在英国湖区，绿岩为兰代尔斧子制造提供原材料 [S1 §最早的工具 ¶13] |

**与材料**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `derived_from` | 绿岩（`materials/greenstone.md`） | 在英国湖区，绿岩为兰代尔斧子制造提供原材料 [S1 §最早的工具 ¶13] |

**与技术**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `uses_procedure` | 石器的打磨与抛光（`procedures/grinding-polishing.md`，待建） | 新石器时代，工具制造者开始对玄武岩和绿岩等不适合做片刀的石头进行打磨和抛光 [S1 §最早的工具 ¶13] |

**与术语**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `instantiates` | 新石器时代（`terms/neolithic.md`） | 新石器时代，公元前 3500—公元前 2100 年 [S1 图1.04 图注] |

## 验证状态

单源（S1 图1.04 图注；§最早的工具 ¶13），`evidence_status` 为 `unverified`：`dimensions`、`visual_features`、`function_use`、`collection_current` 四项未核，整卡按最低取值。

未解决：尺寸、可见特征、用途、收藏机构与编号四项源内均无；图像文件未随来源提供。图注只标工场，未给该件的出土或采集地点。

## 参考文献

- 来源文件 `MinerU_markdown_202611270003853_b9f34771.md`，第1章 史前时代，图1.04 图注；「最早的工具」第 13 段。

<!-- ===== 文件：step3/build/units/works/ch01-fig05-bce5000.md　ku_id：units/works/ch01-fig05-bce5000 ===== -->
---
title: 图1.05 陶制炊具（绳文）
name_en: Jomon ceramic cooking vessel
type: work
sub_type: ceramics
role: subject
sources:
  - citation: 来源文件 MinerU_markdown_202611270003853_b9f34771.md，第1章 史前时代（书名与出版信息未载）
    location: 图1.05 图注；§最早的工具 ¶15
    doc_id: ch01
created: 2026-11-27
updated: 2026-11-27
aliases: [图1.05]
status: active
evidence_status: unverified
confidence: low
consensus: tentative
source_count: 1
process_ref: null
last_verified: null
review_due: null
disambiguation: 本卡是图1.05 所示一件陶制炊具，不是绳文文化，也不是陶罐型制
links: []
location: null
tags: [史前, 陶器, 绳文, 日本]
conflicts: []
change_log:
  - date: 2026-11-27
    note: 依据图1.05 图注与 §最早的工具 ¶15 建卡；图像文件未随来源提供，可见项记未核
---

## 描述

**中文：** 图1.05 所示的一件陶制炊具，早期绳文文化时期，约公元前 5000 年。器形为直立的罐，黏土成形，常用装饰为绳子按压形成的图案；用途以做饭为主，兼及贮存。图注未给制作者、尺寸与收藏编号。

**English:** A ceramic cooking vessel shown in figure 1.05, early Jomon period, about 5000 BCE. The form is an upright jar of clay, commonly decorated with patterns pressed with cord; it was used mainly for cooking and also for storage. The caption gives no maker, dimensions or accession number.

## 知识主体

**题名**

| 字段 | 值 | 证据 |
|---|---|---|
| `title_original` | 陶制炊具 | S1 图1.05 图注 |

**基本信息**

| 字段 | 值 | 证据 |
|---|---|---|
| `date` | 约公元前 5000 年，早期绳文文化时期 | S1 图1.05 图注 |
| `medium_material` | 黏土 | S1 §最早的工具 ¶15 |
| `technique` | 陶制；装饰用绳子按压形成图案（成形与烧成的具体工序源内未给） | S1 §最早的工具 ¶15 |
| `dimensions` | 未核 | 未核 |
| `format_structure` | 直立罐形；罐的基本形式保持直立而表现形式多样 | S1 §最早的工具 ¶15 |

**图像与信息**

| 字段 | 值 | 证据 |
|---|---|---|
| `visual_features` | 未核 | 未核 |
| `image_assets` | images/74decb87948dde8d37d90f5f65ea924deae0c8f9c7f412fde1431b003f27d3b1.jpg；图1.05；版权信息 The Trustees of the British Museum；图像文件缺失 | S1 图1.05 图注 |

**创作者**

| 字段 | 值 | 证据 |
|---|---|---|
| `attribution_status` | 未核 | 未核 |

**创作过程**

| 字段 | 值 | 证据 |
|---|---|---|
| `production_context` | 早期绳文文化时期制作；绳文陶器与公元前约 12000 至前 300 年的绳文时代样本同类 | S1 图1.05 图注；§最早的工具 ¶15 |

**功能与使用**

| 字段 | 值 | 证据 |
|---|---|---|
| `function_use` | 主要用来做饭（炊具）；陶器亦用于贮存东西 | S1 §最早的工具 ¶15 |

**收藏与现状**

| 字段 | 值 | 证据 |
|---|---|---|
| `collection_current` | 未核 | 未核 |

**评价与分析**

| 字段 | 值 | 证据 |
|---|---|---|
| `design_analysis` | 器皿设计生成了一种物的恒定形态，是对黏土这一材料的成功运用；罐的基本功能自发明以来几个世纪没有改变 | S1 §最早的工具 ¶15 |
| `significance` | 早期绳文陶器的实例；绳文陶器样本被普遍认为是世界上最古老的陶器之一 | S1 §最早的工具 ¶15；图1.05 图注 |

**对象边界**

| 字段 | 值 | 证据 |
|---|---|---|
| `instance_boundary` | 本卡是图1.05 所示一件炊具，不是绳文文化（term 卡），也不是陶罐型制卡；黏土作为材料另建 material 卡 | S1 图1.05 图注 |

## 来源语境

图注给器类、文化归属与年代，¶15 给材料、装饰、用途与设计评价。原文讲陶罐时以「陶罐」通称，本卡只把这件炊具的可见项落在图上，凡图注未给的（尺寸、制作者、收藏编号）一律记未核，不拿 ¶15 的通论回填。图像文件未随来源提供，故不描述纹样细节与器高。

## 关系

**与术语**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `instantiates` | 绳文（`terms/jomon.md`） | 陶制炊具，早期绳文文化时期 [S1 图1.05 图注] |

**与作品**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `variant_of` | 陶罐（`works/pot-bce12000.md`） | 陶罐作为满足人类需求的新型器物，在设计上有所突破 [S1 §最早的工具 ¶15] |

**与材料**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `uses_procedure` | 陶器制作（`procedures/pottery.md`，待建） | 这是对黏土这一材料的成功运用 [S1 §最早的工具 ¶15] |

## 验证状态

单源（S1 图1.05 图注；§最早的工具 ¶15），`evidence_status` 为 `unverified`：`dimensions`、`visual_features`、`attribution_status`、`collection_current` 四项未核，整卡按最低取值。

未解决：尺寸、可见特征、制作者、藏品编号四项源内均无；图像文件未随来源提供。成形与烧成工序原文亦未描述，`technique` 只记到「陶制」与装饰做法。

## 参考文献

- 来源文件 `MinerU_markdown_202611270003853_b9f34771.md`，第1章 史前时代，图1.05 图注；「最早的工具」第 15 段。

<!-- ===== 文件：step3/build/units/works/pot-bce12000.md　ku_id：units/works/pot-bce12000 ===== -->
---
title: 陶罐（型制）
name_en: clay pot
type: work
sub_type: ceramics
role: subject
sources:
  - citation: 来源文件 MinerU_markdown_202611270003853_b9f34771.md，第1章 史前时代（书名与出版信息未载）
    location: §最早的工具 ¶15；图1.05 图注
    doc_id: ch01
created: 2026-11-27
updated: 2026-11-27
aliases: [陶罐型制, 绳文陶罐]
status: active
evidence_status: source_backed
confidence: medium
consensus: tentative
source_count: 1
process_ref: null
last_verified: null
review_due: null
disambiguation: 本卡是陶罐这一器类的型制，不是图1.05 所示单件
links: []
location: null
tags: [史前, 陶器, 型制]
conflicts: []
change_log:
  - date: 2026-11-27
    note: 依据第1章 §最早的工具 ¶15 建卡；器类无单件属性，尺寸与收藏两项不录
---

## 描述

**中文：** 以黏土成形、直立的基本罐形为特征的装盛器皿。它不像矛、弓箭或扁斧那样是人类行动的延伸，用途在找到泥土制造技术之前就已构想好；主要用来做饭和贮存，常用装饰为绳子按压形成的图案，基本功能自发明以来几个世纪未变。

**English:** A container vessel of clay, characterised by an upright basic jar form. Unlike the spear, bow or adze it is not an extension of human action: its use was conceived before the technique of working clay was found. It served mainly for cooking and storage, was commonly decorated with cord-pressed patterns, and its basic function has not changed for centuries.

## 知识主体

**题名**

| 字段 | 值 | 证据 |
|---|---|---|
| `title_original` | 陶罐 | S1 §最早的工具 ¶15 |

**基本信息**

| 字段 | 值 | 证据 |
|---|---|---|
| `date` | 绳文陶器样本约当公元前 12000 至前 300 年 | S1 §最早的工具 ¶15 |
| `medium_material` | 黏土 | S1 §最早的工具 ¶15 |
| `technique` | 装饰用绳子按压形成图案；成形与烧成工序源内未给 | S1 §最早的工具 ¶15 |
| `format_structure` | 直立罐形，表现形式多样；装饰为重复的几何图形 | S1 §最早的工具 ¶15 |

**图像与信息**

| 字段 | 值 | 证据 |
|---|---|---|
| `visual_features` | 表面饰绳子按压形成的图案；重复的几何图形可能仅有装饰功能 | S1 §最早的工具 ¶15 |
| `information_encoding` | 有些设计可能蕴含着我们无法知晓的特殊含义 | S1 §最早的工具 ¶15 |

**创作者**

| 字段 | 值 | 证据 |
|---|---|---|
| `attribution_status` | 绳文文化的制作者（源内以「绳文陶罐」称之，未给个人） | S1 §最早的工具 ¶15 |

**创作过程**

| 字段 | 值 | 证据 |
|---|---|---|
| `production_context` | 用途在找到泥土制造技术之前就已构想好；器皿设计生成了一种物的恒定形态 | S1 §最早的工具 ¶15 |

**功能与使用**

| 字段 | 值 | 证据 |
|---|---|---|
| `function_use` | 做饭与贮存；作为装盛器皿，基本功能自发明以来几个世纪没有改变 | S1 §最早的工具 ¶15 |

**评价与分析**

| 字段 | 值 | 证据 |
|---|---|---|
| `design_analysis` | 与矛、弓箭或扁斧不同，陶罐不是人类行动的延伸，而是装盛器皿，其用途先于制造技术被构想；装饰纹样以重复几何图形为主，若无法确知其含义，则只能判为装饰冲动的表现 | S1 §最早的工具 ¶15 |
| `significance` | 可能是仍被广泛应用的最古老的人工制品之一；绳文陶罐代表早期工艺而非工具制造 | S1 §最早的工具 ¶15 |

**对象边界**

| 字段 | 值 | 证据 |
|---|---|---|
| `instance_boundary` | 本卡是陶罐器类的型制，不是图1.05 所示单件，也不是绳文文化（term 卡）；同型制实物不重复建卡 | S1 §最早的工具 ¶15；图1.05 图注 |

## 来源语境

¶15 是陶器段，前两句讲陶器史的年代（湖南 18,000 年前陶片、绳文 12000–300 BCE），中间讲陶罐的设计突破与用途，末句把它判为「早期工艺而不是工具制造」。原文没有给陶罐的尺寸、容量与成形工序，本卡不补。¶15 的陶罐通论也适用于图1.05 那件炊具，但本卡不把单件的图注信息并入。

## 关系

**与作品**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `exemplified_by` | 图1.05 陶制炊具（`works/ch01-fig05-bce5000.md`） | 图1.05 为早期绳文文化时期的陶制炊具 [S1 图1.05 图注] |

**与术语**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `part_of` | 绳文（`terms/jomon.md`） | 可以说绳文陶罐代表的是早期工艺而不是工具制造 [S1 §最早的工具 ¶15] |

**与材料**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `derived_from` | 黏土（`materials/clay.md`） | 这是对黏土这一材料的成功运用 [S1 §最早的工具 ¶15] |
| `uses_procedure` | 陶器制作（`procedures/pottery.md`，待建） | 这是对黏土这一材料的成功运用 [S1 §最早的工具 ¶15] |

## 验证状态

单源（S1 §最早的工具 ¶15；图1.05 图注），`evidence_status` 为 `source_backed`，`confidence` 为 `medium`：核心字段全部有原文支撑，无未闭合字段。

未解决：陶罐的尺寸、容量、成形与烧成工序源内均无，`dimensions`、`collection_current`、`image_assets` 三项条件字段未录入（器类无单件属性）；年代只有陶器史与绳文样本两个口径，不是陶罐本身的起止。

## 参考文献

- 来源文件 `MinerU_markdown_202611270003853_b9f34771.md`，第1章 史前时代，「最早的工具」第 15 段；图1.05 图注。

<!-- ===== 文件：step3/build/units/works/dugout-canoe-bce9000.md　ku_id：units/works/dugout-canoe-bce9000 ===== -->
---
title: 独木舟
name_en: dugout canoe
type: work
sub_type: vehicle
role: subject
sources:
  - citation: 来源文件 MinerU_markdown_202611270003853_b9f34771.md，第1章 史前时代（书名与出版信息未载）
    location: §最早的工具 ¶9
    doc_id: ch01
created: 2026-11-27
updated: 2026-11-27
aliases: [独木舟, 第一艘船]
status: active
evidence_status: source_backed
confidence: low
consensus: tentative
source_count: 1
process_ref: null
last_verified: null
review_due: null
disambiguation: 本卡是独木舟这一器类的最早实例，不是任何一件出土独木舟
links: []
location: null
tags: [史前, 船, 运载工具]
conflicts: []
change_log:
  - date: 2026-11-27
    note: 依据第1章 §最早的工具 ¶9 建卡；源内只有一句，材料以外均无
---

## 描述

**中文：** 由空心树干制成的舟，学者们认为它是第一艘船，与 Mode 5 细石器、候姆皋弓出现于同一时期。源内只有这一句，形制、尺寸、制作工序与出土地均无。

**English:** A boat made from a hollowed tree trunk, held by scholars to be the first ship, appearing in the same period as Mode 5 microliths and the Holmgaard bow. The source offers only this one sentence: no form, dimensions, working sequence or find spot.

## 知识主体

**题名**

| 字段 | 值 | 证据 |
|---|---|---|
| `title_original` | 独木舟 | S1 §最早的工具 ¶9 |

**基本信息**

| 字段 | 值 | 证据 |
|---|---|---|
| `date` | 出现于「这一时期」，承指 Mode 5 工具与候姆皋弓所属时段（约公元前 9000 年） | S1 §最早的工具 ¶9 |
| `medium_material` | 空心树干 | S1 §最早的工具 ¶9 |
| `technique` | 由空心树干制成；挖凿与成形的具体工序源内未给 | S1 §最早的工具 ¶9 |
| `format_structure` | 舟体为一段空心树干，无拼接构件之记载 | S1 §最早的工具 ¶9 |

**图像与信息**

| 字段 | 值 | 证据 |
|---|---|---|
| `visual_features` | 舟体即一段空心树干（源内无图，只有这一句描述） | S1 §最早的工具 ¶9 |

**创作过程**

| 字段 | 值 | 证据 |
|---|---|---|
| `production_context` | 与 Mode 5 细石器、候姆皋弓同期出现 | S1 §最早的工具 ¶9 |

**功能与使用**

| 字段 | 值 | 证据 |
|---|---|---|
| `function_use` | 水上运载；学者认为它是第一艘船 | S1 §最早的工具 ¶9 |

**评价与分析**

| 字段 | 值 | 证据 |
|---|---|---|
| `design_analysis` | 以整根空心树干直接成舟，材料本身即器形，不涉拼接或多材料构造 | S1 §最早的工具 ¶9 |
| `significance` | 被认为是第一艘船，与弓、细石器同属这一时期的技术成果 | S1 §最早的工具 ¶9 |

**对象边界**

| 字段 | 值 | 证据 |
|---|---|---|
| `instance_boundary` | 本卡是独木舟这一器类的最早实例，不是某一件出土独木舟；具体实物待有出土地与年代后再建单件卡 | S1 §最早的工具 ¶9 |

## 来源语境

¶9 的主干是 Mode 5 细石器与弓箭，独木舟只在段末一句带出：「学者们认为第一艘船——由空心树干制成的独木舟——也出现于这一时期。」句中的「这一时期」承前指候姆皋弓所属时段（约公元前 9000 年），本卡按此理解并在 `date` 里写明承接关系，不把它写成独立的年代测定。源内无图，亦无出土地。

## 关系

**与技术**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `uses_procedure` | Mode 5 细石器工艺（`procedures/mode5-microlith.md`，待建） | 智人还发明了“Mode 5”工具，即一种细石器 [S1 §最早的工具 ¶9] |

**与作品**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `associated_work` | 候姆皋弓（`works/holmgaard-bow-bce9000.md`） | 学者们认为第一艘船——由空心树干制成的独木舟——也出现于这一时期 [S1 §最早的工具 ¶9] |

## 验证状态

单源（S1 §最早的工具 ¶9），`evidence_status` 为 `source_backed`，`confidence` 为 `low`：`attribution_status` 为必填字段而源内无制作者，未录入，计一处缺口。

未解决：形制细节、尺寸、制作工序、出土地与制作者五项源内均无；`date` 只能靠「这一时期」承接前文，不是独立年代。本卡的价值在于占位并暴露缺口，不在于内容量。

## 参考文献

- 来源文件 `MinerU_markdown_202611270003853_b9f34771.md`，第1章 史前时代，「最早的工具」第 9 段。

<!-- ===== 文件：step3/build/units/works/holmgaard-bow-bce9000.md　ku_id：units/works/holmgaard-bow-bce9000 ===== -->
---
title: 候姆皋弓（Holmgaard bow）
name_en: Holmgaard bow
type: work
sub_type: weapon
role: subject
sources:
  - citation: 来源文件 MinerU_markdown_202611270003853_b9f34771.md，第1章 史前时代（书名与出版信息未载）
    location: §最早的工具 ¶9
    doc_id: ch01
created: 2026-11-27
updated: 2026-11-27
aliases: [Holmgaard bow]
status: active
evidence_status: unverified
confidence: low
consensus: tentative
source_count: 1
process_ref: null
last_verified: null
review_due: null
disambiguation: 本卡是候姆皋弓这一件，不是「弓」这一器类
links: []
location: null
tags: [史前, 武器, 弓, 丹麦]
conflicts: []
change_log:
  - date: 2026-11-27
    note: 依据第1章 §最早的工具 ¶9 建卡；单件无图，尺寸与收藏地记未核
---

## 描述

**中文：** 来自丹麦的弓，可追溯到大约公元前 9000 年，是现存最古老完好的弓。以削制、塑形的大木条为身，配以有弹力的弯曲木条作弦；原文称它是那个时代的先进物品，今天人们仍遵循这种设计来制造弓箭。

**English:** A bow from Denmark dated to about 9000 BCE, the oldest surviving complete bow. Its body is a wooden stave shaved from a large block and shaped for tensile strength, with a flexible curved stave as the string; the source calls it an advanced object of its day, a design still followed in making bows.

## 知识主体

**题名**

| 字段 | 值 | 证据 |
|---|---|---|
| `title_original` | Holmgaard bow | S1 §最早的工具 ¶9 |

**基本信息**

| 字段 | 值 | 证据 |
|---|---|---|
| `date` | 约公元前 9000 年 | S1 §最早的工具 ¶9 |
| `medium_material` | 木材：木条作弓身；弦为附上的有弹力的弯曲木条 | S1 §最早的工具 ¶9 |
| `technique` | 基础木条由大木块削制，之后塑形以赋予拉伸强度；木材须有弹性，拉弓时才会弯曲 | S1 §最早的工具 ¶9 |
| `dimensions` | 未核 | 未核 |
| `format_structure` | 木条与弹性弦两部分；箭有凹槽，弦插在凹槽里 | S1 §最早的工具 ¶9 |

**图像与信息**

| 字段 | 值 | 证据 |
|---|---|---|
| `visual_features` | 未核 | 未核 |

**创作者**

| 字段 | 值 | 证据 |
|---|---|---|
| `attribution_status` | 未核 | 未核 |

**创作过程**

| 字段 | 值 | 证据 |
|---|---|---|
| `production_context` | 制作人或设计人须熟悉射箭过程中各个部分如何结合，才能完成选材与塑形 | S1 §最早的工具 ¶9 |

**功能与使用**

| 字段 | 值 | 证据 |
|---|---|---|
| `function_use` | 射箭；与箭合用，构成复合的抛射武器 | S1 §最早的工具 ¶9 |

**收藏与现状**

| 字段 | 值 | 证据 |
|---|---|---|
| `collection_current` | 未核 | 未核 |

**评价与分析**

| 字段 | 值 | 证据 |
|---|---|---|
| `design_analysis` | 比削切或雕刻而成的石器更复杂：选材要求弹性、削制决定断面、塑形赋予拉伸强度，三步都指向同一功能 | S1 §最早的工具 ¶9 |
| `significance` | 现存最古老完好的弓；原文称其为当时的先进物品，今人仍循此设计制造弓箭 | S1 §最早的工具 ¶9 |

**对象边界**

| 字段 | 值 | 证据 |
|---|---|---|
| `instance_boundary` | 本卡是候姆皋弓这一件，不是「弓」这一器类；箭、矛等复合工具另建卡 | S1 §最早的工具 ¶9 |

## 来源语境

¶9 讲 Mode 5 细石器与弓箭的复合结构，候姆皋弓在其中承担「现存最古老完好的弓」这一坐标，并引出对制弓工序的分析。原文没有给弓的长度、材质树种、出土地点与收藏机构，这些本卡不补；也没有配图，故可见特征无从核。

## 关系

**与地点**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `located_at` | 丹麦（`places/denmark.md`，待建） | 现存最古老完好的弓是来自丹麦的候姆皋弓（Holmgaard bow） [S1 §最早的工具 ¶9] |

**与作品**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `associated_work` | 独木舟（`works/dugout-canoe-bce9000.md`） | 学者们认为第一艘船——由空心树干制成的独木舟——也出现于这一时期 [S1 §最早的工具 ¶9] |

**与技术**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `uses_procedure` | 木材削制与塑形（`procedures/wood-shaping.md`，待建） | 基础的木条必须由大木块削制，之后塑形以便赋予它拉伸的强度 [S1 §最早的工具 ¶9] |

## 验证状态

单源（S1 §最早的工具 ¶9），`evidence_status` 为 `unverified`：`dimensions`、`visual_features`、`attribution_status`、`collection_current` 四项未核，整卡按最低取值。

未解决：尺寸、可见特征、制作者、收藏机构四项源内均无；源内无图，本卡也未取得实物照片。这四项补齐前，本卡不到 `source_backed`。

## 参考文献

- 来源文件 `MinerU_markdown_202611270003853_b9f34771.md`，第1章 史前时代，「最早的工具」第 9 段。

<!-- ===== 文件：step3/build/units/works/sickle-18000bp.md　ku_id：units/works/sickle-18000bp ===== -->
---
title: 镰刀（型制）
name_en: sickle
type: work
sub_type: tool
role: subject
sources:
  - citation: 来源文件 MinerU_markdown_202611270003853_b9f34771.md，第1章 史前时代（书名与出版信息未载）
    location: §最早的工具 ¶14
    doc_id: ch01
created: 2026-11-27
updated: 2026-11-27
aliases: [镰刀型制, 火石镰刀]
status: active
evidence_status: source_backed
confidence: low
consensus: tentative
source_count: 1
process_ref: null
last_verified: null
review_due: null
disambiguation: 本卡是镰刀这一器类的型制，不是某一件出土镰刀
links: []
location: null
tags: [史前, 石器, 农具, 型制]
conflicts: []
change_log:
  - date: 2026-11-27
    note: 依据第1章 §最早的工具 ¶14 建卡；器类无单一作者，attribution_status 未录入
---

## 描述

**中文：** 用来割草或谷物的弯刀片工具，可追溯至 18,000 到 8,000 年前。第一批镰刀是复合型工具：锯齿形火石刀片插在弯曲的木头或骨头块里，使用时靠拉锯动作，不同于后来金属镰刀的扫除型收割姿势。

**English:** A curved-blade tool for cutting grass or grain, dated to 18,000–8,000 years ago. The first sickles were composite tools: a serrated flint blade set into a curved piece of wood or bone, used with a sawing motion rather than the sweeping stroke of later metal sickles.

## 知识主体

**题名**

| 字段 | 值 | 证据 |
|---|---|---|
| `title_original` | 镰刀 | S1 §最早的工具 ¶14 |

**基本信息**

| 字段 | 值 | 证据 |
|---|---|---|
| `date` | 可追溯至 18,000 到 8,000 年前 | S1 §最早的工具 ¶14 |
| `medium_material` | 火石刀片；柄为弯曲的木头或骨头 | S1 §最早的工具 ¶14 |
| `technique` | 锯齿形火石刀片插入弯曲的木头或骨头块，构成复合工具 | S1 §最早的工具 ¶14 |
| `format_structure` | 弯刀片加柄的复合结构；刀片带锯齿 | S1 §最早的工具 ¶14 |

**图像与信息**

| 字段 | 值 | 证据 |
|---|---|---|
| `visual_features` | 弯刀形，刃口为锯齿状 | S1 §最早的工具 ¶14 |

**创作过程**

| 字段 | 值 | 证据 |
|---|---|---|
| `production_context` | 存在于农业成为定居社会主要活动之前很久；在巴勒斯坦附近与约旦境内发现残余 | S1 §最早的工具 ¶14 |

**功能与使用**

| 字段 | 值 | 证据 |
|---|---|---|
| `function_use` | 割草或谷物；使用时依靠拉锯动作 | S1 §最早的工具 ¶14 |

**评价与分析**

| 字段 | 值 | 证据 |
|---|---|---|
| `design_analysis` | 锯齿刃配合拉锯动作，与后来金属镰刀的弯曲扫除型收割不同，说明动作方式随器形而定 | S1 §最早的工具 ¶14 |
| `significance` | 表明原始耕作工具早于农业定居社会很久；是复合型工具的早期例子 | S1 §最早的工具 ¶14 |

**对象边界**

| 字段 | 值 | 证据 |
|---|---|---|
| `instance_boundary` | 本卡是镰刀器类的型制，不是某一件出土镰刀；巴勒斯坦与约旦出土的残余不单独建卡（源内未给件数与编号） | S1 §最早的工具 ¶14 |

## 来源语境

¶14 是工具段里讲农具的一句起头的段落：先给年代区间与出土地（巴勒斯坦附近、约旦境内），再给结构（火石锯齿刃插入木或骨柄），最后给使用动作（拉锯）。段末转到新石器时代末期的锤状器与箭头，并说明这段时期没有关于工具制作的单独描述。原文未给镰刀尺寸与制作者，本卡不补。

## 关系

**与术语**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `part_of` | 新石器时代（`terms/neolithic.md`） | 在新石器时代末期，无论是用来敲击或捣碎的锤子状物品，抑或是狩猎所用的箭头等火石工具都很普遍 [S1 §最早的工具 ¶14] |

**与技术**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `uses_procedure` | 复合工具装柄（`procedures/composite-hafting.md`，待建） | 这些镰刀有用火石制成的锯齿形刀片，插入弯曲的木头或骨头块里 [S1 §最早的工具 ¶14] |

## 验证状态

单源（S1 §最早的工具 ¶14），`evidence_status` 为 `source_backed`，`confidence` 为 `low`：`attribution_status` 为必填字段而源内无制作者（器类无单一作者），未录入，计一处缺口。

未解决：尺寸、制作者、出土地的遗址名与件数源内均无；年代区间跨度达一万年，原文未分早晚两段。

## 参考文献

- 来源文件 `MinerU_markdown_202611270003853_b9f34771.md`，第1章 史前时代，「最早的工具」第 14 段。

<!-- ===== 文件：step3/build/units/works/adze-bce7000.md　ku_id：units/works/adze-bce7000 ===== -->
---
title: 扁斧（型制）
name_en: adze
type: work
sub_type: tool
role: subject
sources:
  - citation: 来源文件 MinerU_markdown_202611270003853_b9f34771.md，第1章 史前时代（书名与出版信息未载）
    location: §最早的工具 ¶13；图1.04 图注
    doc_id: ch01
created: 2026-11-27
updated: 2026-11-27
aliases: [扁斧型制, 石扁斧]
status: active
evidence_status: source_backed
confidence: low
consensus: tentative
source_count: 1
process_ref: null
last_verified: null
review_due: null
disambiguation: 本卡是扁斧这一器类的型制，不是斧，也不是图1.04 的绿岩斧
links: []
location: null
tags: [史前, 石器, 木作, 型制]
conflicts: []
change_log:
  - date: 2026-11-27
    note: 依据第1章 §最早的工具 ¶13 建卡；与斧的区分见对象边界
---

## 描述

**中文：** 带有横向石片的斧子，用来磨平或雕刻纹路粗糙的木头。新石器时代典型的扁斧是复合型工具：斧头由玄武岩一类磨制石器制成，斧杆为木制。中欧自中石器时代后期一直使用，早期东南亚文化中亦有使用；在定居社群中用途尤广。

**English:** An axe with a transversely set stone blade, used to smooth or groove rough timber. The typical Neolithic adze is a composite tool: a ground-stone head of basalt-like rock on a wooden haft. It was used in central Europe from the later Mesolithic onward and also in early Southeast Asian cultures, and was especially valuable in settled communities.

## 知识主体

**题名**

| 字段 | 值 | 证据 |
|---|---|---|
| `title_original` | 扁斧 | S1 §最早的工具 ¶13 |

**基本信息**

| 字段 | 值 | 证据 |
|---|---|---|
| `date` | 中欧自中石器时代后期一直被使用；新石器时代的典型形制为复合型工具 | S1 §最早的工具 ¶13 |
| `medium_material` | 磨制石器作斧头（如玄武岩一类）；斧杆为木制 | S1 §最早的工具 ¶13 |
| `technique` | 斧头由磨制石器制成，装上木制斧杆，构成复合工具 | S1 §最早的工具 ¶13 |
| `format_structure` | 带横向石片的斧子；典型为复合型：石制斧头加木杆 | S1 §最早的工具 ¶13 |

**图像与信息**

| 字段 | 值 | 证据 |
|---|---|---|
| `visual_features` | 石片横向装置，与斧杆构成横向刃 | S1 §最早的工具 ¶13 |

**创作过程**

| 字段 | 值 | 证据 |
|---|---|---|
| `production_context` | 斧头取磨制石器，斧杆取木；中欧自中石器时代后期沿用，早期东南亚文化亦用 | S1 §最早的工具 ¶13 |

**功能与使用**

| 字段 | 值 | 证据 |
|---|---|---|
| `function_use` | 磨平或雕刻纹路粗糙的木头；砍伐森林植被、创建耕地与放牧地、制造房屋和船舶所用木材 | S1 §最早的工具 ¶13 |

**评价与分析**

| 字段 | 值 | 证据 |
|---|---|---|
| `design_analysis` | 磨制石刃加木杆的复合结构，使它在定居社群的木作中格外有价值；用途清单从清地、建房一直延伸到造船 | S1 §最早的工具 ¶13 |
| `significance` | 在定居社群中格外有价值，是聚落建设与木作的主要工具之一 | S1 §最早的工具 ¶13 |

**对象边界**

| 字段 | 值 | 证据 |
|---|---|---|
| `instance_boundary` | 本卡是扁斧器类的型制，不是斧（图1.04 的绿岩斧为斧，另建卡）；两者以石片横向与否、装柄方式区分，不合并 | S1 §最早的工具 ¶13；图1.04 图注 |

## 来源语境

¶13 讲新石器时代的石器工艺：先讲对玄武岩、绿岩的打磨抛光，再讲湖区硬石与兰代尔斧子，随后用四句讲扁斧（形制、使用地域、复合结构、用途）。原文把斧与扁斧并置在同一段，未给两者的刃向对照表；本卡的区分依据是「横向石片」这一句，不引外部类型学。

## 关系

**与技术**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `uses_procedure` | 石器的打磨与抛光（`procedures/grinding-polishing.md`，待建） | 新石器时代，工具制造者开始对玄武岩和绿岩等不适合做片刀的石头进行打磨和抛光 [S1 §最早的工具 ¶13] |

**与术语**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `part_of` | 中石器时代（`terms/mesolithic.md`） | 在中欧，扁斧从中石器时代后期一直被使用，在早期东南亚文化中也有使用 [S1 §最早的工具 ¶13] |

**与作品**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `variant_of` | 图1.04 绿岩斧（`works/ch01-fig04-bce3500.md`） | 湖区是提取硬石来生产抛光斧头和扁斧的诸多地区之一 [S1 §最早的工具 ¶13] |

## 验证状态

单源（S1 §最早的工具 ¶13；图1.04 图注），`evidence_status` 为 `source_backed`，`confidence` 为 `low`：`attribution_status` 为必填字段而源内无制作者（器类无单一作者），未录入，计一处缺口。

未解决：尺寸、重量与装柄角度源内均无；`visual_features` 只能写到「横向石片」，更细的刃部形态原文未描述。

## 参考文献

- 来源文件 `MinerU_markdown_202611270003853_b9f34771.md`，第1章 史前时代，「最早的工具」第 13 段；图1.04 图注。

<!-- ===== 文件：step3/build/units/works/cave-painting-bce40000.md　ku_id：units/works/cave-painting-bce40000 ===== -->
---
title: 洞穴壁画（型制）
name_en: cave painting
type: work
sub_type: rock_art
role: subject
sources:
  - citation: 来源文件 MinerU_markdown_202611270003853_b9f34771.md，第1章 史前时代（书名与出版信息未载）
    location: §洞穴和岩石绘画 ¶1–3；§文献综述 ¶2
    doc_id: ch01
created: 2026-11-27
updated: 2026-11-27
aliases: [洞穴壁画, 岩画, 岩石艺术]
status: active
evidence_status: source_backed
confidence: low
consensus: tentative
source_count: 1
process_ref: null
last_verified: null
review_due: null
disambiguation: 本卡是洞穴壁画与岩石绘画这一型制，不是某一洞窟，也不是阿杰尔高原岩画
links: []
location: null
tags: [史前, 岩画, 图像, 型制]
conflicts: []
change_log:
  - date: 2026-11-27
    note: 依据第1章 §洞穴和岩石绘画 ¶1–3 建卡；型制无单一作者，attribution_status 未录入
---

## 描述

**中文：** 在洞穴和岩石上描绘日常生活尤其狩猎的叙事性图像，被认为是人类制作的首批图像。同期岩体艺术不全是绘画，也有石刻，极少数是以塑性蜜蜡在岩面做出的浮雕。法国西南部与西班牙北部的洞窟绘画属旧石器时代晚期，约公元前 40000 至前 10000 年；题材以鸟、动物与狩猎场景为主，风格化大于写实。

**English:** Narrative images of daily life, above all hunting, painted on cave walls and rock faces, held to be the first images humans made. Contemporaneous rock art is not all painting: some is carved, and a very few are reliefs modelled in plastic wax on the rock. The cave paintings of southwest France and northern Spain belong to the Upper Palaeolithic, roughly 40,000–10,000 BCE; their subjects are birds, animals and hunting scenes, more stylised than realistic.

## 知识主体

**题名**

| 字段 | 值 | 证据 |
|---|---|---|
| `title_original` | 洞穴壁画 | S1 §文献综述 ¶2 |

**基本信息**

| 字段 | 值 | 证据 |
|---|---|---|
| `date` | 最古岩石艺术或上溯至 290,000 年前（学者推断可达 700,000 年）；法国西南部与西班牙北部的洞窟绘画约公元前 40000 至前 10000 年 | S1 §洞穴和岩石绘画 ¶1；§洞穴和岩石绘画 ¶2 |
| `medium_material` | 洞穴壁面与岩面；以颜料绘制，亦有石刻，极少数为塑性蜜蜡涂在岩面形成的浮雕 | S1 §洞穴和岩石绘画 ¶1 |
| `technique` | 在岩面绘制；同期岩体艺术另用刻凿与蜜蜡浮雕 | S1 §洞穴和岩石绘画 ¶1 |
| `format_structure` | 叙事性画面，多绘鸟、动物与狩猎场景；风格化大于写实 | S1 §洞穴和岩石绘画 ¶3 |

**图像与信息**

| 字段 | 值 | 证据 |
|---|---|---|
| `visual_features` | 画面以鸟、动物和狩猎场景为主；风格化程度高于写实 | S1 §洞穴和岩石绘画 ¶3 |
| `information_encoding` | 叙事性描述：把日常生活尤其狩猎的场面组织成可读的图像 | S1 §洞穴和岩石绘画 ¶1 |

**创作过程**

| 字段 | 值 | 证据 |
|---|---|---|
| `production_context` | 旧石器时代晚期，约公元前 40000 至前 10000 年，远早于新石器时代定居文化的开始 | S1 §洞穴和岩石绘画 ¶2 |

**功能与使用**

| 字段 | 值 | 证据 |
|---|---|---|
| `function_use` | 未定：能对狩猎结果产生有利影响的魔力说、洞穴作朝拜场所的宗教意义说，近年均被否定；研究者更倾向诠释为对狩猎者实际观察的描述 | S1 §洞穴和岩石绘画 ¶3 |

**评价与分析**

| 字段 | 值 | 证据 |
|---|---|---|
| `design_analysis` | 艺术家能从日常生活中筛选出重大事件并提炼为表现形式；图像亦暗示经验对文化发展的重要性 | S1 §洞穴和岩石绘画 ¶3 |
| `significance` | 被认为是人类制作的首批图像；其年代与位置学界仍有争议 | S1 §洞穴和岩石绘画 ¶1 |

**对象边界**

| 字段 | 值 | 证据 |
|---|---|---|
| `instance_boundary` | 本卡是洞穴壁画与岩石绘画这一型制，不是某一洞窟（place 另建，用 located_at 连接），也不是阿杰尔高原岩画（产地、年代与题材不同，另建卡）；不逐幅建卡 | S1 §洞穴和岩石绘画 ¶2 |

## 来源语境

§洞穴和岩石绘画 ¶1 讲最早的图像与年代争议（中央邦礼堂洞穴石刻、澳大利亚欧莱里与阿纳姆地），¶2 讲法国与西班牙的洞窟绘画及其年代，¶3 讲题材与意义之争。三段的落点不同：¶1 关心「最早」，¶2 关心「最受关注」，¶3 关心「画的是什么、为什么画」。本卡把三条并列记录，不合并成一个年代序列。原文对创作主体只以「原始艺术家」泛称，未给姓名，故不设 `attribution_status`。

## 关系

**与地点**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `located_at` | 拉斯科（`places/lascaux.md`） | 这是佩什摩尔（Pech Merle）、拉斯科（Lascaux）、哥姆洞穴（Font-de-Gaume）和西班牙北部的阿尔塔米拉（Altamira）及卡斯蒂约（El Castillo）地区发现的首批岩画 [S1 §洞穴和岩石绘画 ¶2] |

**与作品**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `associated_work` | 阿杰尔高原岩画（`works/tassili-rock-art-bce2500.md`） | 欧洲旧石器时代的洞穴壁画之后，在撒哈拉沙漠特别是阿杰尔高原可以找到这些绘画的最好的例子 [S1 §文献综述 ¶1] |

**与术语**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `part_of` | 旧石器时代（`terms/paleolithic.md`） | 学者们将它们的起源归于旧石器时代晚期 [S1 §洞穴和岩石绘画 ¶2] |

## 验证状态

单源（S1 §洞穴和岩石绘画 ¶1–3；§文献综述 ¶2），`evidence_status` 为 `source_backed`，`confidence` 为 `low`：`attribution_status` 为必填字段而源内只以「原始艺术家」泛称、未给作者，未录入，计一处缺口。

未解决：尺寸、件数、颜料成分与绘制工序源内均无；「最古」的年代（290,000 年与 700,000 年）出自学者推断，不是测定值；图像名与洞窟清单只出现在 ¶2 的举例中，未系统列出。

## 参考文献

- 来源文件 `MinerU_markdown_202611270003853_b9f34771.md`，第1章 史前时代，「洞穴和岩石绘画」第 1–3 段；「文献综述」第 2 段。

<!-- ===== 文件：step3/build/units/works/tassili-rock-art-bce2500.md　ku_id：units/works/tassili-rock-art-bce2500 ===== -->
---
title: 阿杰尔高原岩画
name_en: Tassili n'Ajjer rock paintings
type: work
sub_type: rock_art
role: subject
sources:
  - citation: 来源文件 MinerU_markdown_202611270003853_b9f34771.md，第1章 史前时代（书名与出版信息未载）
    location: §文献综述 ¶1
    doc_id: ch01
created: 2026-11-27
updated: 2026-11-27
aliases: [阿杰尔高原绘画, 撒哈拉岩画]
status: active
evidence_status: source_backed
confidence: low
consensus: tentative
source_count: 1
process_ref: null
last_verified: null
review_due: null
disambiguation: 本卡是阿杰尔高原这一批同产地、同题材的岩画，不逐幅建卡
links: []
location: null
tags: [史前, 岩画, 撒哈拉, 畜牧]
conflicts: []
change_log:
  - date: 2026-11-27
    note: 依据第1章 §文献综述 ¶1 建卡；本条证据出自文献综述而非正文，引用时须标节名
---

## 描述

**中文：** 撒哈拉沙漠、特别是阿杰尔高原的岩画，可追溯到公元前 2500 至前 1500 年。与拉斯科、阿尔塔米拉一样描绘人与动物，但题材是畜牧而非狩猎——因为到这时，畜牧已是北非该地区的重要活动。原文称这批绘画是欧洲旧石器时代洞穴壁画之后「这些绘画的最好的例子」。

**English:** Rock paintings of the Sahara, above all of Tassili n'Ajjer, dated 2500–1500 BCE. Like Lascaux and Altamira they depict humans and animals, but the subject is herding rather than hunting, since by then herding was an important activity in that part of North Africa. The source calls them the best examples of such painting after the Upper Palaeolithic cave art of Europe.

## 知识主体

**题名**

| 字段 | 值 | 证据 |
|---|---|---|
| `title_original` | 阿杰尔高原（撒哈拉沙漠）的绘画 | S1 §文献综述 ¶1 |

**基本信息**

| 字段 | 值 | 证据 |
|---|---|---|
| `date` | 公元前 2500 至前 1500 年 | S1 §文献综述 ¶1 |
| `medium_material` | 岩面绘画 | S1 §文献综述 ¶1 |
| `technique` | 绘画（源内未给颜料与绘制工序） | S1 §文献综述 ¶1 |
| `format_structure` | 人与动物同处的场面；表现畜牧情景而非狩猎情景 | S1 §文献综述 ¶1 |

**图像与信息**

| 字段 | 值 | 证据 |
|---|---|---|
| `visual_features` | 描绘人类和动物；场面以畜牧为主 | S1 §文献综述 ¶1 |
| `information_encoding` | 场面题材对应北非该地区的经济活动：畜牧在当时是重要活动 | S1 §文献综述 ¶1 |

**创作过程**

| 字段 | 值 | 证据 |
|---|---|---|
| `production_context` | 晚于欧洲旧石器时代洞穴壁画；绘于畜牧成为北非该地区重要活动的时期 | S1 §文献综述 ¶1 |

**评价与分析**

| 字段 | 值 | 证据 |
|---|---|---|
| `design_analysis` | 与拉斯科、阿尔塔米拉同样以人与动物为题材，但把狩猎场面换成了畜牧场面；题材的替换可用于判断该地区经济活动的变化 | S1 §文献综述 ¶1 |
| `significance` | 被原文称为欧洲旧石器时代洞穴壁画之后此类绘画的最好例子 | S1 §文献综述 ¶1 |

**对象边界**

| 字段 | 值 | 证据 |
|---|---|---|
| `instance_boundary` | 本卡是阿杰尔高原这一批同产地、同题材的岩画，不逐幅建卡；与洞穴壁画型制卡以产地、年代与题材区分，不合并 | S1 §文献综述 ¶1 |

## 来源语境

这条证据不在正文「洞穴和岩石绘画」节，而在「文献综述」¶1：该段讲欧洲旧石器时代洞穴壁画之后的图像传统，用撒哈拉与阿杰尔高原作后续例子，并给出年代（公元前 2500—前 1500 年）与题材（畜牧）。正文洞穴绘画节在「尽管这些图像并不是写实的绘画，它们是根」处截断，正好断在转到撒哈拉之前的位置，故本卡的证据只能取自文献综述，引用时须标节名，不能标 §洞穴和岩石绘画。

## 关系

**与地点**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `located_at` | 阿杰尔高原（`places/tassili-n-ajjer.md`，待建） | 在撒哈拉沙漠特别是阿杰尔高原可以找到这些绘画的最好的例子 [S1 §文献综述 ¶1] |

**与作品**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `associated_work` | 洞穴壁画（`works/cave-painting-bce40000.md`） | 欧洲旧石器时代的洞穴壁画之后，在撒哈拉沙漠特别是阿杰尔高原可以找到这些绘画的最好的例子 [S1 §文献综述 ¶1] |
| `associated_work` | 拉斯科洞窟壁画（`places/lascaux.md`） | 与拉斯科洞窟壁画和阿尔塔米拉壁画一样，这些图画描绘了人类和动物 [S1 §文献综述 ¶1] |

**与术语**

| 方向与关系 | 关联知识元 | 语境与证据 |
|---|---|---|
| `part_of` | 文献综述所述岩画传统（`terms/rock-art.md`，待建） | 欧洲旧石器时代的洞穴壁画之后，在撒哈拉沙漠特别是阿杰尔高原可以找到这些绘画的最好的例子 [S1 §文献综述 ¶1] |

## 验证状态

单源（S1 §文献综述 ¶1），`evidence_status` 为 `source_backed`，`confidence` 为 `low`：`attribution_status` 与 `function_use` 两项必填字段源内完全未提，未录入，计两处缺口。

未解决：作者、功能、尺寸、件数与具体遗址源内均无；年代只有一个区间，未给测年方法。另记一条定位事实：本条证据出自文献综述，若日后补入正文洞穴绘画节被截断的那半段，须回头核对两处说法是否一致。

## 参考文献

- 来源文件 `MinerU_markdown_202611270003853_b9f34771.md`，第1章 史前时代，「文献综述」第 1 段。
