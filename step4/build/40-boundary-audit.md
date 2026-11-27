# 第四步 · 类型边界审查

> 十项机械审查。每一节都由脚本从目录与语料算出，结论不是读出来的印象。
>
> 类型目录：`catalog/types.json`｜域画像：`profile/design-history.json`｜裁决输入：`step4/inputs/*.json`
>
> 生成器：`step4/boundary.py`｜生成日期：2026-11-27｜输入指纹：`b09b6e0a3766`

## 1. A1 说明完整度：每类都要有回答、判据、边界、本域口径

| 类型 | 中文 | 四件套 | 本域口径 |
|---|---|---|---|
| `person` | 人物 | 完整 | 有 |
| `group` | 人群 | 完整 | 有 |
| `taxon` | 分类群 | 完整 | 有 |
| `institution` | 机构 | 完整 | 有 |
| `work` | 作品 | 完整 | 有 |
| `publication` | 出版物 | 完整 | 有 |
| `archive` | 档案 | 完整 | 有 |
| `term` | 术语 | 完整 | 有 |
| `concept` | 观念 | 完整 | 有 |
| `movement` | 流派 | 完整 | 有 |
| `material` | 材料 | 完整 | 有 |
| `procedure` | 工艺 | 完整 | 有 |
| `event` | 事件 | 完整 | 有 |
| `place` | 地点 | 完整 | 有 |

## 2. A2 判据缺陷：判据本身不成立或不可达的地方

| 类型 | 缺陷 | 修正 |
|---|---|---|
| `term` | 原判据要求「有可考的用法」，但 period_name／industry_name／style_name／social_form_name 四个子类通常没有「用法」，只有所指时段或风格特征，导致子类永远过不了本类型的 test。 | 在 test 里写入子类例外：这四个子类改以「可界定的时段、所指范围或风格特征」为判据。 |
| `work` | 原判据「被制作、可被观看或使用的造物」没有规定粒度，正文讲型制、图注给单件时，同一对象会建两卡或该建的没建。 | 允许 instance／type 两级粒度，由 instance_boundary 写 scope；同型制的多件实物不重复建卡。 |
| `place` | 原判据「可说明在……之内的空间实体」不能排除机构与建筑：博物馆、工场都「在某个地方之内」。 | 补一句判定顺序：先看有无成员与职务（institution），再看有无被制作的形制（work），最后才按空间归 place。 |
| `institution` | 原判据只认章程、职务、雇佣，血缘群体（家族）三样都不满足，源侧 2 张 family 卡无处安放。 | 新增 group 承接；institution 的 boundary 补一句「血缘、地缘、身份归属者归 group」。 |
| `concept` | 原判据「需要一个以上术语才能说清」偏语言学，无法排除 movement（流派也需要多个术语）。 | 以「有无可反驳的命题」为主判据，movement 另加「有形式语汇与多名行动者」作为区分。 |
| `movement` | 扩展层的降级路径写「降为 term（风格名）」，但 term 没有 style_name 子类，路径不可达。 | 补 term/style_name；第四步同时把 movement 裁为 hold，不立即降级。 |

## 3. A3 字段同名：同 id 出现在多个类型

| 字段 | 出现次数 | 类型 |
|---|---|---|
| `boundary_note` | 12 | `person`、`group`、`taxon`、`institution`、`archive`、`term`、`concept`、`movement`、`material`、`procedure`、`event`、`place` |
| `title_original` | 3 | `work`、`publication`、`archive` |
| `significance` | 2 | `work`、`material` |
| `language` | 2 | `publication`、`archive` |
| `period` | 2 | `concept`、`movement` |
| `constraints` | 2 | `material`、`procedure` |

判读：`boundary_note` 是每类必备的对象边界字段，按设计复用；其余同名项须在 `pairs.json` 的 `shared_fields` 里写明「同 id 不同义」的读法，否则建卡时会被误填。

## 4. A4 中文名撞车：不同 id 用了同一个中文名

| 中文名 | 字段 id |
|---|---|
| 原文名称 | `concept_original`、`group_name_original`、`material_name_original`、`movement_original` |
| 中文名 | `group_name_zh`、`name_zh`、`taxon_name_zh` |
| 中文名称 | `concept_zh`、`event_zh`、`material_name_zh`、`movement_zh` |
| 核心主张 | `defining_claims`、`proposition` |

判读：每类的「名称」字段各自带类型前缀（`name_zh`／`taxon_name_zh`／`group_name_zh`），这是有意的：逼建卡时先想清楚对象的类型，不跨类型套字段名。此处不改。

## 5. A5 子类同名：同 id 出现在多个类型

| 子类 | 类型 |
|---|---|
| `other` | `person`、`group`、`taxon`、`institution`、`work`、`publication`、`archive`、`term`、`concept`、`movement`、`material`、`procedure`、`event`、`place` |
| `textile` | `work`、`material` |

判读：`other` 是每类的兜底项；`textile` 在 work 与 material 各有一份，含义不同（成品／材料），判据见 `pairs.json` 的 `sub_type_notes`。子类 id 不要求全局唯一，但同一张卡只能取一个。

## 6. A6 时间表达：14 种字段名，各有各的所指

