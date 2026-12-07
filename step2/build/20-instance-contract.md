# 知识元实例契约 · 一张卡的确切形态

> 第二步产物：把类型与字段契约落到可填、可校验的卡片结构上。只定义形态，不含任何史实。
>
> 域画像：`profile/design-history.json`｜类型目录：`catalog/types.json`｜源抽取：`step2/extracted/sources.json`
>
> 生成器：`step2/build_instances.py`｜第二步｜输入指纹：`eeaca8636f71`


## 一、一条知识元由四层构成

| 层 | 载体 | 装什么 | 判定标准 | 谁能改 |
|---|---|---|---|---|
| 元数据 | 卡顶部 YAML frontmatter | 身份、溯源、治理、检索 | 缺了就无法定位或无法校验 | 人工填身份类，派生类由流程写 |
| 内容 | 正文第一节至第八节 | 对象自身的属性与知识 | 描述这个对象「是什么、怎么样」 | 人工／Agent 写，逐值带证据 |
| 关系 | `## 关系` 一节（展示）＋关系记录表（机器层） | 指向另一个知识元 | 需要一个受控谓词和两个端点 | 只在关系审查中写 |
| 证据 | `evidence/<type>/<slug>.md` 九列侧车 | 每个值的来源与范围 | 一个值一行，可回访 | 证据流程写 |

**硬边界**：内容区不得出现需要指向另一个知识元的字段。亲缘、师承、任职、成员、创作、委托、赞助、收藏、所有权、影响、继承、代表作，一律进关系层（来源：`00-通用规则与元数据.md` 第 1 节三部分分工表）。


## 二、文件放在哪、叫什么

| type | 中文 | 固定目录 | 文件名模式 |
|---|---|---|---|
| `person` | 人物 | `03-knowledge/units/persons/` | `<firstname-lastname>.md` |
| `institution` | 机构 | `03-knowledge/units/institutions/` | `<english-name-dashed>.md` |
| `work` | 作品 | `03-knowledge/units/works/` | `<work-title-dashed>-<year>.md` |
| `publication` | 出版物 | `03-knowledge/units/publications/` | `<title-dashed>.md` |
| `archive` | 档案 | `03-knowledge/units/archives/` | `<title-or-shelfmark-dashed>.md`（沿 publication 规则：题名短横线；以档号登记时用档号） |
| `term` | 术语 | `03-knowledge/units/terms/` | `<english-term-dashed>.md` |
| `concept` | 观念 | `03-knowledge/units/concepts/` | `<english-concept-dashed>.md`（沿 term 规则：英文概念名短横线） |
| `movement` | 流派 | `03-knowledge/units/movements/` | `<english-movement-dashed>.md`（沿 term 规则：英文流派名短横线，不加 -movement 后缀） |
| `material` | 材料 | `03-knowledge/units/materials/` | `<english-material-dashed>.md`（沿 term 规则：英文材料名短横线，不加 -material 后缀） |
| `procedure` | 工艺 | `03-knowledge/units/procedures/` | `<english-gerund-dashed>.md` |
| `event` | 事件 | `03-knowledge/units/events/` | `<event-description-dashed>.md` |
| `place` | 地点 | `03-knowledge/units/places/` | `<english-place-name-dashed>.md` |
| `taxon` | 分类群 | `03-knowledge/units/taxa/` | `<genus-species>.md`（双名法小写连字符：homo-habilis；只到属时用属名；不加 -taxon 后缀） |
| `group` | 人群 | `03-knowledge/units/groups/` | `<english-group-dashed>.md`（沿 term 规则：英文群体名短横线；家族用姓氏，不加 -family 后缀） |

命名禁忌（源：`taxonomy.md` 命名禁忌，共 9 条）：

1. 禁止使用 doc-id 前缀
2. 禁止在 publications 目录使用 -publication 后缀
3. 禁止使用中文拼音
4. 禁止使用空格（用短横线 - 代替）
5. 禁止使用特殊字符（只允许 a-z、0-9、连字符 -）
6. 禁止 type 值使用复数形式
7. 禁止在 works 目录的文件名中包含 -work/-product 后缀
8. 禁止在 procedures 目录的文件名中包含 -procedure/-method 后缀
9. 禁止在 places 目录的文件名中包含 -place/-location 后缀

