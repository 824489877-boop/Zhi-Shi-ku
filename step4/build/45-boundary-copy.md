## 11 类型边界与发现（第四步，全局适用）

> 本章优先于第 2 节的类型判定：两者冲突时，按本章执行。
> 类型从 12 类增至 14 类，子类 123 个，
> 类型专有字段 166 个。第 3 节起的卡片形态未变。

### 11.1 五条总则

1. **判据优先于名称**。先看对象满足哪一条 `test`，再看它在来源里叫什么。名称像什么不算依据。
2. **sub_type 单值**。一张卡只能取一个子类。具有双重身份的对象（如绳文既是文化又是时期）以其中一个建卡，另一身份写进 `definition`／`scope_note`，需要时用关系层表达。
3. **粒度必须写明**。每个类型的最后一个字段都是对象边界；卡上必须写清这条卡指单件、型制还是集合。同一型制的若干实物，不重复建卡。
4. **判据不足不建卡**。落不进任何 `test` 的对象，先按 discovery_threshold 记入候选清单；未达门槛的，走 route 给出的既有落点，或明确不建。
5. **关系不代替类型**。两个对象的联系进关系层，不能因为「关系密切」就把它们并成一类，也不能因此建一张混合卡。

### 11.2 粒度：一条卡只指一个范围

| 粒度 | 含什么 | 怎么写 |
|---|---|---|
| `instance` 单件／单次 | 有独立编号、年代或出土地的具体实物；一件一卡。 | 写在 `instance_boundary`／`boundary_note` 里 |
| `type` 型制／类别 | 来源以类名陈述形制与工艺（手斧、砍斫器）；一型一卡，`instance_boundary` 写 `scope=type`。 | 写在 `instance_boundary`／`boundary_note` 里 |
| `aggregate` 集合／群体 | 以群体或组合为单位（族群、家族、器物组合）；组合本身不建卡，用关系层聚合。 | 写在 `instance_boundary`／`boundary_note` 里 |

同一型制的多件实物**不重复建卡**：有独立编号、年代或出土地的，建单件卡（`scope=instance`）；
来源只以类名陈述形制与工艺的，建型制卡（`scope=type`）。两类并存时用 `instance_of` 连接。

### 11.3 易混类型的裁决

只列会混淆的对。未列出的对按第 2.1 节判定顺序执行，命中即停。

