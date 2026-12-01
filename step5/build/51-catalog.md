# 分类账（第五步之一）

> 逐对象的角色与准入判定。56 个对象，三态由四问算出。
>
> 生成器：`step5/admission.py`｜生成日期：2026-12-02｜输入指纹：`5e214ac598cf`

## 一、总量

| 项 | 数 | 说明 |
|---|---|---|
| 对象 | 56 | 本章出现的、需要判定的对象 |
| admit 建卡 | 45 | 其中已建卡 45，待建 0 |
| pending 待决 | 4 | 有断言或端点，身份／范围／区分未定 |
| reject 不建 | 7 | 全部进 mention 表，写明复活条件 |
| 角色分布 | subject 41/actor 6/context 2/source_document 3/mention_only 1/subject_matter 1/apparatus 2 | 七种角色都有实例 |

## 二、admit：按类型归组

### `work` 作品（13 个，已建 13）

| 对象 | 角色 | 类型／子类 | 判据 | 定位 | 规则 |
|---|---|---|---|---|---|
| 手斧（型制） | `subject` | `work/tool`（type） | 型制级：来源以类名陈述形制、工艺与用途；同型制实物不重复建卡。 | ch01:L42 | R7 |
| 图1.02 阿舍利手斧（单件） | `subject` | `work/tool`（instance） | 单件级：有图注、年代区间与形制描述；与型制卡并存，用 instance_of 连接。 | ch01:L64 | R7 |
| 图1.01 奥杜韦砍斫器 | `subject` | `work/tool`（instance） | 有出土地与工业归属的单件，图注即定位锚点。 | ch01:L56 | R7 |
| 图1.03 奥瑞纳 Mode 4 长火石刀 | `subject` | `work/tool`（instance） | 图注给年代（公元前37,000—28,000），正文给工艺（精制岩心）。 | ch01:L77 | R7 |
| 图1.04 绿岩斧（兰代尔派克产品） | `subject` | `work/tool`（instance） | 图注给产地与年代；与工场卡用 produced_at 连接，不合并。 | ch01:L89 | R7 |
| 图1.05 陶制炊具 | `subject` | `work/ceramics`（instance） | 具体一件器物；黏土作为材料另建 material/ceramic。 | ch01:L106 | R7 |
| 陶罐（型制） | `subject` | `work/ceramics`（type） | 型制级：来源陈述其形制恒定、功能未变与装饰做法；与图1.05 单件卡并存。 | ch01:L110 | R7 |
| 独木舟 | `subject` | `work/vehicle`（type） | 被制作、可使用的水上运载工具；work/vehicle 已扩义为「运载工具（车／船／飞行器）」。 | ch01:L79 | R7 |
| 候姆皋弓（Holmgaard bow） | `subject` | `work/weapon`（instance） | 有专名、年代（约公元前9,000年）与工艺陈述，是单件不是型制。 | ch01:L79 | R7 |
| 镰刀 | `subject` | `work/tool`（type） | 型制级：有年代区间、复合结构与使用动作（拉锯）的陈述。 | ch01:L100 | R7 |
| 扁斧 | `subject` | `work/tool`（type） | 型制级：有形制（横向石片）、复合构造与用途清单；与手斧靠刃向区分。 | ch01:L98 | R7 |
| 洞穴壁画 | `subject` | `work/rock_art`（type） | 型制级：图像是被制作的造物；洞窟本身另建 place/site，用 located_at 连接。 | ch01:L114 | R7 |
| 阿杰尔高原岩画 | `subject` | `work/rock_art`（type） | 与洞穴壁画同型制、不同产地与年代（畜牧题材）；不逐幅建卡。 | ch01:L126 | R7 |

### `term` 术语（11 个，已建 11）

| 对象 | 角色 | 类型／子类 | 判据 | 定位 | 规则 |
|---|---|---|---|---|---|
| 奥杜韦文化（Oldowan） | `subject` | `term/industry_name` | 命名来源、发现者、年代与技术特征齐备；没有主张与成员名册，不是 movement。 | ch01:L38 | R7 |
| 阿舍利（Acheulean） | `subject` | `term/industry_name` | 有命名来源地、年代区间、器物组合与技术特征，可定义可比较。 | ch01:L40 | R7 |
| 奥瑞纳（Aurignacian） | `subject` | `term/industry_name` | 有年代、地域、器物组合与命名来源村；与阿舍利靠年代与组合区分。 | ch01:L77 | R7 |
| 莫斯特（Mode 3） | `subject` | `term/industry_name` | 由勒瓦卢瓦工序与穴居人关联界定；与 Mode 3 的档位名互为别名，卡片记 usage_history。 | ch01:L75 | R7 |
| 绳文（Jomon） | `subject` | `term/industry_name` | 兼指文化与时期，sub_type 单值：取考古学文化，时期义写进 scope_note。 | ch01:L110 | R7 |
| Mode 1—Mode 5 | `subject` | `term/classification` | 五档是分类体系的档位名，不是可争论的思想整体；与具体工业名（奥杜韦、莫斯特）不同层。 | ch01:L40 | R7 |
| 石器时代 | `subject` | `term/period_name` | 可界定时段的名称；不以「有可考用法」为判据（子类例外）。 | ch01:L83 | R7 |
| 旧石器时代 | `subject` | `term/period_name` | 有明确起止年代与内部三分；与石器时代是包含关系，在关系层表达。 | ch01:L83 | R7 |
| 中石器时代 | `subject` | `term/period_name` | 有起止年代与地域差异说明。 | ch01:L83 | R7 |
| 新石器时代 | `subject` | `term/period_name` | 有起止年代、定居与农业转型的实质陈述；本书叙事以它为起点。 | ch01:L83 | R7 |
| 狩猎者和采集者（泛称） | `subject` | `term/social_form_name` | 不是一个群体，而是一个社会形态名：无专名、无构成，group 的判据不成立；作为术语可定义可比较。 | ch01:L16 | R7 |