年份后缀（源：`taxonomy.md` 年份后缀规则）：作品与事件必须带年份后缀，无确切日期的抽象作品可省略。
- 精确年份：-1858
- 年代范围：-1849-1854（不超过4位数字则用连字符分隔）
- 世纪描述：19th-century-national-statistics-movement.md（用序数词非数字）

证据侧车与卡片同 slug：`03-knowledge/evidence/<type>/<slug>.md`。


## 三、frontmatter：23 个字段，只放身份与治理

| 字段 | 档 | 级别 | 形式 | 规则 |
|---|---|---|---|---|
| `title` | T0 | 必填 | 字符串 | 格式为「中文名（English Name）」。同名对象须加消歧限定，如朝代、领域或生卒。 |
| `name_en` | T0 | 必填 | 字符串 | 取自来源或可审查的权威记录；不得由文件名反推。无可靠英文名时用明确标注的转写，并在 disambiguation 或内容区说明依据。 |
| `type` | T0 | 必填 | 枚举：本域启用的类型 id 之一 | 回答「这条知识是什么」，不是「对象属于哪个行业」。取值必须与所在目录一致。 |
| `sub_type` | T0 | 必填 | 枚举：该类型的受控子类 | 未列入受控表的取值一律非法。子类决定字段模板，不得自造。 |
| `role` | T0 | 必填 | 枚举：subject / actor / context / source_document 之一（mention_only / subject_matter / apparatus 不可建卡） | 回答「这个对象在这项研究里扮演什么」，与 type 正交，不可互相替代。未通过准入四问的对象不得建卡，因此卡上只允许四个可建卡角色。 |
| `sources` | T0 | 必填 | 对象数组 | 每条含 citation、location、doc_id。location 精确到章、印刷页或行段；网页来源精确到小节并记访问日期。 |
| `created` | T0 | 必填 | YYYY-MM-DD | 建卡日期。修订生产文件时不得重置此日期。 |
| `updated` | T0 | 必填 | YYYY-MM-DD | 最近一次实质修订日期；纯格式调整不改此值。 |
| `aliases` | T0 | 可选 | 字符串数组 | 真实存在的异名、旧名、译名变体。相邻但不同的对象不得并作别名。 |
| `status` | T0 | 可选 | 枚举：active ／ superseded | 默认 active。被替代时写 superseded，并在关系层指向替代者；不删除文件。 |
| `evidence_status` | T1 | 派生 | 枚举：unverified ／ source_backed ／ partially_verified ／ externally_verified ／ model_supported | 由逐条陈述的证据推导，整卡取最低值。单源封顶 source_backed。不得手填。 |
| `confidence` | T1 | 派生 | 枚举：low ／ medium ／ high | 由证据缺口、独立性与一致性推导；不得由来源数量机械推导。 |
| `consensus` | T1 | 可选 | 枚举：tentative ／ confirmed ／ disputed | 默认 tentative。confirmed 仅在人工确认后写入；模型写完不等于确认。 |
| `source_count` | T1 | 派生 | 整数 | 等于 sources 去重后的条目数；不是独立来源数。 |
| `process_ref` | T1 | 可选 | 路径字符串 | 指向阅读、对齐或裁决记录；只在确有过程文件时填写，不复制过程正文进卡。 |
| `last_verified` | T1 | 可选 | YYYY-MM-DD 或 null | 仅在实际发生核对后填写；内容区须说明该次核对覆盖了什么。 |
| `review_due` | T1 | 可选 | YYYY-MM-DD 或 null | 无明确复查安排不制造日期。到期不表示此前内容一定正确。 |
| `disambiguation` | T2 | 可选 | 字符串 | 同名、同题、不同版本之间的区分依据；不写研究结论。 |
| `links` | T2 | 可选 | 对象数组：scheme、id、url | 只接受同粒度、可复核的记录。链接存在不等于已读或已验证。 |
| `location` | T2 | 可选 | 字符串 | 用于快速定位，不替代 place 知识元；不得把研究时期写入此处。 |
| `tags` | T2 | 可选 | 字符串数组 | 检索用。标签共现不是关系，不进入图谱。 |
| `conflicts` | T2 | 可选 | 对象数组：claim、sources、note | 并列各来源的不同说法及定位；不裁决为单一事实，不因冲突删卡。 |
| `change_log` | T2 | 可选 | 对象数组：date、note | 每次实质修改一行，写清改了什么与依据；不记流水账。 |

### `sources[]` 的嵌套结构（源：`00-通用规则与元数据.md` 2.1，共 17 个路径）