| 对 | 判据问题 | 归 | 理由 |
|---|---|---|---|
| `person` ／ `group` | 「原住民艺术家」与某一位艺术家。 | `group` | 多人集合归 group，可指认的单个自然人归 person。来源点名个人时建 person，群体另建 group，用 member_of 连接。 |
| `person` ／ `taxon` | 「能人」与「利基」：都是人？ | `taxon` | 物种、亚种、属归 taxon；单个自然人归 person。taxon 的年代是物种存续期，person 的生卒是个体生命。 |
| `group` ／ `taxon` | 穴居人、智人：人群还是物种？ | `taxon` | 由体质与遗传界定的分类单元归 taxon；由血缘、地缘、身份或认同界定的社会群体归 group。「人」字不构成判据。 |
| `group` ／ `institution` | 家族、族群、阶层与学院、公司：都是「集体」，怎么分？ | `institution` | 归属规则是章程、职务或雇佣的归 institution；是血缘、地缘、身份或自我认同的归 group。有章程的家族企业归 institution，家族本身仍归 group/family。 |
| `group` ／ `term` | 「狩猎采集者」：术语还是人群？ | `term` | 泛称、无专名、无构成，归 term/social_form_name；有专名、有成员与活动陈述的群体归 group。判据是「能不能指认到具体一群人」。 |
| `group` ／ `movement` | 一个学派／一群主张相同的人：人群还是流派？ | `movement` | 有共同主张与形式取向、跨越多个行动者或机构者归 movement；只是同族、同乡、同业的归 group。师承群体若形成主张，归 movement。 |
| `taxon` ／ `term` | 「能人」：一个词还是一个分类单元？ | `taxon` | 有形态、年代、行为陈述的分类单元归 taxon；只有名称与定义的归 term。译名争议写进 taxon 的 conflicts，不另建 term 卡。 |
| `institution` ／ `place` | 「××工场」「××博物馆」：地点还是机构？ | `institution` | 先看有没有成员、章程、职务或雇佣陈述：有则 institution，没有则只是 place。只有地名 + 产出（如兰代尔派克斧头工场）时归 place/site，产出用 produced_at 指向作品。 |
| `work` ／ `term` | 器物类名（手斧、砍斫器）：类型还是作品？ | `work` | 来源以类名陈述形制、材料、工艺与用途时，按型制建 work（scope=type）；只解释词义而无形制陈述时才是 term/technical_term。 |
| `work` ／ `material` | 陶罐与黏土：作品还是材料？ | `work` | 具体器物归 work；材料本身归 material。一件作品的用料写 work.medium_material，不因此建材料卡；材料卡只在能跨多件作品比较时建。 |
| `work` ／ `procedure` | 复合工具、装配件：作品还是工序？ | `work` | 成品归 work（复合写在 format_structure）；把材料固定起来的操作归 procedure/assembly。属性不建卡，操作才建卡。 |
| `work` ／ `place` | 岩画、壁画、摩崖石刻：是作品还是地点的一部分？ | `work` | 图像是被制作的造物，归 work/rock_art；洞窟、崖壁、高原只提供空间坐标，归 place。两卡分建，用 located_at 连接。判据是「有没有被制作」而不是「长在什么地方」。 |
| `publication` ／ `archive` | 已刊的书、已编校的通信集：出版物还是档案？ | `publication` | 只看出版状态：已刊行、有版本与页码者归 publication；未刊、需档号或叶码定位者归 archive。主题是「通信」「手稿」不影响判断。 |
| `publication` ／ `concept` | 一本书与它提出的理论：分别建还是一起建？ | `publication` | 书是出版物（载体），理论是 concept（主张）。两者分建并用 proposes／proposed_in 连接；不得把理论写进书的 contents 就算完。 |
| `term` ／ `concept` | 「三时代体系」「走出非洲」：词还是观念？ | `concept` | 能用一个词下定义的是 term；需要多个术语、有命题、可被反驳的是 concept。判据是「有没有主张」，不是「是不是专名」。 |
| `term` ／ `movement` | 奥杜韦文化、绳文：是术语还是流派？ | `term` | movement 要求共同主张 + 形式取向 + 多名行动者；考古学文化与时期名只有命名、时段与器物组合，归 term/industry_name 或 period_name。 |
| `term` ／ `procedure` | 「勒瓦卢瓦技术」：术语还是工序？ | `procedure` | 有输入、步骤、产出且可重复的归 procedure；只解释名词含义的归 term。名称里带「技术」「法」「工艺」不构成判据，看有没有步骤。 |
| `term` ／ `event` | 「石器时代」「某某革命」：时期还是事件？ | `term` | 时期是可界定时段的名称（term/period_name），事件有起止与参与者（event）。「工业革命」这类既指过程又指时期的，以事件建卡，时期义写进 scope_note。 |
| `concept` ／ `movement` | 「走出非洲」与「包豪斯」：观念还是流派？ | `concept` | 单一命题归 concept；有共同主张 + 形式语汇 + 多名行动者 + 可界定时段的归 movement。判据是「有没有一群人在做」。 |
| `material` ／ `procedure` | 「绿岩」「打磨抛光」：材料还是做法？ | `material` | 物质本身归 material；对它施加的可重复操作归 procedure。材料的可加工性写进 material.properties，加工步骤写进 procedure.process_steps。 |
| `procedure` ／ `event` | 「委托缔约」与「某次委托」。 | `procedure` | 可重复的做法归 procedure；某一次具体的谈判、签署、交付归 event。判据是「换个人重做一次还成立吗」。 |

### 11.4 判例：这些对象这样归

只写裁决与判据。判例的效力在判据，不在对象——换一章遇到同类，按判据走。

