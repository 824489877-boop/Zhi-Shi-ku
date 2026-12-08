# 第四步 · 硬案例词典

> 34 个真实出现过的歧义对象，逐条给强制裁决。这些不是示例卡，是判定规则的判例。
>
> 类型目录：`catalog/types.json`｜域画像：`profile/design-history.json`｜裁决输入：`step4/inputs/*.json`
>
> 生成器：`step4/boundary.py`｜输入指纹：`e1d9ff706d86`

## 一、总览

| 归到的类型／子类 | 案例数 |
|---|---|
| 不建卡 | 4 |
| `work/rock_art` | 2 |
| `place/site` | 2 |
| `term/industry_name` | 2 |
| `concept` | 2 |
| `work/tool` | 2 |
| `publication/monograph` | 2 |
| `term/classification` | 1 |
| `term/period_name` | 1 |
| `procedure/craft_technique` | 1 |
| `taxon/species` | 1 |
| `taxon/subspecies` | 1 |
| `term/social_form_name` | 1 |
| `group/people` | 1 |
| `group/family` | 1 |
| `institution/school` | 1 |
| `place/city` | 1 |
| `institution/museum` | 1 |
| `person/theorist` | 1 |
| `work/vehicle` | 1 |
| `work/ceramics` | 1 |
| `material/ceramic` | 1 |
| `publication/edited_volume` | 1 |
| `procedure/design_method` | 1 |
| `institution/workshop` | 1 |
## 二、逐条

