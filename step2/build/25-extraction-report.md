# 第二步抽取与适配报告

> 记录每个数字从哪来、哪些源互相冲突、我裁决了什么、哪些还悬着。
>
> 域画像：`profile/design-history.json`｜类型目录：`catalog/types.json`｜源抽取：`step2/extracted/sources.json`
>
> 生成器：`step2/build_instances.py`｜第二步｜输入指纹：`eeaca8636f71`


## 一、读了什么

| 键 | 路径 | 行数 | 指纹 | 类型 |
|---|---|---|---|---|
| `info_ku` | E:\知识库\知识元分析\INFO-KU\知识元内容与字段详细说明.md | 516 | c08f9180e436 | 文件 |
| `info_examples_dir` | E:\知识库\知识元分析\INFO-KU\examples | 1637 | 64406fcd7fca | 目录 |
| `pnp_common` | E:\知识库\知识元分析\PNP-KU\按类型\00-通用规则与元数据.md | 194 | 2be1f9daee34 | 文件 |
| `pnp_types_dir` | E:\知识库\知识元分析\PNP-KU\按类型 | 6352 | 2e90f477cac3 | 目录 |
| `pnp_cards_dir` | E:\知识库\知识元分析\PNP-KU\知识元 | 5574 | 40fdec68062b | 目录 |
| `body_template` | E:\知识库\copys\knowledge-distillation-workflow\.agents\skills\01-intake\ingest\references\body-template.md | 194 | 0bd9114797c0 | 文件 |
| `relation_types` | E:\知识库\copys\knowledge-distillation-workflow\.agents\skills\01-intake\ingest\references\relation-types.md | 63 | dbefb183d3f3 | 文件 |
| `relation_types_yml` | E:\知识库\copys\knowledge-distillation-workflow\.agents\skills\01-intake\ingest\references\relation-types.yml | 134 | 7b97958c53b2 | 文件 |
| `taxonomy` | E:\知识库\copys\knowledge-distillation-workflow\.agents\skills\01-intake\ingest\references\taxonomy.md | 338 | ccf642756916 | 文件 |
| `claim_evidence` | E:\知识库\copys\knowledge-distillation-workflow\.agents\skills\05-quality\lint\references\claim-evidence-governance.md | 58 | 7b3f2f5b66d4 | 文件 |
| `manual` | E:\知识库\知识蒸馏系统搭建手册(1).md | 1032 | 010ed3d7e7be | 文件 |

## 二、抽到了什么

| 对象 | 数量 | 来源 |
|---|---|---|
| PNP 类型分册 | 9 | 按类型 01–09 |
| 写作字段分组 | 85 | 各分册「写作字段」表 |
| 分组内条目 | 352 | 同上，按「；」拆分 |
| 真实知识元卡 | 18 | PNP 知识元目录 |
| INFO-KU 展开示范 | 8 | INFO-KU/examples |
| INFO-KU 类型字段 | 161 | 详细说明 §6.1–6.8 |
| 公共必填字段 | 12 | §4.1 |
| 公共条件字段 | 30 | §4.2 |
| 正文部分 | 11 | §3 |
| 受控谓词 | 67 | relation-types.yml |
| inverse 映射 | 56 | 同上 |
| 证据 9 列 | 9 | 手册 6.1 |
| claim_scope | 5 | 手册 6.2 |
| 独立性分组 | 6 | 手册 6.3 |
| 命名规则 | 9 | taxonomy.md |
| 命名禁忌 | 9 | 同上 |


## 三、字段适配覆盖

| type | 中文 | 源分册 | 字段 | 小节 | 本域新增小节 | INFO 键 | 模板键 | 有支持 | 落位方式 |
|---|---|---|---|---|---|---|---|---|---|
| `person` | 人物 | 01-人物-person.md | 12 | 7 | 1 | 21 | 9 | 10 | 显式落位表 |
| `institution` | 机构 | 03-机构-institution.md | 13 | 6 | 1 | 19 | 7 | 12 | 显式落位表 |
| `work` | 作品 | 05-作品-work.md | 16 | 9 | 4 | 22 | 8 | 11 | 显式落位表 |
| `publication` | 出版物 | 06-文献-archive.md | 15 | 6 | 3 | 26 | 9 | 12 | 显式落位表 |
| `archive` | 档案 | 06-文献-archive.md | 13 | 6 | 2 | 0 | 0 | 8 | 显式落位表 |
| `term` | 术语 | 07-术语-term.md | 14 | 5 | 1 | 21 | 8 | 10 | 显式落位表 |
| `concept` | 观念 | 07-术语-term.md | 10 | 6 | 5 | 0 | 0 | 4 | 显式落位表 |
| `movement` | 流派 | 07-术语-term.md | 9 | 5 | 4 | 0 | 0 | 4 | 显式落位表 |
| `material` | 材料 | 07-术语-term.md | 11 | 6 | 5 | 0 | 0 | 4 | 显式落位表 |
| `procedure` | 工艺 | 08-程序-procedure.md | 13 | 7 | 3 | 19 | 7 | 10 | 显式落位表 |
| `event` | 事件 | 09-事件-event.md | 11 | 6 | 1 | 17 | 7 | 10 | 显式落位表 |
| `place` | 地点 | 04-地点-place.md | 8 | 5 | 2 | 16 | 6 | 7 | 显式落位表 |
| `taxon` | 分类群 | — | 11 | 6 | 4 | 0 | 0 | 0 | 显式落位表 |
| `group` | 人群 | — | 10 | 6 | 5 | 0 | 0 | 0 | 显式落位表 |

