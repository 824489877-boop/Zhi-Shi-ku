# 知识元类型契约 · 设计史论

> 第一步产物：类型与字段适配。只定义「什么可以建卡、建成哪一类」，不包含任何知识内容。
>
> 域画像：`profile/design-history.json`｜类型目录：`catalog/types.json`｜元数据：`catalog/metadata.json`
>
> 生成器：`adapt.py`｜生成日期：2026-11-27｜输入指纹：`5ded3d8e4c2d`
>
> **本文件为生成物，请勿手改。修改输入后运行 `python adapt.py`。**


## 一、适配结论

| 项 | 值 |
|---|---|
| 域 | 设计史论（Design History and Theory） |
| 启用类型 | 14 类 |
| 受控子类 | 123 个 |
| 类型专有字段 | 166 个 |
| 全局元数据字段 | 23 个（必填 8／派生 3／可选 12） |
| 停用类型 | 5 类（附替代路径） |

**适配原则**：类型回答的是「这条知识是什么」，不是「这个对象属于哪个行业」。因此先判断知识种类（术语、观念、流派、工艺、事件），再判断对象种类（机构、地点、作品、文本、人物）。

## 二、判定顺序（自上而下，命中即停）

| 步 | 判定问题 | 落点类型 | 说明 |
|---|---|---|---|
| ① | 一个词或固定词组可下定义？ | `term` | 先判断是不是「词」的问题。 |
| ② | 多个术语构成一个可争论的思想整体？ | `concept` | 能说清主张、可被反驳。 |
| ③ | 跨多个行动者、有共同主张与形式取向的时段性群体？ | `movement` | 有主张、有形式语汇、有时段。 |
| ④ | 一种物质材料本身，可跨作品比较？ | `material` | 不是某件产品的用料。 |
| ⑤ | 可重复、有输入与步骤的操作？ | `procedure` | 回答「怎么做」。 |
| ⑥ | 一次性、有起止时间与参与者的发生？ | `event` | 计划、举办、取消分开。 |
| ⑦ | 是集体，且由章程、职务或雇佣维系？ | `institution` | 企业、学校、博物馆、协会。 |
| ⑧ | 是可说明「在……之内」的空间实体？ | `place` | 承担空间坐标，不承担组织身份。 |
| ⑨ | 被制作、可观看或可使用的造物？ | `work` | 含建筑、产品、平面、字体、系统。 |
| ⑩ | 是文本？已刊行还是未刊？ | `publication｜archive` | 已刊归 publication，未刊归 archive。 |
| ⑪ | 是多人集合，且归属规则是血缘、地缘、身份或认同？ | `group` | 家族、族群、社群、阶层；有章程者回 institution。 |
| ⑫ | 是被命名并界定的生物分类单元？ | `taxon` | 种、亚种、属；个体归 person，只有名称归 term。 |
| ⑬ | 可指认到单个自然人？ | `person` | 最后才落到人，避免把人名当默认类型。 |

## 三、类型总表

