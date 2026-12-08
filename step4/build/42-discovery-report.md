# 第四步 · 类型发现

> 10 个候选，门槛 5 个可区分实例。每个候选只有五种下场：新增、转正、暂缓、不设、路由。
>
> 类型目录：`catalog/types.json`｜域画像：`profile/design-history.json`｜裁决输入：`step4/inputs/*.json`
>
> 生成器：`step4/boundary.py`｜输入指纹：`e1d9ff706d86`

## 一、总览

| 候选 | 中文 | 裁决 | 实例 | 与谁易混 | 路由到 |
|---|---|---|---|---|---|
| `taxon` | 分类群 | 新增类型 | 6 | `person`、`group`、`term` | — |
| `group` | 人群 | 新增类型 | 7 | `institution`、`movement`、`person` | — |
| `material` | 材料 | 扩展转正 | 10 | `work`、`term`、`procedure` | — |
| `movement` | 流派 | 扩展转正 | 6 | `term`、`concept`、`group` | — |
| `family` | 家族（作为独立类型） | 路由既有类型 | 2 | `institution`、`person`、`group` | group/family |
| `sign_system` | 书写／符号系统 | 不设类型 | 3 | `work`、`concept` | — |
| `technocomplex` | 工业复合体（文化 + 器物组合 + 时段） | 不设类型 | 5 | `term`、`movement` | — |
| `motif` | 纹样／母题 | 不设类型 | 3 | `work`、`term` | — |
| `assemblage` | 器物组合／藏品群 | 不设类型 | 3 | `work`、`group` | — |
| `dating_method` | 断代方法 | 路由既有类型 | 1 | `procedure`、`term` | procedure/analytical_method |

| 裁决 | 数 |
|---|---|
| 新增类型 | 2 |
| 扩展转正 | 2 |
| 路由既有类型 | 2 |
| 不设类型 | 4 |

裁决词汇表（与 `profile.boundary_policy.verdicts` 一致）：

| 取值 | 中文 | 条件 |
|---|---|---|
| `add` | 新增类型 | ≥5 个可区分实例，且现有类型的 test 都无法容纳 |
| `promote` | 扩展转正 | 扩展层类型在语料中达到 ≥5 个可区分实例 |
| `hold` | 暂缓 | 实例不足或证据两向不足；写清触发条件再议 |
| `reject` | 不设类型 | 概念过粗、与既有类型重叠，或只是属性／派生视图 |
| `route` | 路由到既有类型 | 能落进既有 test，只是过去没有明确落点 |

## 二.1 `taxon` 分类群 → 新增类型

- **实例**：6（门槛 5）
- **判定缺口**：person 要求可指认的单个自然人，物种不是个体；term 只要求可下定义，承载不了形态、年代与工具行为。原 12 类无处安放。
- **裁决**：新增域层类型 taxon，子类 species／subspecies／genus／lineage／other，11 个字段。
- **退路**：只有名称、无形态或年代陈述者降为 term；单个个体（遗骸、标本）归 person 的边界说明，不建 taxon。

证据：

- `ch01:L8`　称为“能人”（Homo habilis）
- `ch01:L38`　亚种东非直立人、直立猿人
- `ch01:L75`　穴居人是现代人或智人的一个亚种群
- `ch01:L75`　现代人的祖先智人起源于约200,000年前

## 二.2 `group` 人群 → 新增类型

- **实例**：7（门槛 5）
- **判定缺口**：institution 的判据是章程／职务／雇佣，家族、族群、阶层三样都不满足；person 又不能指认多人。源侧 18 张卡有 2 张 family 卡在停用后无落点。
- **裁决**：新增域层类型 group，子类 family／household／people／community／class／occupation_group／other，10 个字段。7 个实例中 2 处为泛称（狩猎采集者、游牧群体），按 H14 路由到 term/social_form_name；仍余 5 个可区分实例，达到门槛。
- **退路**：有章程者归 institution；有共同主张与形式语汇者归 movement；泛称不建卡，写 term/social_form_name。

证据：

- `cards:03-family-aldobrandini-family.md`　成员与联姻
- `cards:04-family-borghese-family.md`　分期的活动与财产变化
- `ch01:L114`　原住民艺术家们创造的数百处遗迹
- `ch01:L32`　一些族群通过征服他者追求霸权

## 二.3 `material` 材料 → 扩展转正

- **实例**：10（门槛 5）
- **判定缺口**：扩展层类型按 profile 需 ≥5 个可区分实例才转正；第1章出现 10 种材料名，其中火石、绿岩、黏土、木材、骨角 5 种满足「跨多件作品可比较应用 + 可考时段」。
- **裁决**：由扩展层升为域层，移出 extensions；判定不通过的材料名（只出现一次的）并入 work.medium_material。
- **退路**：无法跨作品比较时降为 term（材料名）。

证据：

- `ch01:L44`　天然的岩石如火石、石英
- `ch01:L98`　玄武岩和绿岩
- `ch01:L110`　找到泥土制造技术
- `ch01:L79`　木材必须有弹性

## 二.4 `movement` 流派 → 扩展转正