## 四、源体系冲突与裁决

| 冲突 | 源 A | 源 B | 裁决 | 理由 |
|---|---|---|---|---|
| 类型数量 | 手册 15 类 | PNP 9 类 / 工作流 8 类 | 第一步定为 12 类（核心 6 / 域层 4 / 扩展 2），第四步语料核定为 14 类（核心 6 / 域层 7 / 扩展 1） | 按域裁剪，停用类给出替代建卡路径 |
| 正文范式 | PNP 真实卡：`## 内容` + 自由小节 | INFO-KU：描述/核心内容/外部补足/历史意义/比较与研究问题/层级位置/相关知识元/验证状态/参考文献 | 取并集，定为十二节 | 两者互有缺项，合并后不丢知识 |
| 正文表头 | `字段|值|证据` | `字段|内容|依据` | 统一为 `字段|值|证据`，迁移时按列名映射 | 三列语义一致，只是命名不同 |
| 关系位置 | PNP：frontmatter `relations` 数组 | 手册：独立关系记录表 | 机器层用关系记录表，卡内 `## 关系` 只作展示 | 避免两套事实源 |
| claim_scope 取值 | 手册 5 级 | 治理契约 13 值（旧文档误记 14） | 卡内证据固定用 5 级；5 级是 13 值的真子集 | 两套枚举是包含关系而非冲突：5 级足够卡片粒度，治理契约其余 8 值（term_existence／event_identity_only／bibliographic_hint／domain_relevance／historiographic_claim／synthetic_claim／evaluative_claim／contested_claim）是跨源流程态，不进卡内证据 |
| 验证历史 | INFO-KU 单列 | PNP 无 | 设为可选节 | 有历史才写，不为格式造节 |
| 建筑 | PNP：place 的 building 子类 | 手册：独立类；第一步：work 的 building 子类 | 归 work 子类，所在城市／地段另建 place | 建筑要与产品、室内、展览同框比较；PNP 的 place 分组因此不启用 |


## 五、谓词缺口（这一处最容易出错）

18 张真实卡共用到 18 个不同谓词，其中 8 个不在工作流受控表里：

| 谓词 | 出现次数 | 处理 |
|---|---|---|
| `patronized_by` | 2 | 补入本域扩展表 |
| `installed_at` | 2 | 补入本域扩展表 |
| `trained_by` | 1 | 补入本域扩展表 |
| `employed_by` | 1 | 补入本域扩展表 |
| `friend_of` | 1 | 补入本域扩展表 |
| `supplied_by` | 1 | 补入本域扩展表 |
| `held_by` | 1 | 补入本域扩展表 |
| `acquired_by` | 1 | 补入本域扩展表 |
本域扩展表 `catalog/predicates-domain.json` 补了 38 个（含反向），全部有端点限制与禁用条件说明。基底仍是工作流 67 个，手册另称 44 个但只给禁令不给清单，无法逐条合并——这是源侧信息缺口，不是选择。

## 六、18 张真实卡的统计（用于确认形态不是我想的）

**frontmatter 键出现次数**：`title`×15、`name_en`×15、`type`×15、`created`×15、`updated`×15、`evidence_status`×15、`sources`×15、`process_ref`×15、`relations`×6

**关系块键出现次数**：`target`×5、`review_status`×5、`relation_source`×5、`bidirectional_required`×5、`time`×5、`role`×5、`scope`×5、`note`×1

**表头分布**：`方向与关系|关联知识元|语境与证据`×13、`字段|值|证据`×10、`字段|内容|依据`×9、`原清单序号与题名|对象裁决与知识元|对齐／关系状态`×1、`文献／档案|责任者／机构|出版或保管信息|阅读范围／状态`×1、`时间|事项|对象／范围|信息与限定|证据`×1


有 frontmatter 的 15 张卡，全部是 `title / name_en / type / evidence_status / sources / created / updated` 七项起步；`relations` 只有 6 张出现——印证第一步「关系不靠 frontmatter 数组承担」的判断。另有 3 张卡没有 frontmatter，属源侧缺陷，迁移时必须补元数据。


## 七、还悬着的事

1. `publication`、`archive` 共用 PNP 06 文献分册：分册里「通信对象」「成文」两组只适用于档案。出版物的语义字段（contents、core_arguments、methodology、key_concepts、reception）在源侧没有对应分组，第三步需要用真实出版物检验。
2. `concept` / `movement` / `material` 三类没有独立分册，暂借术语卷。按第一步规则，第三步语料出现 ≥5 个可区分实例就必须单列，否则降级为 `term`。
3. 字段落位表 `step2/section-map.json` 是人工适配件，不是从源文件抽出来的：源文件给的是分组名与条目，字段归属哪一节由本域裁决。改字段或改小节，只改这个文件，重建即同步。
4. `claim_scope` 已裁定（以 `step2/extracted/sources.json` 实提取为准）：手册 5 级是治理契约 13 值（旧文档误记 14）的真子集，卡内证据固定用 5 级；余下 8 值是跨源流程态，不进卡内证据。两套枚举不再并存冲突。