| 类型 | 中文 | 层 | 回答的问题 | 判定测试 | 子类 | 内容字段 |
|---|---|---|---|---|---|---|
| `person` | 人物 | 核心层 | 这是谁，他/她做了什么？ | 可指认到单个自然人，且来源对其有超出姓名的实质陈述。 | 11 | 12 |
| `group` | 人群 | 域层 | 这是哪一群人，他们凭什么算作一群，做了什么？ | 由可陈述的归属规则（血缘、婚姻、地域、身份或自我认同）界定的多人集合，且来源对其构成、活动或处境有实质陈述。 | 7 | 10 |
| `taxon` | 分类群 | 域层 | 这是哪一类生物，它什么时候存在，做了什么？ | 有一个被命名并界定的生物分类单元（种、亚种或属），且来源对其形态、年代或行为有超出名称的实质陈述。 | 5 | 11 |
| `institution` | 机构 | 核心层 | 这个组织是什么，它做了什么？ | 成员资格由章程、职务或雇佣关系决定，且来源对其职能有实质陈述。 | 10 | 13 |
| `work` | 作品 | 核心层 | 这件东西是什么，它如何被设计出来？ | 被制作、可被观看或使用的造物；有可描述的形制、材料或视觉组织。 | 18 | 16 |
| `publication` | 出版物 | 核心层 | 这部出版物是什么，它主张了什么？ | 经刊行、具书目身份，可被引用到版本与页码。 | 9 | 15 |
| `archive` | 档案 | 域层 | 这份文献是什么，它记录了什么？ | 以文献形态存在、可定位到档号或叶码，且未以出版物形式流通。 | 9 | 13 |
| `term` | 术语 | 核心层 | 这个词是什么意思？ | 可下定义，指向一个具体词或固定词组，有可考的用法。例外：`period_name`、`industry_name`、`style_name`、`social_form_name` 四个子类不以「用法」为判据，改以「可界定的时段、所指范围或风格特征」为判据。 | 10 | 14 |
| `concept` | 观念 | 域层 | 这个观念主张什么？ | 需要一个以上术语才能说清的思想整体，有可辨识的主张与提出语境。 | 6 | 10 |
| `movement` | 流派 | 扩展层 | 这个流派或运动是什么，它主张并做成了什么？ | 有可辨识的共同主张与形式取向，跨越多个行动者或机构，且有可界定的时段。 | 6 | 9 |
| `material` | 材料 | 域层 | 这种材料是什么，它为什么改变了设计？ | 有可辨识的组成与性能，在多个设计中形成可比较的应用，且有可考的开发或应用时段。 | 10 | 11 |
| `procedure` | 工艺 | 域层 | 一般怎么做，为什么有效？ | 可重复、可传授，有输入、步骤与产出，且不限于一次具体发生。 | 7 | 13 |
| `event` | 事件 | 核心层 | 发生了什么，结果如何？ | 一次性、有起止时间与参与者，可与其他发生项区分。 | 9 | 11 |
| `place` | 地点 | 域层 | 这个地理实体在哪，它在设计史中是什么角色？ | 可说明「在……之内」的空间实体，有可界定的范围。 | 6 | 8 |

## 四、逐类契约


### 4.1 `person` 人物（Person）

- **层**：核心层
- **回答**：这是谁，他/她做了什么？
- **判定**：可指认到单个自然人，且来源对其有超出姓名的实质陈述。
- **边界**：与其所属机构、所参与流派分建；任职与成员关系进关系层，不写进内容。
- **本域说明**：设计史论中的人物既包括设计师，也包括企业家、教育家、理论家、工匠与工程师；不得只收名家。
- **受控子类**：`designer` 设计师、`architect` 建筑师、`craftsperson` 工匠／技师、`entrepreneur` 企业家／制造商、`theorist` 理论家／批评家、`educator` 教育家、`artist` 艺术家、`engineer` 工程师、`editor` 编者／出版人、`scholar` 学者／考古学家、`other` 其他
- **内容字段（12，完整规则见 `02-field-contract.md`）**：`name_original`、`birth_death`、`birthplace`、`nationality`、`occupation`、`active_period`、`education_training`、`expertise`、`contribution_scope`、`major_contributions`、`awards`、`boundary_note`
- **移出内容、进关系层**：父母、配偶、子女等亲缘、师承与受教关系、任职与成员身份、合作与赞助、作品归属、影响与被影响


### 4.2 `group` 人群（Group）

- **层**：域层
- **回答**：这是哪一群人，他们凭什么算作一群，做了什么？
- **判定**：由可陈述的归属规则（血缘、婚姻、地域、身份或自我认同）界定的多人集合，且来源对其构成、活动或处境有实质陈述。
- **边界**：有章程、职务或雇佣关系者归 institution；有共同主张与形式取向者归 movement；单个自然人归 person；生物分类单元归 taxon。
- **本域说明**：家族工坊、工匠世家、族群与阶层常是生产与趣味的承担者；只收有专名或有实质描述的群体，泛称（「人们」「大众」）不建卡，改作 term/social_form_name。源侧 18 张卡中有 2 张 family 卡无处安放，第四步新增此类型承接。
- **受控子类**：`family` 家族、`household` 家庭／家户、`people` 族群／民族、`community` 社群／聚落、`class` 阶层／等级、`occupation_group` 职业群体、`other` 其他
- **内容字段（10，完整规则见 `02-field-contract.md`）**：`group_name_original`、`group_name_zh`、`membership_rule`、`composition_scale`、`period_active`、`region`、`livelihood`、`internal_organization`、`representation`、`boundary_note`
- **移出内容、进关系层**：成员个人、所属机构与文化、该群体参与的展览与事件