- **实例**：6（门槛 5）
- **判定缺口**：第1章 0 实例不足以转正，故先记 hold 并补 term/style_name 降级落点。后续第18章出现表现主义、立体主义与俄耳甫斯主义、未来主义、俄国未来主义、旋涡主义画派、达达主义 6 个有可辨识共同主张与形式语汇、跨多名行动者的流派，满足触发条件「任一章出现 ≥5 个有主张与形式语汇的流派」。
- **裁决**：由扩展层升为域层，移出 extensions；以第18章 6 个流派为转正依据。无主张与形式语汇、仅有风格描述者仍降为 term/style_name，形式描述并入 work.visual_features。
- **退路**：降为 term/style_name（风格名），形式描述并入 work.visual_features。

证据：

- `ch18:L29`　表现主义
- `ch18:L64`　艺术创新
- `ch18:L101`　俄耳甫斯主义
- `ch18:L210`　未来主义运动
- `ch18:L539`　旋涡主义画派
- `ch18:L571`　达达主义

## 二.5 `family` 家族（作为独立类型） → 路由既有类型

- **实例**：2（门槛 5）
- **判定缺口**：第一步把 family 整类停用，理由是「亲缘进关系层」；但源侧真实卡确实以家族为分析单位（财产、联姻、收藏），停用后 2 张卡无落点。
- **裁决**：不恢复独立类型（会与 person、institution 三头重叠）；改为 group 的子类 family 承接。
- **退路**：成员进 person；家族企业有章程者进 institution。

证据：

- `cards:03-family-aldobrandini-family.md`　沿革、财产与收藏
- `cards:04-family-borghese-family.md`　联姻、支系与研究入口

## 二.6 `sign_system` 书写／符号系统 → 不设类型

- **实例**：3（门槛 5）
- **判定缺口**：本章只有 3 处提及，无构成、机制与规则陈述，达不到 5 个可区分实例，也缺少可建卡的属性。
- **裁决**：不设类型。有符号清单与组织规则时按 work/system 建；讲主张与争论时按 concept 建。
- **退路**：—

证据：

- `ch01:L22`　它们组成了文字
- `ch01:L26`　书写系统的第一批例证
- `ch01:L128`　第一个文字系统

## 二.7 `technocomplex` 工业复合体（文化 + 器物组合 + 时段） → 不设类型

- **实例**：5（门槛 5）
- **判定缺口**：看似需要新类型，实则复合体的三部分已经各有落点：名称归 term/industry_name，器物逐件归 work，时段归 term.time_range；器物组合是可派生视图，不是独立知识元。
- **裁决**：不设类型。工业名建 term/industry_name；组合视图由关系层聚合（同一 industry 下的 work 列表），不建卡。
- **退路**：—

证据：

- `ch01:L38`　奥杜韦文化（Oldowan）
- `ch01:L40`　阿舍利（Acheulean）石器“Mode 2”
- `ch01:L75`　莫斯特（Mousterian）类型
- `ch01:L77`　奥瑞纳（Aurignacian）文化
- `ch01:L110`　绳文（Jomon）时代

## 二.8 `motif` 纹样／母题 → 不设类型

- **实例**：3（门槛 5）
- **判定缺口**：3 处提及均为对某件器物的装饰描述，没有独立命名与谱系，门槛不足。
- **裁决**：不建卡。写进所属作品的 visual_features；被单独命名并用于指认风格时，才作为 term/style_name 或检索标签。
- **退路**：—

证据：

- `ch01:L110`　常用装饰为绳子按压所形成的图案
- `ch01:L114`　圆形、轨道形和杯形等几何形状
- `ch01:L118`　彩图1

## 二.9 `assemblage` 器物组合／藏品群 → 不设类型

- **实例**：3（门槛 5）
- **判定缺口**：组合是若干张 work 卡的集合，本身没有独立属性；若建卡会与成员卡重复记载。
- **裁决**：不建卡。用关系层聚合（同一出土地／同一工业下的作品列表），需要时以查询视图呈现。
- **退路**：—

证据：

- `ch01:L40`　奥杜韦的样品是现存最早可辨识的工具
- `ch01:L44`　阿舍利工具中还包括切肉刀、刮刀
- `ch01:L110`　18,000年前的陶器碎片

## 二.10 `dating_method` 断代方法 → 路由既有类型

- **实例**：1（门槛 5）
- **判定缺口**：本章只作为方法名提及，无步骤；不需要新类型，既有 procedure/analytical_method 已能承接。
- **裁决**：不新增。他章给出流程时建 procedure/analytical_method；只解释名词时归 term/technical_term。
- **退路**：—

证据：

- `ch01:L114`　随着碳年代测定技术的精确化

---

## 三、发现方法

1. **先扫语料再问类型**：从本章与源卡里挑出「有实质陈述、却落不进现有 test」的对象，不先设想需要哪些类型。
2. **数实例**：只数可区分且来源有实质陈述的，同类泛称算一个，只有名称的不算。
3. **过门槛**：≥5 才可新增类型；不足 5 的必须给退路（既有子类、term、属性、或不建）。
4. **补闭包**：每个候选都要写「与谁易混」（`vs`），这些对会进 `pairs.json` 的强制声明清单。
5. **回写目录**：裁决为 add／promote 的，必须同时改 `catalog/types.json`、`section-map.json` 与 `profile.active`，
   否则 `validate_boundary.py` 报闭合失败。