| # | 对象 | 候选 | 裁决 | 判据 | 出处 |
|---|---|---|---|---|---|
| H01 | 洞穴壁画（拉斯科、阿尔塔米拉、阿杰尔高原） | `work`／`place` | `work/rock_art` | 图像本体是被制作的造物，属于作品；洞窟只提供空间坐标，另建 place/site。两卡用 located_at 连接，不把壁画内容写进 place 的字段。 | ch01:L116、ch01:L126 |
| H02 | 拉斯科洞窟 | `place`／`work` | `place/site` | 洞窟是「在……之内」的空间实体，本身不是被设计的造物；洞内壁画另建 work/rock_art。同一地名既是被发现地又被当成作品名时，以空间实体为 place。 | ch01:L116 |
| H03 | 兰代尔派克斧头工场 | `institution`／`place`／`procedure` | `place/site` | 「工场」二字不足以建机构卡：来源没有成员、章程、职务或雇佣关系的陈述。只作 place/site，产出关系用 produced_at 指向作品。有成员与组织陈述时才补建 institution/workshop。 | ch01:L89、ch01:L98 |
| H04 | 奥杜韦文化 | `term`／`movement`／`event` | `term/industry_name` | 它是考古学家给一类石器工业起的名字，没有主张、没有成员名册，不构成 movement；也不是一次性发生。可定义、有命名来源与时段，归 term。 | ch01:L38、ch01:L40 |
| H05 | 绳文（Jomon） | `term`／`movement` | `term/industry_name` | 同时指文化与时期，但一张卡只能取一个子类：以考古学文化（industry_name）建卡，时期含义写进 definition 与 scope_note。不另建 period_name 卡，避免同一实体两卡各说一半。 | ch01:L110 |
| H06 | Mode 1—Mode 5 | `term`／`concept` | `term/classification` | 五档是分类体系的档位名，不是可争论的思想整体（那是 concept）。Mode 3 与莫斯特指同一实体时，在 usage_history 记别名，不重复建卡。 | ch01:L40、ch01:L75、ch01:L79 |
| H07 | 石器时代／旧石器时代／中石器时代／新石器时代 | `term`／`event` | `term/period_name` | 时期是可定义、可争议的名称，不是一次性发生。判据不用「有可考用法」，改用「可界定时段」——这正是不以用法为判据的子类例外。 | ch01:L81、ch01:L83 |
| H08 | 三时代体系 | `concept`／`term` | `concept` | 它是一条主张（按石、青铜、铁三种材料分期），可被反驳、有提出者与语境；单个词可定义的才是 term。 | ch01:L81 |
| H09 | 勒瓦卢瓦技术 | `procedure`／`term`／`work` | `procedure/craft_technique` | 有输入（石核）、步骤（通体修理）与产出（预定形状的石片），可重复可传授，归 procedure。术语义只在需要单独解释「勒瓦卢瓦」这一词时另建 term。 | ch01:L75 |
| H10 | 手斧（型制） | `work`／`term` | `work/tool` | 型制级作品：来源以类名陈述形制、工艺与用途，instance_boundary 写 scope=type。同型制的多件实物不重复建卡。 | ch01:L42、ch01:L44 |
| H11 | 图1.02 阿舍利手斧（单件） | `work`／`term` | `work/tool` | 单件级作品：有图注、年代区间与形制描述，instance_boundary 写 scope=instance。与「手斧（型制）」那条的型制卡并存，用 instance_of 连接，不合并。 | ch01:L64 |
| H12 | 能人（Homo habilis） | `taxon`／`person`／`term` | `taxon/species` | 生物分类单元：有学名、年代、工具行为陈述，但不是可指认的单个自然人（person 不成立），也不只是词（term 太薄）。 | ch01:L8 |
| H13 | 穴居人（尼安德特人） | `taxon`／`group` | `taxon/subspecies` | 它是生物分类上的亚种，不是社会群体：归属由体质与遗传界定，不由血缘、地缘或认同界定。group 收的是社会群体。 | ch01:L75 |
| H14 | 狩猎者和采集者（泛称） | `group`／`term`／`concept` | `term/social_form_name` | 它不是一个群体，而是一个社会形态名：没有专名、没有可指认的构成，group 的判据（成员与活动）不成立；作为术语可定义、可比较，故归 term/social_form_name。与「人们」「大众」这类无可定义内容的泛称不同——后者才是泛称不建卡。 | ch01:L16、ch01:L96 |
| H15 | 阿纳姆地原住民艺术家 | `group`／`person` | `group/people` | 有多人、有地域、有身份归属与创作陈述，符合 group；不是单个自然人。若来源点名某一位艺术家，另建 person 并用 created_by 连接。 | ch01:L114 |
| H16 | 阿尔多布兰迪尼家族 | `group`／`institution`／`person` | `group/family` | 归属规则是血缘与联姻，不是章程、职务或雇佣，institution 的判据过不了；也不是单个自然人。源卡原用 family 类型，本契约改为 group 的子类。 | cards:03-family-aldobrandini-family.md |
| H17 | 圣路加学院（Accademia di San Luca） | `institution`／`group` | `institution/school` | 有章程、职务与成员资格，属 institution；不是靠血缘或认同维系的群体。学院所在的建筑另建 work/building。 | cards:05-institution-accademia-di-san-luca.md |
| H18 | 罗马（城） | `place`／`work` | `place/city` | 城市作为空间与行政实体归 place；城内的建筑、广场、街区分别是 work 与 place/district。不因「城市也是人造物」就归 work。 | cards:07-place-rome.md |
| H19 | 丹麦国家博物馆 | `institution`／`place` | `institution/museum` | 有职能（收藏、陈列）与机构身份，归 institution；馆舍建筑与所在城市另建 work/building 与 place。 | ch01:L81 |
| H20 | 《人类进化过程》（The Transformations of Man） | `publication`／`concept`／`archive` | `publication/monograph` | 已刊行的书，有作者与书名，归 publication。本章只出现书名与作者、无内容陈述，「内容与论证」「接受与研究」两节整节省略，不得用书名推测论点。 | ch01:L16 |
| H21 | 刘易斯·芒福德 | `person`／`institution` | `person/theorist` | 单个自然人，且有超出姓名的实质陈述（著作与观点），归 person；其任职机构进关系层。 | ch01:L16 |
| H22 | 独木舟 | `work`／`material` | `work/vehicle` | 被制作、可使用的水上运载工具，归 work/vehicle（子类已扩为「运载工具（车／船／飞行器）」）。所用木材本身建 material，不写进作品的内容字段。 | ch01:L79 |
| H23 | 图1.05 陶制炊具 | `work`／`material` | `work/ceramics` | 具体一件器物，归 work/ceramics。黏土作为材料另建 material/ceramic；材料卡讲成分与性能，作品卡讲形制与用途。 | ch01:L106、ch01:L110 |
| H24 | 黏土 | `material`／`work`／`term` | `material/ceramic` | 材料本身：有可辨识组成与性能，在多件器物上形成可比较的应用，且有可考的应用时段。单件作品的用料写在 work.medium_material，不建材料卡。 | ch01:L110 |
| H25 | 绳纹按压图案／重复几何图形 | `work`／`term` | 不建卡 | 装饰母题不是独立知识元：写进所属作品的 visual_features；只有当它被单独命名、并被反复用来指认某一风格时，才建 term（风格名）或作为某类型卡的检索标签。 | ch01:L110 |
| H26 | 书写系统 | `work`／`concept` | 不建卡 | 本章只有 3 处提及、无构成与机制陈述，证据不足以建卡。若他章给出符号清单与组织规则，按 work/system 建（被设计出来的符号系统）；给出的是主张与争论，则归 concept。 | ch01:L22、ch01:L26、ch01:L128 |
| H27 | 走出非洲理论／多地区进化说 | `concept`／`term`／`movement` | `concept` | 有命题（现代人类起源于非洲并迁出）、有提出者、有对抗理论、有证据检验，属 concept。movement 要求共同主张之外还有形式取向与多名行动者，此处不成立。 | ch01:L30 |
| H28 | 复合工具 | `work`／`procedure` | 不建卡 | 「复合」是属性不是类型：属性写进具体作品的 format_structure（两种材料结合）；把材料固定到杆上的操作归 procedure/assembly。不为属性建卡。 | ch01:L79 |
| H29 | 阿杰尔高原岩刻 | `work`／`place` | `work/rock_art` | 与「洞穴壁画」同判：图像归 work/rock_art，高原归 place/region。两卡用 located_at 连接。 | ch01:L126 |
| H30 | 碳年代测定技术 | `procedure`／`term` | 不建卡 | 本章只作为方法名提及，没有输入、步骤与产出，procedure 的判据不成立，不建卡。他章给出流程时再建 procedure/analytical_method。 | ch01:L114 |
| H31 | 《Patrons and Painters》（源卡作 archive） | `archive`／`publication` | `publication/monograph` | 已刊行、有出版与版本信息的书，按本契约归 publication；源卡归 archive 属旧范式遗留。archive 只收未刊、需档号或叶码定位的材料。迁移时改类型并保留原证据。 | cards:11-archive-patrons-and-painters.md |
| H32 | 已编校出版的通信集 | `archive`／`publication` | `publication/edited_volume` | 有编者与版次的通信集是出版物；未刊原件、单封信归 archive。判断只看出版状态，不看主题是不是「通信」。 | cards:12-archive-montaiglon-academy-correspondence.md |
| H33 | 委托契约程序 | `procedure`／`event` | `procedure/design_method` | 可重复的缔约做法，有角色、协商事项与产出，归 procedure；某一次具体委托的谈判与签署才是 event。 | cards:15-procedure-commission-contracting.md |
| H34 | 莫卧儿宫廷工坊（阿克巴、贾汉吉、沙贾汗） | `institution`／`place`／`procedure` | `institution/workshop` | H03 的对照例：源内明说「为艺术家设置宫廷工坊」「皇室主导工艺品制造」，有成员（艺术家）与职务（君主委派、连续三世设立），归 institution/workshop。世袭职位不改变机构身份——它不是只有地名与产出的生产点，而是持续用工与委派的組織。宫廷驻地另建 place，工坊产品另建 work，用 located_at／produced_at 连接；判断次序仍是先看成员与职务，再看形制，最后才按空间归 place。 | ch07:L394、cards:step3/build/units/institutions/akbar-2.md |
---

## 三、复用规则

- 判例的效力在**判据**，不在对象。换一章出现同类对象，照判据走，不必再问。
- 新判例必须写清「候选」一栏：候选集合是 `pairs.json` 强制声明的来源，漏写会让闭包检查失效。
- 判「不建卡」的，要在 `rule` 里写清证据缺在哪：是来源没陈述，还是陈述属于属性而非对象。