### 4.3 `taxon` 分类群（Taxon）

- **层**：域层
- **回答**：这是哪一类生物，它什么时候存在，做了什么？
- **判定**：有一个被命名并界定的生物分类单元（种、亚种或属），且来源对其形态、年代或行为有超出名称的实质陈述。
- **边界**：具体某个个体归 person；只有名称而无形态、年代或行为陈述的归 term；社会群体归 group。
- **本域说明**：史前与人类起源章节的行动主体是物种与亚种（能人、智人、穴居人），不是个人也不是族群；此类型由第1章语料发现（6 个可区分实例），第四步新增。
- **受控子类**：`species` 种、`subspecies` 亚种、`genus` 属、`lineage` 谱系／支系、`other` 其他阶元
- **内容字段（11，完整规则见 `02-field-contract.md`）**：`taxon_name_original`、`taxon_name_zh`、`rank`、`authority`、`common_names`、`existence_range`、`geographic_range`、`morphology`、`behavior_evidence`、`taxonomic_debate`、`boundary_note`
- **移出内容、进关系层**：具体个体（考古标本、遗骸）、社会群体与族群、所属文化或工业类型


### 4.4 `institution` 机构（Institution）

- **层**：核心层
- **回答**：这个组织是什么，它做了什么？
- **判定**：成员资格由章程、职务或雇佣关系决定，且来源对其职能有实质陈述。
- **边界**：与同名建筑、品牌、母公司和前身分建；机构不是地点，也不是政治实体。
- **本域说明**：设计史论中企业、设计事务所、学校、博物馆、协会、出版社都属此类；企业的设计部门是本类高频内容，不是独立机构。
- **受控子类**：`company` 企业／制造商、`design_office` 设计事务所、`school` 学校／学院、`university` 大学、`museum` 博物馆／展陈机构、`association` 协会／团体、`publisher` 出版社／期刊社、`government_agency` 政府机构、`workshop` 工坊／工厂、`other` 其他
- **内容字段（13，完整规则见 `02-field-contract.md`）**：`official_name`、`name_zh`、`founded`、`dissolved`、`headquarters`、`functions`、`organizational_scope`、`products_services`、`design_function`、`collections`、`publishing_program`、`historical_role`、`boundary_note`
- **移出内容、进关系层**：负责人、成员、员工、上级与下属机构、前身与继承机构、委托与赞助、馆藏具体作品、建筑与地址


### 4.5 `work` 作品（Work）

- **层**：核心层
- **回答**：这件东西是什么，它如何被设计出来？
- **判定**：被制作、可被观看或使用的造物；有可描述的形制、材料或视觉组织。
- **边界**：单件作品与系列、版本、复制品分别判断；建筑在本域作为 work 的子类，不另建类型。
- **本域说明**：本域 work 覆盖产品、家具、灯具、平面、海报、字体、包装、室内、建筑、展览设计、系统、纺织、陶瓷、车辆；批量产品与单件作品同等对待。
- **受控子类**：`product` 工业产品、`furniture` 家具、`lighting` 灯具、`graphic` 平面设计、`poster` 海报、`typeface` 字体／字样、`packaging` 包装、`interior` 室内、`building` 建筑、`exhibition_design` 展览设计、`system` 设计系统／导视、`textile` 纺织、`ceramics` 陶瓷、`vehicle` 运载工具（车／船／飞行器）、`tool` 工具、`weapon` 武器／投射器、`rock_art` 岩画／石刻、`other` 其他
- **内容字段（16，完整规则见 `02-field-contract.md`）**：`title_original`、`date`、`attribution_status`、`medium_material`、`technique`、`dimensions`、`format_structure`、`visual_features`、`function_use`、`information_encoding`、`production_context`、`collection_current`、`image_assets`、`design_analysis`、`significance`、`instance_boundary`
- **移出内容、进关系层**：创作者、设计者、作坊、委托人与赞助人、收藏与所有权变迁、所属流派与机构、使用过的工艺与材料（作为对象）、相关事件


