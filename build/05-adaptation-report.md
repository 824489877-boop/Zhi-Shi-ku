# 域适配报告 · 设计史论

> 第一步的决策记录：改了什么、为什么改、哪些还没有定。
>
> 域画像：`profile/design-history.json`｜类型目录：`catalog/types.json`｜元数据：`catalog/metadata.json`
>
> 生成器：`adapt.py`｜输入指纹：`5ded3d8e4c2d`
>
> **本文件为生成物，请勿手改。修改输入后运行 `python adapt.py`。**


## 一、本次适配做了什么

| 项 | 结果 |
|---|---|
| 输入 | 3 套源体系（15 类 / 9 类 / 8 类）的契约文本 |
| 输出 | 14 类 · 123 子类 · 166 内容字段 · 23 元数据字段 |
| 自动化 | 改 `profile/*.json` 或 `catalog/*.json` 后重跑 `python adapt.py`，全部产物重新生成 |
| 未做 | 没有写任何知识元、没有写入任何史实、没有建关系与主题 |

**产物体积**：类型契约、字段契约、机器 schema、完整提示词、紧凑提示词、本报告，共 6 份。

## 二、三套源体系怎么合并

| 源体系 | 类数 | 直接采用 | 调整 | 停用 | 新增 |
|---|---|---|---|---|---|
| 知识蒸馏系统搭建手册（15 类） | 15 | `person`、`institution`、`work`、`publication`、`archive`、`term`、`concept`、`procedure`、`event`、`place` | 建筑→work 的子类 building、文化→停用，拆为 movement 与 concept | `family`、`polity`、`civilization` | `movement`、`material` |
| 知识元分析 · PNP-KU（9 类） | 9 | `person`、`institution`、`place`、`work`、`archive`、`term`、`procedure`、`event` | 建筑作为 place 子类→work 的子类 building、family→停用，亲缘进关系层 | — | `publication`、`concept`、`movement`、`material` |
| 第四步语料（第1章 + 源侧 18 张真实卡） | 14 | — | family 停用→作为 group 的子类 family 恢复；独立类型仍不设、material 扩展层→域层（≥5 实例，转正）、work/vehicle 交通工具→运载工具（车／船／飞行器），承接独木舟 | — | `taxon`、`group`、`term/style_name`、`term/social_form_name` |
| knowledge-distillation-workflow v5.3.0（8 类） | 8 | `person`、`institution`、`place`、`work`、`publication`、`term`、`procedure`、`event` | 无 archive 类型→本包补回 archive，未刊材料独立建卡 | — | `archive`、`concept`、`movement`、`material` |

三套体系的类数不同，但都不是本域的直接答案：15 类带艺术史负担，9 类把建筑塞进地点，8 类缺档案。本包把类型拆成「核心层 / 域层 / 扩展层」，本域按需启用，不追求与任何一套对齐。

## 三、适配决策