| 对象 | 候选 | 裁决 | 判据 |
|---|---|---|---|
| 洞穴壁画（拉斯科、阿尔塔米拉、阿杰尔高原） | `work`／`place` | `work/rock_art` | 图像本体是被制作的造物，属于作品；洞窟只提供空间坐标，另建 place/site。两卡用 located_at 连接，不把壁画内容写进 place 的字段。 |
| 拉斯科洞窟 | `place`／`work` | `place/site` | 洞窟是「在……之内」的空间实体，本身不是被设计的造物；洞内壁画另建 work/rock_art。同一地名既是被发现地又被当成作品名时，以空间实体为 place。 |
| 兰代尔派克斧头工场 | `institution`／`place`／`procedure` | `place/site` | 「工场」二字不足以建机构卡：来源没有成员、章程、职务或雇佣关系的陈述。只作 place/site，产出关系用 produced_at 指向作品。有成员与组织陈述时才补建 institution/workshop。 |
| 奥杜韦文化 | `term`／`movement`／`event` | `term/industry_name` | 它是考古学家给一类石器工业起的名字，没有主张、没有成员名册，不构成 movement；也不是一次性发生。可定义、有命名来源与时段，归 term。 |
| 绳文（Jomon） | `term`／`movement` | `term/industry_name` | 同时指文化与时期，但一张卡只能取一个子类：以考古学文化（industry_name）建卡，时期含义写进 definition 与 scope_note。不另建 period_name 卡，避免同一实体两卡各说一半。 |
| Mode 1—Mode 5 | `term`／`concept` | `term/classification` | 五档是分类体系的档位名，不是可争论的思想整体（那是 concept）。Mode 3 与莫斯特指同一实体时，在 usage_history 记别名，不重复建卡。 |
| 石器时代／旧石器时代／中石器时代／新石器时代 | `term`／`event` | `term/period_name` | 时期是可定义、可争议的名称，不是一次性发生。判据不用「有可考用法」，改用「可界定时段」——这正是不以用法为判据的子类例外。 |
| 三时代体系 | `concept`／`term` | `concept` | 它是一条主张（按石、青铜、铁三种材料分期），可被反驳、有提出者与语境；单个词可定义的才是 term。 |
| 勒瓦卢瓦技术 | `procedure`／`term`／`work` | `procedure/craft_technique` | 有输入（石核）、步骤（通体修理）与产出（预定形状的石片），可重复可传授，归 procedure。术语义只在需要单独解释「勒瓦卢瓦」这一词时另建 term。 |
| 手斧（型制） | `work`／`term` | `work/tool` | 型制级作品：来源以类名陈述形制、工艺与用途，instance_boundary 写 scope=type。同型制的多件实物不重复建卡。 |
| 图1.02 阿舍利手斧（单件） | `work`／`term` | `work/tool` | 单件级作品：有图注、年代区间与形制描述，instance_boundary 写 scope=instance。与「手斧（型制）」那条的型制卡并存，用 instance_of 连接，不合并。 |
| 能人（Homo habilis） | `taxon`／`person`／`term` | `taxon/species` | 生物分类单元：有学名、年代、工具行为陈述，但不是可指认的单个自然人（person 不成立），也不只是词（term 太薄）。 |
| 穴居人（尼安德特人） | `taxon`／`group` | `taxon/subspecies` | 它是生物分类上的亚种，不是社会群体：归属由体质与遗传界定，不由血缘、地缘或认同界定。group 收的是社会群体。 |
| 狩猎者和采集者（泛称） | `group`／`term`／`concept` | `term/social_form_name` | 它不是一个群体，而是一个社会形态名：没有专名、没有可指认的构成，group 的判据（成员与活动）不成立；作为术语可定义、可比较，故归 term/social_form_name。与「人们」「大众」这类无可定义内容的泛称不同——后者才是泛称不建卡。 |
| 阿纳姆地原住民艺术家 | `group`／`person` | `group/people` | 有多人、有地域、有身份归属与创作陈述，符合 group；不是单个自然人。若来源点名某一位艺术家，另建 person 并用 created_by 连接。 |
| 阿尔多布兰迪尼家族 | `group`／`institution`／`person` | `group/family` | 归属规则是血缘与联姻，不是章程、职务或雇佣，institution 的判据过不了；也不是单个自然人。源卡原用 family 类型，本契约改为 group 的子类。 |
| 圣路加学院（Accademia di San Luca） | `institution`／`group` | `institution/school` | 有章程、职务与成员资格，属 institution；不是靠血缘或认同维系的群体。学院所在的建筑另建 work/building。 |
| 罗马（城） | `place`／`work` | `place/city` | 城市作为空间与行政实体归 place；城内的建筑、广场、街区分别是 work 与 place/district。不因「城市也是人造物」就归 work。 |
| 丹麦国家博物馆 | `institution`／`place` | `institution/museum` | 有职能（收藏、陈列）与机构身份，归 institution；馆舍建筑与所在城市另建 work/building 与 place。 |
| 《人类进化过程》（The Transformations of Man） | `publication`／`concept`／`archive` | `publication/monograph` | 已刊行的书，有作者与书名，归 publication。本章只出现书名与作者、无内容陈述，「内容与论证」「接受与研究」两节整节省略，不得用书名推测论点。 |
| 刘易斯·芒福德 | `person`／`institution` | `person/theorist` | 单个自然人，且有超出姓名的实质陈述（著作与观点），归 person；其任职机构进关系层。 |
| 独木舟 | `work`／`material` | `work/vehicle` | 被制作、可使用的水上运载工具，归 work/vehicle（子类已扩为「运载工具（车／船／飞行器）」）。所用木材本身建 material，不写进作品的内容字段。 |
| 图1.05 陶制炊具 | `work`／`material` | `work/ceramics` | 具体一件器物，归 work/ceramics。黏土作为材料另建 material/ceramic；材料卡讲成分与性能，作品卡讲形制与用途。 |
| 黏土 | `material`／`work`／`term` | `material/ceramic` | 材料本身：有可辨识组成与性能，在多件器物上形成可比较的应用，且有可考的应用时段。单件作品的用料写在 work.medium_material，不建材料卡。 |
| 绳纹按压图案／重复几何图形 | `work`／`term` | 不建卡 | 装饰母题不是独立知识元：写进所属作品的 visual_features；只有当它被单独命名、并被反复用来指认某一风格时，才建 term（风格名）或作为某类型卡的检索标签。 |
| 书写系统 | `work`／`concept` | 不建卡 | 本章只有 3 处提及、无构成与机制陈述，证据不足以建卡。若他章给出符号清单与组织规则，按 work/system 建（被设计出来的符号系统）；给出的是主张与争论，则归 concept。 |
| 走出非洲理论／多地区进化说 | `concept`／`term`／`movement` | `concept` | 有命题（现代人类起源于非洲并迁出）、有提出者、有对抗理论、有证据检验，属 concept。movement 要求共同主张之外还有形式取向与多名行动者，此处不成立。 |
| 复合工具 | `work`／`procedure` | 不建卡 | 「复合」是属性不是类型：属性写进具体作品的 format_structure（两种材料结合）；把材料固定到杆上的操作归 procedure/assembly。不为属性建卡。 |
| 阿杰尔高原岩刻 | `work`／`place` | `work/rock_art` | 与「洞穴壁画」同判：图像归 work/rock_art，高原归 place/region。两卡用 located_at 连接。 |
| 碳年代测定技术 | `procedure`／`term` | 不建卡 | 本章只作为方法名提及，没有输入、步骤与产出，procedure 的判据不成立，不建卡。他章给出流程时再建 procedure/analytical_method。 |
| 《Patrons and Painters》（源卡作 archive） | `archive`／`publication` | `publication/monograph` | 已刊行、有出版与版本信息的书，按本契约归 publication；源卡归 archive 属旧范式遗留。archive 只收未刊、需档号或叶码定位的材料。迁移时改类型并保留原证据。 |
| 已编校出版的通信集 | `archive`／`publication` | `publication/edited_volume` | 有编者与版次的通信集是出版物；未刊原件、单封信归 archive。判断只看出版状态，不看主题是不是「通信」。 |
| 委托契约程序 | `procedure`／`event` | `procedure/design_method` | 可重复的缔约做法，有角色、协商事项与产出，归 procedure；某一次具体委托的谈判与签署才是 event。 |
| 莫卧儿宫廷工坊（阿克巴、贾汉吉、沙贾汗） | `institution`／`place`／`procedure` | `institution/workshop` | H03 的对照例：源内明说「为艺术家设置宫廷工坊」「皇室主导工艺品制造」，有成员（艺术家）与职务（君主委派、连续三世设立），归 institution/workshop。世袭职位不改变机构身份——它不是只有地名与产出的生产点，而是持续用工与委派的組織。宫廷驻地另建 place，工坊产品另建 work，用 located_at／produced_at 连接；判断次序仍是先看成员与职务，再看形制，最后才按空间归 place。 |