### 4.6 `publication` 出版物（Publication）

- **层**：核心层
- **回答**：这部出版物是什么，它主张了什么？
- **判定**：经刊行、具书目身份，可被引用到版本与页码。
- **边界**：未刊手稿、信件、图纸归 archive；单篇文章与其所在期刊分别判断。
- **本域说明**：设计史论的核心史料既包括专著与论文，也包括宣言、图录、样本册、期刊与年鉴；宣言的论点与图录的编排同等重要。
- **受控子类**：`monograph` 专著、`journal_article` 期刊论文、`manifesto` 宣言／纲领、`catalogue` 图录／样本册、`report` 报告、`textbook` 教材、`edited_volume` 编著／文集、`magazine_issue` 期刊／期号、`other` 其他
- **内容字段（15，完整规则见 `02-field-contract.md`）**：`title_original`、`publisher`、`publication_place`、`publication_year`、`edition`、`volume_issue`、`pages`、`language`、`identifiers`、`contents`、`core_arguments`、`methodology`、`key_concepts`、`reception`、`bibliographic_boundary`
- **移出内容、进关系层**：作者、编者、译者、所属机构与丛书、被引用与被评论、相关作品与事件


### 4.7 `archive` 档案（Archive）

- **层**：域层
- **回答**：这份文献是什么，它记录了什么？
- **判定**：以文献形态存在、可定位到档号或叶码，且未以出版物形式流通。
- **边界**：已刊行者归 publication；一封信与一部通信集分别建卡。
- **本域说明**：设计史论高度依赖未刊材料：书信、手稿、图纸、专利、厂商档案、合同、照片、剪报。它们是证据链的起点，不是出版物的附庸。
- **受控子类**：`correspondence` 书信、`manuscript` 手稿、`drawing` 图纸／草图、`patent` 专利、`catalogue_original` 原始样本／目录、`photograph` 照片、`administrative_record` 行政／企业档案、`clipping` 剪报、`other` 其他
- **内容字段（13，完整规则见 `02-field-contract.md`）**：`title_original`、`date_created`、`place_created`、`carrier`、`extent`、`language`、`content_summary`、`shelfmark`、`provenance`、`publication_status`、`transcription_status`、`access_note`、`boundary_note`
- **移出内容、进关系层**：作者与收信人、保管机构、所属档案系列、被刊录于何出版物、涉及的人物与作品


### 4.8 `term` 术语（Term）

- **层**：核心层
- **回答**：这个词是什么意思？
- **判定**：可下定义，指向一个具体词或固定词组，有可考的用法。例外：`period_name`、`industry_name`、`style_name`、`social_form_name` 四个子类不以「用法」为判据，改以「可界定的时段、所指范围或风格特征」为判据。
- **边界**：需要多个术语才能说清的思想整体归 concept；可重复的操作归 procedure。
- **本域说明**：设计史论的术语包括风格名、原则名、分类名与技术词；译名争议是本域常态，译名状态必须与定义分开记录。
- **受控子类**：`concept_name` 概念名称、`design_principle` 设计原则、`classification` 分类名称、`technical_term` 技术术语、`translation_term` 译名／对译词、`period_name` 时期名、`industry_name` 考古学文化／工业类型、`style_name` 风格名、`social_form_name` 社会形态名、`other` 其他
- **内容字段（14，完整规则见 `02-field-contract.md`）**：`term_original`、`term_original_language`、`term_zh`、`translation_status`、`definition`、`scope_note`、`time_range`、`characteristics`、`etymology`、`earliest_use`、`usage_history`、`distinctions`、`translation_note`、`boundary_note`
- **移出内容、进关系层**：提出者、上位、下位与相邻术语、使用该术语的流派与文献、作为实例的作品