| 议题 | 决定 | 理由 |
|---|---|---|
| 类型总数：15 / 9 / 8 三套源体系不一致 | 改为「核心层 + 域层 + 扩展层」可裁剪模型，本域启用 12 类。 | 类型数不是标准，可裁剪性与判定边界才是。固定 15 类会把艺术史的分类负担带进设计史；固定 8 类又丢失观念与流派。 |
| 元数据必填项：14 项 vs 12 项 | 合并为 21 个字段、三档管理：必填 7、派生 3、可选 11。 | 两套源体系对 confidence 与 evidence_status 是否手填相互矛盾；本包统一为派生，避免人工改状态。 |
| 类型专有字段放在 frontmatter 还是正文 | 一律放正文「知识主体」，frontmatter 只保留身份、溯源、治理与检索字段。 | 源体系一半把生卒、材料、尺寸写进 YAML，导致元数据膨胀且无法校验；分层后元数据可机械校验，内容由语义判断。 |
| 建筑：独立类型还是作品子类 | 作为 work 的子类 building。 | 设计史论需要把建筑与产品、室内、展览放在同一比较框架内；独立类型会切断这种可比性。 |
| 流派：culture、event 子类还是独立类型 | 新增独立类型 movement，标为扩展层。 | 设计史论的分期单位是流派与运动，其核心是可争论的主张与形式语汇；塞进 culture 会丢失主张层，塞进 event 会把它降为一次性发生。 |
| 材料：源体系完全缺失 | 新增独立类型 material，标为扩展层，需 ≥5 个实例验证。 | 材料是设计形式变化的物质前提，若只作为 work 的文本字段，无法跨作品比较，也无法沉淀材料史。 |
| 家族、政治主体、文明、文化 | 停用，给出替代建卡路径。 | 四类在本域要么过粗、要么与其他类型大量重叠；停用减少判定负担，且不丢失信息（均有替代路径）。 |
| 第四步：类型边界怎么审 | 把边界审查做成「判定闭包」：凡在语料中真实出现歧义的类型对，必须在 pairs 表里有明确裁决；未声明的对由判定顺序自动裁决并标 auto。 | 逐个读类型说明只能发现作者想到的冲突；闭包检查能逼出漏掉的对抗对，且可机械复核——新增类型、新增语料后重跑即可暴露新缺口。 |
| 第四步：新增 taxon（分类群） | 新增域层类型 `taxon`，子类 species／subspecies／genus／lineage／other。 | 第1章出现 6 个可区分实例（能人、智人、穴居人、东非直立人、直立猿人、现代人祖先），既不是 person（不可指认单个自然人），也不满足 term（有形态、年代、行为陈述），group 只收社会群体。原 12 类无处安放。 |
| 第四步：新增 group（人群） | 新增域层类型 `group`，子类 family／household／people／community／class／occupation_group／other；家族由停用类型改为 group 的子类。 | 源侧 18 张真实卡有 2 张 family 卡，停用后无落点；第1章另有族群、社群、游牧群体等 5 处实质陈述。institution 的判据是章程／职务／雇佣，血缘群体过不了这条判据。 |
| 第四步：material 由扩展层转正 | `material` 升为域层，移出 extensions。 | 第1章出现 10 种材料名，其中火石、绿岩、黏土、木材、骨角 5 种满足「多件作品可比较应用 + 可考时段」，达到 profile 的 extension_min_instances。 |
| 第四步：movement 暂缓 | 保留扩展层，裁决记为 hold，并补 `term/style_name` 作为降级落点。 | 第1章 0 实例、源侧 18 卡 0 实例：不足以转正，也不足以按「不足则降级」下判——降级会误伤后文必然出现的流派章节。原降级路径写「降为 term（风格名）」，但 term 无 style_name 子类，属不可达路径，本次补上。 |
| 第四步：work 的粒度 | work 允许两级粒度：单件（scope=instance）与型制（scope=type），由 `instance_boundary` 明写；同型制的多件实物不重复建卡。 | 第1章正文讲「手斧」这一型制，图1.02 却是一件具体手斧。原 test 只说「被制作的造物」，未定粒度，会导致同一对象建两卡或该建的没建。 |
| 第四步：term 的判定例外 | `term/period_name` 与 `term/industry_name` 不以「有可考用法」为判据，改以「有可界定时段或所指范围」为判据。 | 原 test 要求「有可考的用法」，时期名与考古学文化名通常没有「用法」，只有所指时段；不改则这两个子类永远过不了本类型的 test，形成自相矛盾的契约。 |

## 四、停用类型的处置

| 停用 | 中文 | 理由 | 替代路径 |
|---|---|---|---|
| `family` | 家族 | 第四步部分推翻：家族不再作为独立类型，但作为 `group/family` 子类启用——源侧 18 张卡中有 2 张 family 卡（Aldobrandini、Borghese）在停用后无处安放，且家族不符合 institution 的判据（章程／职务／雇佣）。 | 建 `group`，子类 `family`；成员逐个建 `person`；家族企业、家族工场有章程或雇佣者建 `institution`；亲缘仍可进关系层。 |
| `polity` | 政治主体 | 立法、征税、外交等统治行为不是本域常规知识对象。 | 政府机构建 institution，子类 government_agency；政策过程建 event。 |
| `civilization` | 文明 | 跨国家阶段的最大文化单位过粗，无法支撑设计史论的具体论证。 | 以 place 承担地域，以 movement 承担跨地域的风格与主张。 |
| `culture` | 文化 | 弥散共享的文化形态缺少可判定边界，容易变成不可反驳的标签。 | 有主张与成员者建 movement；可定义的词建 term；思想整体建 concept。 |
| `building` | 建筑 | 本域把建筑视为被设计的作品，单列类型会切断与产品、室内的可比性。 | 建 work，子类 building；建筑所在空间建 place。 |

## 五、扩展类型的验证条件

以下类型标为扩展层，本域预置，但需要用真实语料证明其必要性：

| 类型 | 层 | 转正条件 | 降级路径 |
|---|---|---|---|
| `movement` | 扩展层 | 语料中出现 ≥5 个可区分实例 | 不足则降为 `term/style_name`（风格名），形式描述并入 `work.visual_features`；第四步核定为「暂缓」：第1章 0 实例、源侧 18 张卡 0 实例，证据不足以转正也不足以降级。 |

## 六、待你确认的三件事

1. **是否接受 14 类**，尤其是扩展层还剩 `movement`。要转正或降级，改 `profile` 的 `type_policy` 后在第四步记一条裁决，重跑即可，其余产物自动同步。
2. **语料以中文著作为主还是英文原著为主**。这决定 `name_en` 与 `term_zh` 的填写优先级，也决定译名争议的处理顺序。
3. **卡片按类型分目录，还是单库平铺**。这不影响本步的类型与字段契约，但会影响第三步的落盘结构与索引脚本。

## 七、本包明确不包含

- 任何知识元卡片、任何史实、任何示例人物或作品；
- 关系谓词表与主题层级（第二步）；
- 证据表与状态派生脚本（第二步）；
- 面向具体语料的抽取规则（等第三步的来源文本）。