### 11.5 第四步新增的两类

**`taxon` 分类群**（11 字段）——回答「这是哪一类生物」。

- 判据：有一个被命名并界定的生物分类单元（种、亚种或属），且来源对其形态、年代或行为有超出名称的实质陈述。
- 边界：具体某个个体归 person；只有名称而无形态、年代或行为陈述的归 term；社会群体归 group。
- 子类：`species`、`subspecies`、`genus`、`lineage`、`other`
- 抓错点：把物种写成 `person`（个体）或 `term`（只有名称）。「能人」是 `taxon/species`，不是人。

**`group` 人群**（10 字段）——回答「这是哪一群人，凭什么算一群」。

- 判据：由可陈述的归属规则（血缘、婚姻、地域、身份或自我认同）界定的多人集合，且来源对其构成、活动或处境有实质陈述。
- 边界：有章程、职务或雇佣关系者归 institution；有共同主张与形式取向者归 movement；单个自然人归 person；生物分类单元归 taxon。
- 子类：`family`、`household`、`people`、`community`、`class`、`occupation_group`、`other`
- 抓错点：把家族写成 `institution`（章程／职务／雇佣不成立），把泛称（「狩猎采集者」）建卡。泛称写 `term/social_form_name`。

**`material` 已转正**：判据不变，不再需要「凑够 5 个实例才能建」。一件作品的用料仍写 `work.medium_material`，不建材料卡。