### `place` 地点（5 个，已建 5）

| 对象 | 角色 | 类型／子类 | 判据 | 定位 | 规则 |
|---|---|---|---|---|---|
| 兰代尔派克斧头工场 | `subject` | `place/site` | 只有地名与产出，没有成员、章程、职务或雇佣陈述，不构成 institution。 | ch01:L98 | R7 |
| 英国湖区 | `subject` | `place/region` | 有原料产地与开采功能的陈述；与工场卡分开，前者是区域、后者是生产点。 | ch01:L98 | R7 |
| 奥杜韦峡谷 | `subject` | `place/site` | 有命名来源与首批发现地的陈述，是考古学文化的命名锚点。 | ch01:L38 | R7 |
| 拉斯科洞窟 | `subject` | `place/site` | 洞窟是空间实体，不是被设计的造物；洞内壁画另建 work/rock_art。 | ch01:L116 | R7 |
| 阿纳姆地 | `subject` | `place/region` | 有遗迹数量与图像类型的陈述，是区域级空间单元。 | ch01:L114 | R7 |

### `person` 人物（4 个，已建 4）

| 对象 | 角色 | 类型／子类 | 判据 | 定位 | 规则 |
|---|---|---|---|---|---|
| 路易斯·利基（Louis Leakey） | `actor` | `person/scholar` | 有身份、时间与发现行为的陈述，是行动者不是研究对象。 | ch01:L38 | R7 |
| 托姆森（Thomsen） | `actor` | `person/scholar` | 有生卒、国别、职业与「系统总结三时代」的行为；是三时代体系的提出者。 | ch01:L81 | R7 |
| 丹尼尔·威尔逊（Daniel Wilson） | `actor` | `person/scholar` | 有生卒、职业、模仿排列与 1851 年发表专著的陈述。 | ch01:L81 | R7 |
| 刘易斯·芒福德（Lewis Mumford） | `actor` | `person/theorist` | 有著作与观点（文明／文化的区分）的实质陈述。占位标题里的英文名取自常见译名，待核。 | ch01:L16 | R7 |

### `taxon` 分类群（3 个，已建 3）

| 对象 | 角色 | 类型／子类 | 判据 | 定位 | 规则 |
|---|---|---|---|---|---|
| 能人（Homo habilis） | `subject` | `taxon/species` | 有学名、存续年代与工具行为陈述，是可界定的分类单元，不是单个自然人。 | ch01:L8 | R7 |
| 智人（Homo sapiens） | `subject` | `taxon/species` | 有起源年代、迁徙与工具行为的连续陈述；与能人靠学名与年代区分。 | ch01:L18 | R7 |
| 穴居人（尼安德特人） | `subject` | `taxon/subspecies` | 由体质与共存年代界定，是亚种不是社会群体；与智人分建两卡。 | ch01:L75 | R7 |

### `publication` 出版物（3 个，已建 3）

| 对象 | 角色 | 类型／子类 | 判据 | 定位 | 规则 |
|---|---|---|---|---|---|
| 《人类进化过程》（The Transformations of Man） | `source_document` | `publication/monograph` | 建卡时改判角色（原 subject）：本章借其「文化／文明」区分来界定「文明」一词，属据它立论，不是把它当研究对象；C11 要求台账与卡一致，故在此改判。已刊行的书，有作者与书名；本章转述其一处论点，「内容与论证」整节省略，不按书名推测其余。 | ch01:L16 | R7 |
| 《世界历史：新观点》（庞廷） | `source_document` | `publication/monograph` | 正文说明其叙事框架被采用，属证据文献；与只在书目列出的条目区别在此。 | ch01:L130 | R7 |
| 《世界历史》（罗伯茨） | `source_document` | `publication/monograph` | 与庞廷同列，被采用为世界史叙事范例。 | ch01:L130 | R7 |

