# 第四步 · 类型对裁决矩阵

> 91 对，逐对给判据。未声明的对由判定顺序自动裁决，标 auto。
>
> 类型目录：`catalog/types.json`｜域画像：`profile/design-history.json`｜裁决输入：`step4/inputs/*.json`
>
> 生成器：`step4/boundary.py`｜生成日期：2026-11-27｜输入指纹：`b09b6e0a3766`

## 一、怎么读这张表

- **声明**：人写的裁决，附判据问题与理由。语料里并列考虑过的对（硬案例与发现候选提出过的对）**必须**是声明。
- **auto**：未声明，由 `decision_order` 推出——顺序更靠前的类型命中即停。
- 「风险」= 该对在本章或源卡里被当成候选比较过。

| 项 | 数 |
|---|---|
| 类型对总数 | 91 |
| 声明（含判据） | 32 |
| 其中标为易混 | 21 |
| auto | 59 |
| 语料触发 | 30 |

## 二、易混对（判据必须记住的）

| A | B | 判据问题 | 归 | 理由 |
|---|---|---|---|---|
| `person` | `group` | 「原住民艺术家」与某一位艺术家。 | `group` | 多人集合归 group，可指认的单个自然人归 person。来源点名个人时建 person，群体另建 group，用 member_of 连接。 |
| `person` | `taxon` | 「能人」与「利基」：都是人？ | `taxon` | 物种、亚种、属归 taxon；单个自然人归 person。taxon 的年代是物种存续期，person 的生卒是个体生命。 |
| `group` | `taxon` | 穴居人、智人：人群还是物种？ | `taxon` | 由体质与遗传界定的分类单元归 taxon；由血缘、地缘、身份或认同界定的社会群体归 group。「人」字不构成判据。 |
| `group` | `institution` | 家族、族群、阶层与学院、公司：都是「集体」，怎么分？ | `institution` | 归属规则是章程、职务或雇佣的归 institution；是血缘、地缘、身份或自我认同的归 group。有章程的家族企业归 institution，家族本身仍归 group/family。 |
| `group` | `term` | 「狩猎采集者」：术语还是人群？ | `term` | 泛称、无专名、无构成，归 term/social_form_name；有专名、有成员与活动陈述的群体归 group。判据是「能不能指认到具体一群人」。 |
| `group` | `movement` | 一个学派／一群主张相同的人：人群还是流派？ | `movement` | 有共同主张与形式取向、跨越多个行动者或机构者归 movement；只是同族、同乡、同业的归 group。师承群体若形成主张，归 movement。 |
| `taxon` | `term` | 「能人」：一个词还是一个分类单元？ | `taxon` | 有形态、年代、行为陈述的分类单元归 taxon；只有名称与定义的归 term。译名争议写进 taxon 的 conflicts，不另建 term 卡。 |
| `institution` | `place` | 「××工场」「××博物馆」：地点还是机构？ | `institution` | 先看有没有成员、章程、职务或雇佣陈述：有则 institution，没有则只是 place。只有地名 + 产出（如兰代尔派克斧头工场）时归 place/site，产出用 produced_at 指向作品。 |
| `work` | `term` | 器物类名（手斧、砍斫器）：类型还是作品？ | `work` | 来源以类名陈述形制、材料、工艺与用途时，按型制建 work（scope=type）；只解释词义而无形制陈述时才是 term/technical_term。 |
| `work` | `material` | 陶罐与黏土：作品还是材料？ | `work` | 具体器物归 work；材料本身归 material。一件作品的用料写 work.medium_material，不因此建材料卡；材料卡只在能跨多件作品比较时建。 |
| `work` | `procedure` | 复合工具、装配件：作品还是工序？ | `work` | 成品归 work（复合写在 format_structure）；把材料固定起来的操作归 procedure/assembly。属性不建卡，操作才建卡。 |
| `work` | `place` | 岩画、壁画、摩崖石刻：是作品还是地点的一部分？ | `work` | 图像是被制作的造物，归 work/rock_art；洞窟、崖壁、高原只提供空间坐标，归 place。两卡分建，用 located_at 连接。判据是「有没有被制作」而不是「长在什么地方」。 |
| `publication` | `archive` | 已刊的书、已编校的通信集：出版物还是档案？ | `publication` | 只看出版状态：已刊行、有版本与页码者归 publication；未刊、需档号或叶码定位者归 archive。主题是「通信」「手稿」不影响判断。 |
| `publication` | `concept` | 一本书与它提出的理论：分别建还是一起建？ | `publication` | 书是出版物（载体），理论是 concept（主张）。两者分建并用 proposes／proposed_in 连接；不得把理论写进书的 contents 就算完。 |
| `term` | `concept` | 「三时代体系」「走出非洲」：词还是观念？ | `concept` | 能用一个词下定义的是 term；需要多个术语、有命题、可被反驳的是 concept。判据是「有没有主张」，不是「是不是专名」。 |
| `term` | `movement` | 奥杜韦文化、绳文：是术语还是流派？ | `term` | movement 要求共同主张 + 形式取向 + 多名行动者；考古学文化与时期名只有命名、时段与器物组合，归 term/industry_name 或 period_name。 |
| `term` | `procedure` | 「勒瓦卢瓦技术」：术语还是工序？ | `procedure` | 有输入、步骤、产出且可重复的归 procedure；只解释名词含义的归 term。名称里带「技术」「法」「工艺」不构成判据，看有没有步骤。 |
| `term` | `event` | 「石器时代」「某某革命」：时期还是事件？ | `term` | 时期是可界定时段的名称（term/period_name），事件有起止与参与者（event）。「工业革命」这类既指过程又指时期的，以事件建卡，时期义写进 scope_note。 |
| `concept` | `movement` | 「走出非洲」与「包豪斯」：观念还是流派？ | `concept` | 单一命题归 concept；有共同主张 + 形式语汇 + 多名行动者 + 可界定时段的归 movement。判据是「有没有一群人在做」。 |
| `material` | `procedure` | 「绿岩」「打磨抛光」：材料还是做法？ | `material` | 物质本身归 material；对它施加的可重复操作归 procedure。材料的可加工性写进 material.properties，加工步骤写进 procedure.process_steps。 |
| `procedure` | `event` | 「委托缔约」与「某次委托」。 | `procedure` | 可重复的做法归 procedure；某一次具体的谈判、签署、交付归 event。判据是「换个人重做一次还成立吗」。 |
## 三、语料触发但未标易混的对