| 类型 | 字段 | 指什么 |
|---|---|---|
| `work` | `date` | 创作或制作年代；区间保留来源精度 |
| `publication` | `publication_year` | 出版年；版次不同则分行 |
| `archive` | `date_created` | 成文时间；与收藏时间分开 |
| `term` | `time_range` | 所指时段；时期名与文化名必写 |
| `concept` | `period` | 主张有效时期 |
| `movement` | `period` | 流派起止 |
| `material` | `development_period` | 开发与应用时期 |
| `procedure` | `period_developed` | 工序形成或盛行时期 |
| `event` | `date_range` | 事件起止；另有 key_dates 记节点 |
| `person` | `active_period` | 活动时期；与生卒分开 |
| `place` | `period_role` | 各时期角色，不是存续期 |
| `taxon` | `existence_range` | 物种存续年代 |
| `group` | `period_active` | 群体被记载存在的时段 |
| `event` | `key_dates` | 关键时刻节点；可多条，与 date_range 分开 |

判读：不合并成一个 `date`。时间在不同类型上是不同的东西（创作年代、出版年、所指时段、存续期），合并会让「旧石器时代」被写成作品年代。

## 7. A7 粒度字段：每类必须有一个说清「这条卡指什么范围」的字段

| 类型 | 中文 | 粒度字段 |
|---|---|---|
| `person` | 人物 | `boundary_note` |
| `group` | 人群 | `boundary_note` |
| `taxon` | 分类群 | `boundary_note` |
| `institution` | 机构 | `boundary_note` |
| `work` | 作品 | `instance_boundary` |
| `publication` | 出版物 | `bibliographic_boundary` |
| `archive` | 档案 | `boundary_note` |
| `term` | 术语 | `boundary_note` |
| `concept` | 观念 | `boundary_note` |
| `movement` | 流派 | `boundary_note` |
| `material` | 材料 | `boundary_note` |
| `procedure` | 工艺 | `boundary_note` |
| `event` | 事件 | `boundary_note` |
| `place` | 地点 | `boundary_note` |

结果：全部具备。粒度字段是建卡时最容易被跳过的一项，跳过就会出现「型制卡」与「单件卡」重复。

## 8. A8 降级路径：扩展类型说「不足则降为 X」，X 必须真实存在

| 扩展类型 | 降级路径 | 检查 |
|---|---|---|
| `movement` | 不足则降为 `term/style_name`（风格名），形式描述并入 `work.visual_fea… | 可达 |

检查方式：从 `demote` 文本里抽出 `类型/子类`，回到 `catalog/types.json` 查该子类是否存在。第四步据此补了 `term/style_name`——原路径指向一个不存在的子类，等于没有降级落点。

## 9. A9 语料覆盖：这一章与源卡里到底有没有该类实例

| 类型 | 中文 | 第1章 | 源卡 | 发现记录 | 边界是否受检验 |
|---|---|---|---|---|---|
| `person` | 人物 | 8 | 2 | 0 | 已检验 |
| `group` | 人群 | 0 | 2 | 7 | 已检验 |
| `taxon` | 分类群 | 0 | 0 | 6 | 已检验 |
| `institution` | 机构 | 0 | 2 | 0 | 已检验 |
| `work` | 作品 | 15 | 2 | 0 | 已检验 |
| `publication` | 出版物 | 5 | 0 | 0 | 已检验 |
| `archive` | 档案 | 0 | 2 | 0 | 已检验 |
| `term` | 术语 | 11 | 2 | 0 | 已检验 |
| `concept` | 观念 | 2 | 0 | 0 | 已检验 |
| `movement` | 流派 | 0 | 0 | 0 | **未检验** |
| `material` | 材料 | 0 | 0 | 10 | 已检验 |
| `procedure` | 工艺 | 4 | 2 | 0 | 已检验 |
| `event` | 事件 | 0 | 2 | 0 | 已检验 |
| `place` | 地点 | 8 | 2 | 0 | 已检验 |

未受检验的类型：流派。这些类型的边界只由判据文字保证，没有实例反证；建卡时若出现归属摇摆，按 `pairs.json` 的声明执行，并把案例补进 `hard-cases.json`。

读表注意：「第1章」一列数的是 `step3/chapter-rules.json` 的建卡范围清单，该清单写于第四步之前，所以新增类型在这一列必然是 0，其实例数看「发现记录」。

## 10. A10 判定闭包：语料里并列考虑过的类型对，必须都有明确裁决

| 项 | 值 |
|---|---|
| 类型对数 | 91 |
| 已声明 | 32 |
| 自动裁决 | 59 |
| 语料触发的对抗对 | 30 |
| 其中已声明 | 30／30 |

结果：闭包成立，无遗漏对。判定闭包是第四步的核心机制——不靠通读类型说明找冲突，而由「硬案例的候选类型集合」反推出必须裁决的对，缺一条就报错。

---

## 附：审查口径

- 「实例数」指语料中可区分、且来源对其有实质陈述的对象数，不是出现次数。
- 「已检验」只表示该类型在本章或源卡中有实例，不表示边界正确。
- 判据缺陷是人对判据的复核，脚本只负责把它与修正一起记下来，避免下次重犯。