### 4.9 `concept` 观念（Concept）

- **层**：域层
- **回答**：这个观念主张什么？
- **判定**：需要一个以上术语才能说清的思想整体，有可辨识的主张与提出语境。
- **边界**：单词可定义者归 term；有组织形式与成员者归 movement；具体一次发生归 event。
- **本域说明**：设计史论的理论层主要落在本类：功能主义、机器美学、为所有人的设计、可持续设计等，都是可争论的主张而非固定定义。
- **受控子类**：`design_theory` 设计理论、`ideology` 意识形态、`doctrine` 教义／信条、`program` 纲领／方案、`critique` 批评立场、`other` 其他
- **内容字段（10，完整规则见 `02-field-contract.md`）**：`concept_original`、`concept_zh`、`proposition`、`constituent_terms`、`context`、`period`、`evolution`、`impact`、`critiques`、`boundary_note`
- **移出内容、进关系层**：提出者与追随者、承载文献、所属流派、作为例证的作品


### 4.10 `movement` 流派（Movement）

- **层**：扩展层
- **回答**：这个流派或运动是什么，它主张并做成了什么？
- **判定**：有可辨识的共同主张与形式取向，跨越多个行动者或机构，且有可界定的时段。
- **边界**：单一机构归 institution；单一主张归 concept；仅时间段与风格描述而无主张者，作为 term 的风格名处理。
- **本域说明**：工艺美术运动、新艺术、风格派、包豪斯、流线型、后现代主义等，是设计史论分期的基本单位；源体系把它塞进 culture 或 event 子类，会丢失其主张层。
- **受控子类**：`style` 风格、`movement` 运动、`school_of_thought` 学派、`reform_movement` 改革运动、`avant_garde` 先锋派、`other` 其他
- **内容字段（9，完整规则见 `02-field-contract.md`）**：`movement_original`、`movement_zh`、`period`、`geography`、`defining_claims`、`formal_repertoire`、`diffusion`、`historiography`、`boundary_note`
- **移出内容、进关系层**：代表人物与机构、代表作品、前后继承的流派、相关展览与出版物


### 4.11 `material` 材料（Material）

- **层**：域层
- **回答**：这种材料是什么，它为什么改变了设计？
- **判定**：有可辨识的组成与性能，在多个设计中形成可比较的应用，且有可考的开发或应用时段。
- **边界**：具体一件产品的用料归 work；加工方法归 procedure；材料作为知识对象单独建卡。
- **本域说明**：弯曲木、胶合板、钢管、铝、胶木、注塑塑料、玻璃纤维等，是设计史论解释形式变化的物质前提；第四步按第1章语料（火石、石英、玄武岩、绿岩、黏土、骨角、木材）核定为满足 ≥5 实例，由扩展层转正式域层类型。
- **受控子类**：`metal` 金属、`wood` 木材、`plastic` 塑料／合成材料、`glass` 玻璃、`ceramic` 陶瓷、`textile` 纺织材料、`composite` 复合材料、`paper` 纸与纸基材料、`stone` 石料、`other` 其他
- **内容字段（11，完整规则见 `02-field-contract.md`）**：`material_name_original`、`material_name_zh`、`composition`、`properties`、`development_period`、`applications`、`constraints`、`supply_economics`、`environmental_note`、`significance`、`boundary_note`
- **移出内容、进关系层**：开发者与专利人、使用该材料的作品、相关工艺、供应企业与产地


### 4.12 `procedure` 工艺（Procedure）