| A | B | 归 | 理由 |
|---|---|---|---|
| `person` | `institution` | `institution` | 组织归 institution，人名归 person；两者分建，用 founded_by／named_after 连接。不因同名而合并。 |
| `person` | `term` | `person` | 指人的归 person，指词义与命名用法的归 term；「某某式」是风格名（term/style_name），不是人。 |
| `group` | `concept` | `concept` | 泛指的社会形态与阶段特征归 concept 或 term/social_form_name；有专名与具体构成的群体归 group。 |
| `institution` | `procedure` | `institution` | 组织有成员与职务，归 institution；工序有输入与步骤，归 procedure。行会有章程，归 institution/association。 |
| `work` | `concept` | `work` | 有可描述的构成与组织规则、被制作出来的系统归 work/system；讲主张与争论的归 concept。证据只到提及层面时两者都不建。 |
| `archive` | `concept` | `archive` | 文献形态归 archive；其中提出的主张若被独立讨论，另建 concept 并用 documented_in 连接。 |
| `term` | `material` | `material` | 材料在有组成、性能与多件应用时归 material；只在词义层面出现（如「绿岩」一词的得名）时并入 material 的名称字段，不另建 term。 |
| `movement` | `event` | `event` | 有起止与参与者的一次发生归 event；跨多年、有共同主张与形式取向的归 movement。系列展的单届归 event，整个系列若形成主张可归 movement。 |
| `procedure` | `place` | `place` | 地名归 place，做法归 procedure；「某地出产」是关系层的 produced_at，不写进 procedure 的名称。 |
## 四、自动裁决（59 对）

| A | B | 归 | 依据 |
|---|---|---|---|
| `person` | `work` | `work` | `work` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `person` | `publication` | `publication` | `publication` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `person` | `archive` | `archive` | `archive` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `person` | `concept` | `concept` | `concept` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `person` | `movement` | `movement` | `movement` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `person` | `material` | `material` | `material` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `person` | `procedure` | `procedure` | `procedure` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `person` | `event` | `event` | `event` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `person` | `place` | `place` | `place` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `group` | `publication` | `publication` | `publication` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `group` | `archive` | `archive` | `archive` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `group` | `material` | `material` | `material` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `group` | `procedure` | `procedure` | `procedure` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `group` | `event` | `event` | `event` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `group` | `place` | `place` | `place` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `taxon` | `institution` | `institution` | `institution` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `taxon` | `work` | `work` | `work` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `taxon` | `publication` | `publication` | `publication` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `taxon` | `archive` | `archive` | `archive` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `taxon` | `concept` | `concept` | `concept` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `taxon` | `material` | `material` | `material` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `taxon` | `procedure` | `procedure` | `procedure` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `taxon` | `event` | `event` | `event` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `taxon` | `place` | `place` | `place` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `institution` | `work` | `institution` | `institution` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `institution` | `publication` | `institution` | `institution` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `institution` | `archive` | `institution` | `institution` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `institution` | `term` | `term` | `term` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `institution` | `concept` | `concept` | `concept` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `institution` | `movement` | `movement` | `movement` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `institution` | `material` | `material` | `material` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `institution` | `event` | `event` | `event` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `work` | `publication` | `work` | `work` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `work` | `archive` | `work` | `work` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `work` | `movement` | `movement` | `movement` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `work` | `event` | `event` | `event` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `publication` | `term` | `term` | `term` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `publication` | `movement` | `movement` | `movement` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `publication` | `material` | `material` | `material` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `publication` | `procedure` | `procedure` | `procedure` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `publication` | `event` | `event` | `event` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `publication` | `place` | `place` | `place` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `archive` | `term` | `term` | `term` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `archive` | `movement` | `movement` | `movement` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `archive` | `material` | `material` | `material` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `archive` | `procedure` | `procedure` | `procedure` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `archive` | `event` | `event` | `event` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `archive` | `place` | `place` | `place` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `term` | `place` | `term` | `term` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `concept` | `material` | `concept` | `concept` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `concept` | `procedure` | `concept` | `concept` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `concept` | `event` | `concept` | `concept` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `concept` | `place` | `concept` | `concept` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `movement` | `material` | `movement` | `movement` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `movement` | `procedure` | `movement` | `movement` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `movement` | `place` | `movement` | `movement` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `material` | `event` | `material` | `material` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `material` | `place` | `material` | `material` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |
| `event` | `place` | `event` | `event` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。 |