### `material` 材料（2 个，已建 2）

| 对象 | 角色 | 类型／子类 | 判据 | 定位 | 规则 |
|---|---|---|---|---|---|
| 黏土 | `subject` | `material/ceramic` | 有可辨识组成与可塑性，在多件器物上形成可比较的应用，且有可考的应用时段。 | ch01:L110 | R7 |
| 绿岩 | `subject` | `material/stone` | 有产地（湖区）、加工特性（不宜打片、宜磨制）与跨器物的应用。 | ch01:L98 | R7 |

### `procedure` 工艺（1 个，已建 1）

| 对象 | 角色 | 类型／子类 | 判据 | 定位 | 规则 |
|---|---|---|---|---|---|
| 勒瓦卢瓦技术（Levallois） | `subject` | `procedure/craft_technique` | 有输入（石核）、步骤（通体修理）与产出（预定形状石片），可重复可传授。 | ch01:L75 | R7 |

### `concept` 观念（1 个，已建 1）

| 对象 | 角色 | 类型／子类 | 判据 | 定位 | 规则 |
|---|---|---|---|---|---|
| 三时代体系 | `subject` | `concept/doctrine` | 一条可被反驳的分期主张，有提出者、目的与年代；不是单个词。 | ch01:L16 | R7 |

### `institution` 机构（1 个，已建 1）

| 对象 | 角色 | 类型／子类 | 判据 | 定位 | 规则 |
|---|---|---|---|---|---|
| 丹麦国家博物馆 | `actor` | `institution/museum` | 有职能（收藏与陈列）与机构身份的陈述；馆舍建筑与所在城市另建。 | ch01:L81 | R7 |

### `group` 人群（1 个，已建 1）

| 对象 | 角色 | 类型／子类 | 判据 | 定位 | 规则 |
|---|---|---|---|---|---|
| 阿纳姆地原住民艺术家 | `actor` | `group/people` | 有地域、身份归属与创作行为的陈述；不是单个自然人。 | ch01:L114 | R7 |

## 三、pending：待决（4 个）

待决不建卡。每一行必须写清等什么——他章材料到位后重判，不必重新消歧。

| 对象 | 角色 | 类型／子类 | 判据 | 定位 | 规则 |
|---|---|---|---|---|---|
| 东非直立人／直立猿人 | `subject` | — | 只与能人并列出现，来源未就其自身作陈述；但它是奥杜韦工具制造者的端点，位置不可替代。 | ch01:L38 | R4 |
| 书写系统 | `subject` | — | 有出现时间与地点的断言，但「书写系统」与文字、符号、标记在本章混用，范围未定；本章无构成与机制陈述。 | ch01:L26 | R5 |
| 丹麦（国） | `context` | — | 只作候姆皋弓的保存地出现，来源未对丹麦自身作陈述；但它是出土／收藏关系的端点。 | ch01:L79 | R4 |
| 美索不达米亚 | `context` | — | 只作书写系统出现地出现，无对自身的陈述；属背景角色，不建卡。 | ch01:L26 | R4 |

## 四、reject：不建（7 个）

不建卡的三种原因都在这一节里，明细与复活条件见 `52-mention.md`。

| 对象 | 角色 | 类型／子类 | 判据 | 定位 | 规则 |
|---|---|---|---|---|---|
| 《视觉艺术：历史》（Honour & Fleming） | `apparatus` | — | 只在「对我也有所帮助」中列出，未说明其内容被采用；按作者与书名的书目条目处理。 | ch01:L130 | R1 |
| 《艺术史》（Stokstad） | `apparatus` | — | 与上一行同判：艺术史调查文本，泛列参考，不作依据。 | ch01:L130 | R1 |
| 绳纹按压图案／重复几何图形 | `subject_matter` | — | 是器物表面的纹样，属作品的视觉特征；来源对它的陈述（装饰冲动）落点在陶罐卡上。 | ch01:L110 | R1 |
| 复合工具 | `subject` | — | 「复合」是构造属性不是类型：写进具体作品的 format_structure，装配操作归 procedure/assembly。 | ch01:L79 | R6 |
| 碳年代测定技术 | `subject` | — | 只作方法名出现，没有输入、步骤与产出；按 R3 判不建。 | ch01:L114 | R3 |
| 心形斧／锥形斧／卵形斧 | `subject` | — | 手斧的形态变体，写进手斧卡的 visual_features；三个变体不各建一卡。 | ch01:L42 | R6 |
| 坦桑尼亚 | `mention_only` | — | 仅作国名定位，无陈述，也不是关系端点（端点是奥杜韦峡谷）。 | ch01:L38 | R1 |

## 五、与第四步判例的交叉核对

第四步的 `hard-cases.json` 判的是类型，第五步判的是建不建。同一对象两边都有时，类型必须一致。

共 33 条判例，与本台账重名的对象全部一致：类型相同、或第四步判「不建卡」而第五步判 pending／reject。