**`movement` 仍是扩展层**：暂缓裁决，不降级。遇到没有主张只有风格名的（如「哥特式」），写 `term/style_name`，不要硬建 `movement`。

### 11.6 四种情况不建卡

- **绳纹按压图案／重复几何图形**：装饰母题不是独立知识元：写进所属作品的 visual_features；只有当它被单独命名、并被反复用来指认某一风格时，才建 term（风格名）或作为某类型卡的检索标签。
- **书写系统**：本章只有 3 处提及、无构成与机制陈述，证据不足以建卡。若他章给出符号清单与组织规则，按 work/system 建（被设计出来的符号系统）；给出的是主张与争论，则归 concept。
- **复合工具**：「复合」是属性不是类型：属性写进具体作品的 format_structure（两种材料结合）；把材料固定到杆上的操作归 procedure/assembly。不为属性建卡。
- **碳年代测定技术**：本章只作为方法名提及，没有输入、步骤与产出，procedure 的判据不成立，不建卡。他章给出流程时再建 procedure/analytical_method。

除此之外还有一条通则：**属性不建卡**（复合、可折叠、防水），**派生视图不建卡**（器物组合、某主题下的作品清单），
**泛称不建卡**（人们、大众、某类工匠）。前两者写进所属对象的字段，后者写 `term/social_form_name`。

### 11.7 交稿前问自己四句

1. 这个对象的类型，是按 `test` 判出来的，还是按名字猜的？
2. 这条卡指的是单件、型制还是集合？`boundary_note`／`instance_boundary` 写了吗？
3. 候选里被我否掉的类型，否掉的理由能引到 `test` 的哪一句？
4. 有没有把属性、泛称、组合当成知识元建了卡？

四问有一问答不上，就不要交。