| 路径 | 形式 | 要求 |
|---|---|---|
| `title` | 字符串，单值 | `中文名（English name）`。人物有据全名优先；无通行译名时采用忠实暂译并在内容注明；书信可用双语描述性题名 |
| `name_en` | 字符串，单值 | 与 title 中的英文名指向同一对象；英文惯用名与意大利语等原语名分清 |
| `type` | 受控字符串 | `person` / `family` / `institution` / `place` / `work` / `archive` / `term` / `procedure` / `event` |
| `evidence_status` | 受控字符串 | 依真实支持情况填写；整卡状态不代替逐事实的证据范围 |
| `sources` | 对象列表，允许多条 | 登记实际采用的来源；不同非连续页段分别定位，或逐段说明对应关系 |
| `sources[].citation` | 字符串 | 来源书目信息，默认 Chicago 17；详见第8节 |
| `sources[].location` | 字符串 | 书籍明写章节、印刷页、必要的 PDF 页及行段；网页用实际小节／属性／记录位置 |
| `sources[].sentence_summary` | 字符串 | 对支持本卡内容的句意作简短转述；不是逐字引文，也不是整本书的泛泛介绍 |
| `sources[].original_quotes` | 对象列表，按原书出处启用 | 保存实际原书摘录；无原书直接出处的来源不造空引文占位 |
| `sources[].original_quotes[].source_span` | 字符串 | 每条摘录自己的精确定位；不连续位置分条 |
| `sources[].original_quotes[].text` | 原语言字符串，可用块标量 | 保留实际原文和断行；不把句意摘要反译为引文，不把 OCR 冒称扫描页逐字校勘 |
| `sources[].evidence_ref` | 定位对象 | 用于本地可追溯来源的原始定位；外部网页按实际 URL、访问日期、记录／版本定位，不伪填下列本地路径 |
| `sources[].evidence_ref.doc_id` | 字符串 | 实际来源标识，须能与来源登记／过程证据对应 |
| `sources[].evidence_ref.source_file` | 路径字符串 | 实际来源文件路径；不得填不存在的假路径 |
| `sources[].evidence_ref.source_span` | 字符串 | 具体行范围及适用的印刷页、PDF 页；来源版本指纹可引用登记和过程，不在每卡重复全清单 |
| `created` | `YYYY-MM-DD` | 对应实际创建日期 |
| `updated` | `YYYY-MM-DD` | 对应实际更新日期；不能代替验证日期 |
> 原则：有原书直接出处才写 `original_quotes`；外部网页不虚构本地文件与行号。`source_count` 由 `sources` 长度派生，不得手填。


## 四、正文十二节：一节只干一件事

| 节 | 必填 | 应写什么 | 不合格写法 |
|---|---|---|---|
| `## 描述` | 是 | 中英双语，语义对应，1–3 句。写对象是什么、边界在哪、与本体系的关系。不得用「本来源限于……」替代对象描述。 | 只写“本来源限定于……” |
| `## 知识主体` | 是 | 按类型填写专有字段。单值用散文，多条目用表格且末列为证据；每个值可追溯。关系不得写入本节。 | 把材料、步骤、贡献等整组替换成一句范围声明 |
| `## 来源语境` | 是 | 本来源的语境、条件、例外与覆盖范围；区分来源的概括与撰写者的分析。 | — |
| `## 外部补足` | 可选 | 外部材料提供的新增知识，附来源与归属 | 只剩一个 URL 或“仅供身份导航” |
| `## 历史意义` | 可选 | 对象在具体历史条件中的作用；区分来源评价与研究分析 | “具有重要意义”等无对象内容的套话 |
| `## 评价与争议` | 可选 | 具名评价与撰写者判断分开，不把批评写成定论。无实质内容整节省略。 | — |
| `## 比较与研究问题` | 可选 | 相似与差异、可追问的联系、尚未证实的解释 | 因未构成正式关系而删去全部比较线索 |
| `## 在层级体系中的位置` | 可选 | 对哪个研究问题提供什么材料，承担什么角色 | “本次调整后关系保持不变” |
| `## 关系` | 是 | 按宾语类型分组，每行一个受控谓词，链接到对方卡。无关系写「（暂无）」，不写推测。 | 清空链接或仅复制 `relations: []` |
| `## 验证状态` | 是 | 当前证据范围、方法、日期、差异及未解决事项 | 单个身份命中后宣称全部内容通过 |
| `## 验证历史` | 可选 | 以前验证了什么、平台、URL、日期及结论是否被后证据取代 | 用本轮未访问成功抹掉先前记录 |
| `## 参考文献` | 是 | 完整引用、页码／图号／跨度、网页链接和可核查定位 | 仅列仓库路径或仅留来源名称 |