- **层**：域层
- **回答**：一般怎么做，为什么有效？
- **判定**：可重复、可传授，有输入、步骤与产出，且不限于一次具体发生。
- **边界**：只描述「怎么做」；「是什么」归 term，材料本身归 material，一次实施归 event。
- **本域说明**：设计史论中的工艺既包括制造工艺，也包括设计方法与制图、打样、印刷、连接、表面处理等可复用操作。
- **受控子类**：`manufacturing` 制造工艺、`craft_technique` 手工艺技法、`design_method` 设计方法、`finishing` 表面处理、`assembly` 连接与装配、`analytical_method` 分析方法、`other` 其他
- **内容字段（13，完整规则见 `02-field-contract.md`）**：`action_name`、`purpose`、`inputs`、`tools_equipment`、`process_steps`、`operating_mechanism`、`outputs`、`constraints`、`quality_criteria`、`roles`、`period_developed`、`historical_context`、`boundary_note`
- **移出内容、进关系层**：发明者与实践者、使用该工艺的作品、相关材料、实施该工艺的事件与企业


### 4.13 `event` 事件（Event）

- **层**：核心层
- **回答**：发生了什么，结果如何？
- **判定**：一次性、有起止时间与参与者，可与其他发生项区分。
- **边界**：持续多年的运动归 movement；制度化的常设机构归 institution；反复举办的系列展作为 event 的一个实例建卡。
- **本域说明**：展览、竞赛、创校、会议、改革、罢工、法规颁布、产品发布，是设计史论的关键节点；计划、举办与取消必须分开。
- **受控子类**：`exhibition` 展览、`competition` 竞赛／征集、`founding` 创立／创校、`conference` 会议／大会、`reform` 改革／改制、`strike` 罢工／冲突、`publication_event` 发布／出版事件、`disaster` 事故／灾害、`other` 其他
- **内容字段（11，完整规则见 `02-field-contract.md`）**：`event_original`、`event_zh`、`date_range`、`location_note`、`cause`、`process`、`result`、`legacy`、`key_dates`、`scale_note`、`boundary_note`
- **移出内容、进关系层**：参与者与组织者、举办地点、相关作品与出版物、所属流派与机构


### 4.14 `place` 地点（Place）

- **层**：域层
- **回答**：这个地理实体在哪，它在设计史中是什么角色？
- **判定**：可说明「在……之内」的空间实体，有可界定的范围。
- **边界**：机构、建筑与地点分建：机构是组织，建筑是 work，地点承担空间坐标与区域角色。
- **本域说明**：设计史论中的地点常承担产业区、设计中心、殖民地与原料产地的角色；不要把研究时期写成地点存续期。
- **受控子类**：`city` 城市、`region` 区域、`site` 遗址／场地、`campus` 园区／校区、`district` 街区／产业区、`other` 其他
- **内容字段（8，完整规则见 `02-field-contract.md`）**：`modern_name`、`historical_names`、`coordinates`、`spatial_scope`、`administrative_context`、`period_role`、`relation_to_design`、`boundary_note`
- **移出内容、进关系层**：相关人物与机构、相关作品与事件、行政归属变更（作为事件）

## 五、未启用类型与替代路径

停用不等于不存在，而是本域不为其单独建卡；信息由替代路径承载，不丢失。

| 类型 | 中文 | 停用理由 | 替代路径 |
|---|---|---|---|
| `family` | 家族 | 第四步部分推翻：家族不再作为独立类型，但作为 `group/family` 子类启用——源侧 18 张卡中有 2 张 family 卡（Aldobrandini、Borghese）在停用后无处安放，且家族不符合 institution 的判据（章程／职务／雇佣）。 | 建 `group`，子类 `family`；成员逐个建 `person`；家族企业、家族工场有章程或雇佣者建 `institution`；亲缘仍可进关系层。 |
| `polity` | 政治主体 | 立法、征税、外交等统治行为不是本域常规知识对象。 | 政府机构建 institution，子类 government_agency；政策过程建 event。 |
| `civilization` | 文明 | 跨国家阶段的最大文化单位过粗，无法支撑设计史论的具体论证。 | 以 place 承担地域，以 movement 承担跨地域的风格与主张。 |
| `culture` | 文化 | 弥散共享的文化形态缺少可判定边界，容易变成不可反驳的标签。 | 有主张与成员者建 movement；可定义的词建 term；思想整体建 concept。 |
| `building` | 建筑 | 本域把建筑视为被设计的作品，单列类型会切断与产品、室内的可比性。 | 建 work，子类 building；建筑所在空间建 place。 |