**知识主体内部的写法**（源：`00-通用规则与元数据.md` 第 3 节 + 18 张真实卡统计）：

- 每个类型分组一个 `###` 小节，小节内一张三列表：`| 字段 | 值 | 证据 |`。
- 一个字段一行；多条目（多次任职、多个版本、多件作品）逐条成行，不合并成一格。
- 证据列只写引用标记：`S1`、`S2`、`S1，p.227`；无来源写 `未核`，来源不载写 `未载`，不适用写 `不适用`。
- 单值属性用散文亦可，但散文句内的事实同样要能追到 `sources`。
- 真实卡中另见 `| 字段 | 内容 | 依据 |` 表头（9 张卡使用）。本契约统一为 `字段 | 值 | 证据`，旧卡迁移时按列名映射，不改动事实。

**三套表头的来源分布**：`字段|值|证据` 10 张、`字段|内容|依据` 9 张、关系表 `方向与关系|关联知识元|语境与证据` 13 张。


## 五、关系层：展示一节，机器一张表


`## 关系` 一节里只有一张三列表，供人读：

`| 方向与关系 | 关联知识元 | 语境与证据 |`

机器层是关系记录表，13 列（源：`00-通用规则与元数据.md` 4.2）：

| 列 | 含义 |
|---|---|
| `relation_id` | 稳定关系记录ID |
| `subject_ku_id` | 明确的主语KU端点 |
| `object_ku_id` | 明确的宾语KU端点 |
| `predicate` | 受控谓词；应表达真实角色并满足端点类型限制 |
| `time` | 实际适用时间、约年或区间，不从一端对象日期推导 |
| `role` | 具体参与角色、创作职责或其他有据角色 |
| `scope` | 关系适用的作品、版本、部位、活动或事实范围 |
| `origin` | 区分原书记载、外部来源等现有来源类型 |
| `status` | 当前表采用 `formal`、`pending`、`rejected`；待证或被否定项不能按正式事实展示 |
| `source_id` | 支持此关系的实际来源ID |
| `source_span` | 具体页段、行段或记录位置 |
| `source_file` | 实际证据文件或所采用的来源定位 |
| `note` | 必要的事实限定与说明；详细裁决理由仍在过程 |
受控谓词共 105 个＝源侧 67 个 + 本域补充 38 个；历史泛型 6 个只读不可新增；inverse 映射 94 条。

源侧谓词：`associated_institution`、`associated_person`、`associated_work`、`author_of`、`authored_by`、`challenged_by`、`challenges_claim`、`cited_by`、`cites`、`commentary_by`、`commentator_on`、`commissioned_by`、`commissioner_of`、`compiled_by`、`compiler_of`、`contains`、`contributed_by`、`contributor_to`、`created_by`、`creator_of`、`derived_from`、`disambiguates`、`exemplified_by`、`has_subject` 等。

本域补充谓词（全部来自 18 张真实卡的实际用法，见 `catalog/predicates-domain.json`）：`patronized_by`（受赞助于）、`patron_of`（赞助）、`installed_at`（安置于）、`installation_of`（安置对象为）、`trained_by`（受训于）、`trainer_of`（训练）、`employed_by`（受雇于）、`employer_of`（雇佣）、`friend_of`（朋友）、`supplied_by`（由…供给）、`supplier_of`（供给）、`held_by`（由…持有）、`holder_of`（持有）、`acquired_by`（由…购得）、`acquirer_of`（购得）、`advised_by`（获其建议）、`adviser_of`（提供建议）、`spouse_of`（配偶）、`educated_at`（就读于）、`alumnus_of`（校友）、`owned_by`（所有权属于）、`owner_of`（拥有）、`named_after`（得名于）、`name_source_of`（为…提供名称）、`excavated_at`（出土于）、`excavation_site_of`（出土有）、`discovered_by`（由…发现）、`discoverer_of`（发现）、`produced_at`（产自）、`production_site_of`（出产）、`associated_person`（相关人物）、`associated_work`（相关作品）、`associated_institution`（相关机构）、`variant_of`（变体为）、`dated_to`（年代归属于）、`dated_from`（以此器物断代）、`renamed_to`（改名为）、`renamed_from`（改名自）。

审查状态与来源（源：`relation-types.md`）：

- `relation_source`：`explicit`；`inferred_by_model`；`inferred_by_rule`；`migrated_from_related`
- `review_status`：`evidence_backed_relation`；`needs_evidence`；`weak_inference`；`conflict`

**四道关系门禁**：共现、同章、同标签、正文链接，四种都不构成正式关系；缺端点保留待证，不造路径；反向投影由生成器写，不手工加事实；`supported_by` 只绑已有 KU，`supports` 只绑证据或断言。


## 六、证据层：一个值一行，九列

| 列 | 要求 |
|---|---|
| `evidence_id` | ku_id |
| `ku_id` | — |
| `field` | — |
| `source_id` | 精确等于卡 `sources[].doc_id` |
| `source_span` | 可回访粒度：章/印刷页/行段，或网页小节 + 访问日期 |
| `original_quote` | **原书来源必填逐字**；外部网页**按需摘引** |
| `claim_scope` | 五级之一 |
| `independence_group` | 独立性分组 |
| `accessed_date` | 外部来源必填 |

`claim_scope` 五级（源：`知识蒸馏系统搭建手册` 6.2；是治理契约 13 值的真子集，卡内证据固定用这五级，余下 8 值属跨源流程态）：

| 级别 | 能证明什么 |
|---|---|
| `entity_identity_only` | 只证明对象存在/身份 |
| `basic_fact` | 一个基本事实（生卒、地点） |
| `bibliographic_fact` | 书目信息 |
| `source_claim` | 来源里这样说了 |
| `interpretive_claim` | 解释性主张 |

独立性分组（源：手册 6.3，共 6 组）：

| 分组 | 成员 |
|---|---|
| `wikimedia` | Wikipedia、Wikidata（互相派生，不算独立） |
| `book_<doc_id>` | 某本原书（同书不同章节同组） |
| `authority_record` | 权威规范档（GND、DBI、BnF） |
| `scholarly_independent` | 独立学术著作 |
| `archive_original` | 档案原件 |
| `independent_web` | 独立非学术网页 |

**单源一律封顶 `source_backed`**，不能越级。`evidence_status` 另有兼容取值：
`source_backed`、`partially_verified`（源：`claim-evidence-governance.md`）。
`verification_level` 只用 `L1`–`L7` 表示验证渠道级联，不是正确率评分。


## 七、放行门禁：十三条机械检查

| 编号 | 检查 | 失败后果 |
|---|---|---|
| G1 | frontmatter 必填字段齐全：title / name_en / type / sub_type / role / sources / created / updated | 退回重写 |
| G2 | `type` 属于本域启用的 14 类，`sub_type` 属于该类的受控子类 | 退回重写 |
| G3 | `sources` 每条都有 citation 与 location；`source_count` 等于 `sources` 条数 | 退回重写 |
| G4 | 正文十二节按序出现，必填节不缺 | 退回重写 |
| G5 | 知识主体每张表都是三列，且证据列非空（`S1`…`Sn` / `未核` / `未载` / `不适用`） | 退回重写 |
| G6 | 描述节有中文与 English 两行，语义对应 | 退回重写 |
| G7 | 内容区没有关系型字段（亲缘、师承、任职、成员、创作、委托、收藏、所有权、影响） | 退回重写 |
| G8 | 关系谓词全部取自受控表，历史泛型不新增 | 退回重写 |
| G9 | 每条关系带 evidence_ref 或 needs_evidence 标记，二选一必居其一 | 退回重写 |
| G10 | 没有 `<待填>`、`TODO`、`None`、`暂无` 等占位残留 | 退回重写 |
| G11 | 文件名符合命名规则：小写、短横线、无后缀冗余、作品与事件带年份 | 退回重写 |
| G12 | `evidence_status`、`confidence`、`source_count` 不是手改值（与证据层一致） | 退回重写 |
| G13 | `role` 属于四个可建卡角色之一；出现 `mention_only` / `subject_matter` / `apparatus` 即退回——这三种角色不该有卡 | 退回重写 |

语义门禁（脚本判不了，必须人判）：类型是否选对、字段值是否真被来源支持、关系方向是否成立、`claim_scope` 是否越级。
