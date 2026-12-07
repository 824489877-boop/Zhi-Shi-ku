# 证据层欠账清单（2026-12-07）

- E10「有值无证据行」：**530 条**，涉及 **116 张卡**，全部集中在 {'ch02': 530}。

- 按字段级别：**core 469 条**（卡住 `source_backed`）、conditional 57 条、optional 4 条。先把 core 补完，状态就能转正；conditional/optional 补不补只影响这两类提示是否消失。

- 另 1 条实例层提示：`publications/kaogongji.md` 的 `role: subject` 与 `type: publication` 非常见搭配（常见应为 work / concept / term）。

## 字段频次

| 字段 | 条数 | core 条数 |
|---|---:|---:|
| `boundary_note` | 69 | 69 |
| `title_original` | 41 | 41 |
| `term_zh` | 39 | 39 |
| `instance_boundary` | 31 | 31 |
| `time_range` | 27 | 0 |
| `characteristics` | 25 | 25 |
| `format_structure` | 22 | 22 |
| `date` | 22 | 22 |
| `definition` | 20 | 20 |
| `function_use` | 17 | 17 |
| `modern_name` | 16 | 16 |
| `period_role` | 15 | 15 |
| `significance` | 15 | 15 |
| `medium_material` | 14 | 14 |
| `distinctions` | 11 | 11 |
| `bibliographic_boundary` | 10 | 10 |
| `image_assets` | 10 | 0 |
| `publication_year` | 9 | 9 |
| `usage_history` | 9 | 9 |
| `term_original` | 9 | 9 |
| `major_contributions` | 7 | 7 |
| `contents` | 7 | 7 |
| `name_original` | 7 | 0 |
| `publication_place` | 6 | 6 |
| `publisher` | 6 | 6 |
| `occupation` | 6 | 6 |
| `applications` | 6 | 6 |
| `material_name_zh` | 6 | 6 |
| `group_name_zh` | 4 | 4 |
| `administrative_context` | 4 | 4 |
| `representation` | 4 | 0 |
| `active_period` | 3 | 3 |
| `properties` | 3 | 3 |
| `volume_issue` | 3 | 0 |
| `etymology` | 3 | 0 |
| `scope_note` | 2 | 2 |
| `action_name` | 2 | 2 |
| `membership_rule` | 2 | 2 |
| `relation_to_design` | 2 | 2 |
| `composition` | 2 | 2 |
| `production_context` | 2 | 0 |
| `event_zh` | 1 | 1 |
| `process` | 1 | 1 |
| `translation_status` | 1 | 1 |
| `material_name_original` | 1 | 1 |
| `historical_context` | 1 | 1 |
| `process_steps` | 1 | 1 |
| `purpose` | 1 | 1 |
| `key_dates` | 1 | 0 |
| `period_developed` | 1 | 0 |
| `translation_note` | 1 | 0 |
| `period_active` | 1 | 0 |
| `edition` | 1 | 0 |

## 逐卡清单

按 core 条数降序。跨度列取自卡内「知识主体」表，可直接回 `step3/source/chapter-02.md` 取逐字引文。

### 1. 楔形文字（`cuneiform`，ch02，8 条／core 7）

卡文件：`step3/build/units/terms/cuneiform.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `characteristics` | core | S1 §美索不达米亚 ¶11–12 | 发源于每个单字都形似实物的象形文字系统；随时间抽象化、数量缩减近三分之二；保留下… |
| 2 | `definition` | core | S1 §美索不达米亚 ¶11 | 苏美尔人最重要的发明；学者认为是最早有记载的文字，可追溯到公元前3000年前 |
| 3 | `distinctions` | core | S1 §美索不达米亚 ¶11 | 作为「象形文字系统」的后继与抽象化（前身按裁定并入本卡）；与埃及象形文字是两套不… |
| 4 | `term_original` | core | S1 §美索不达米亚 ¶11 | cuneiform |
| 5 | `term_zh` | core | S1 §美索不达米亚 ¶11 | 楔形文字 |
| 6 | `translation_status` | core | S1 §美索不达米亚 ¶11 | confirmed |
| 7 | `usage_history` | core | S1 §美索不达米亚 ¶12、¶14 | 记录员用芦苇笔在湿黏土上刻写，晒干或窑烤；泥板文书主要关于商业或行政事务，学校用… |
| 8 | `etymology` | conditional | S1 §美索不达米亚 ¶11 | 源于拉丁词语「楔形的」（wedge-shaped），参考箭头的外形 |

### 2. 犁（型制）（`plow-6000bp`，ch02，7 条／core 7）

卡文件：`step3/build/units/works/plow-6000bp.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `date` | core | S1 §美索不达米亚 ¶6 | 最早的犁可能追溯至 6000 年前，其发明建立在驯化牛的基础上；到公元前3000… |
| 2 | `format_structure` | core | S1 §美索不达米亚 ¶6 | 框架固定的竖直木桩在拉动过程中耕翻表层土壤 |
| 3 | `function_use` | core | S1 §美索不达米亚 ¶6 | 农耕：加快播种；耕翻表层土壤 |
| 4 | `instance_boundary` | core | S1 §美索不达米亚 ¶6 | 本卡是犁的型制，不是某个犁单件；苏美尔人引进的青铜刀片是犁的改进部件，并入本卡 |
| 5 | `medium_material` | core | S1 §美索不达米亚 ¶6 | 由套在牲口上的木质框架结构组成 |
| 6 | `significance` | core | S1 §美索不达米亚 ¶6 | 对农耕的重要性相当于弓箭对狩猎；还可能是第一个由动物而非人类驱动的复合工具 |
| 7 | `title_original` | core | S1 §美索不达米亚 ¶6 | 犁 |

### 3. 印章（型制）（`seal-undated`，ch02，7 条／core 7）

卡文件：`step3/build/units/works/seal-undated.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `date` | core | S1 §美索不达米亚 ¶16 | 大概创制于有文字记录的早期（源内未给具体年份） |
| 2 | `format_structure` | core | S1 §美索不达米亚 ¶16 | 其中一面刻有设计样式；按压潮湿黏土表面时留下反向图案 |
| 3 | `function_use` | core | S1 §美索不达米亚 ¶15–16 | 证明文件的真实性、确立财产所有权；签署文件、标记容器盖子和贮藏室门廊 |
| 4 | `instance_boundary` | core | S1 §美索不达米亚 ¶15、¶18 | 本卡是印章型制，不是图2.03 的圆柱印章单件（另建卡），也不是印度河流域印模（… |
| 5 | `medium_material` | core | S1 §美索不达米亚 ¶16 | 由烘烤过的砖块制成 |
| 6 | `significance` | core | S1 §美索不达米亚 ¶17 | 通过全体平民能辨识的图案证明物件的官方性，是特定图像具备公众权威性的早期例子；其… |
| 7 | `title_original` | core | S1 §美索不达米亚 ¶15 | 印章 |

### 4. 埃及象形文字（hieroglyphs）（`egyptian-hieroglyphs`，ch02，8 条／core 6）

卡文件：`step3/build/units/terms/egyptian-hieroglyphs.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §埃及 ¶4 | 本卡是埃及象形文字（hieroglyphs），不是楔形文字（term 另建卡） |
| 2 | `characteristics` | core | S1 §埃及 ¶4 | 某些象形文字音形一致，其他则是描绘生物或物体的象形体 |
| 3 | `definition` | core | S1 §埃及 ¶4 | 埃及人设计的象形文字系统，未采用楔形文字发展成的抽象音标符号 |
| 4 | `distinctions` | core | S1 §埃及 ¶4 | 与楔形文字（抽象音标符号）相区分，是两套不同的文字系统 |
| 5 | `term_original` | core | S1 §埃及 ¶4 | hieroglyphs |
| 6 | `term_zh` | core | S1 §埃及 ¶4 | 象形文字 |
| 7 | `etymology` | conditional | S1 §埃及 ¶4 | 希腊人称之为「hieroglyphs」，来源于「hieros」（神圣的）与「gl… |
| 8 | `time_range` | conditional | S1 §埃及 ¶4 | 最早可追溯至公元前3100年左右第一王朝早期；已知最晚雕刻于公元前394年 |

### 5. 图2.07 图坦卡蒙墓出土折叠椅（`ch02-fig07-bce1333`，ch02，7 条／core 6）

卡文件：`step3/build/units/works/ch02-fig07-bce1333.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `date` | core | S1 图2.07 图注 | 公元前 1333—公元前 1323 年 |
| 2 | `format_structure` | core | S1 §埃及 ¶12 | 两个交叉相扣、带弧形支撑面的木质框架组合 |
| 3 | `function_use` | core | S1 §埃及 ¶12 | 最可能用作军官的便椅 |
| 4 | `instance_boundary` | core | S1 图2.07 图注 | 本卡是图2.07 所示折叠椅单件，不是埃及家具型制（work 另建卡） |
| 5 | `significance` | core | S1 §埃及 ¶12 | 首个可折叠、便于携带的家具；折叠床可能首次利用零散空间作为设计的一部分 |
| 6 | `title_original` | core | S1 图2.07 图注 | 图坦卡蒙墓中出土的折叠椅 |
| 7 | `image_assets` | conditional | S1 图2.07 图注 | images/55df6bffd7cc75775d4e23c16457b88e3… |

### 6. 图2.08 印度河流域印模（`ch02-fig08-bce2500`，ch02，7 条／core 6）

卡文件：`step3/build/units/works/ch02-fig08-bce2500.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `date` | core | S1 图2.08 图注 | 公元前 2500—公元前 1700 年 |
| 2 | `format_structure` | core | S1 §印度河流域文明 ¶3 | 图案以动物为主，最常见一头类似公牛的动物站在可能是祭坛的物体前 |
| 3 | `function_use` | core | S1 §印度河流域文明 ¶3 | 未确定：可能是宗教护身符，或用来辨别商品 |
| 4 | `instance_boundary` | core | S1 图2.08 图注 | 本卡是图2.08 所示印度河流域印模，不是苏美尔印章（work 另建卡），不是皂… |
| 5 | `medium_material` | core | S1 §印度河流域文明 ¶3 | 皂石（块滑石） |
| 6 | `title_original` | core | S1 图2.08 图注 | 印度河流域印模，摩亨佐达罗 |
| 7 | `image_assets` | conditional | S1 图2.08 图注 | images/bae2467acdd19d42d63a8b1c11ae702a1… |

### 7. 图2.09 黏土牛车模型（`ch02-fig09-bce2400`，ch02，7 条／core 6）

卡文件：`step3/build/units/works/ch02-fig09-bce2400.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `date` | core | S1 图2.09 图注 | 约公元前2400年 |
| 2 | `format_structure` | core | S1 §印度河流域文明 ¶4 | 车箱种类不同（座椅形或带额外运输空间）；含纵横交错木梁制作的挽具 |
| 3 | `instance_boundary` | core | S1 图2.09 图注 | 本卡是图2.09 所示牛车模型，不是印度河流域文明（term 另建卡） |
| 4 | `medium_material` | core | S1 §印度河流域文明 ¶4 | 黏土（赤褐色雕像） |
| 5 | `significance` | core | S1 §印度河流域文明 ¶4 | 证明印度河流域人民发明木轮和由公牛拉动的木轮车 |
| 6 | `title_original` | core | S1 图2.09 图注 | 黏土牛车模型，摩亨佐达罗 |
| 7 | `image_assets` | conditional | S1 图2.09 图注 | images/36dc6dc3e618f0638df13422197f3dc0d… |

### 8. 《艺术史》（Art History）（`art-history`，ch02，6 条／core 6）

卡文件：`step3/build/units/publications/art-history.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `bibliographic_boundary` | core | S1 §著作 | 本卡是《艺术史》这一著作（参考文献） |
| 2 | `contents` | core | S1 §文献综述 ¶1 | 为本章的叙述框架构建提供帮助 |
| 3 | `publication_place` | core | S1 §著作 | New York |
| 4 | `publication_year` | core | S1 §著作 | 1995 |
| 5 | `publisher` | core | S1 §著作 | Harry N. Abrams |
| 6 | `title_original` | core | S1 §著作 | Art History |

### 9. 《中国传统工艺：历史、技艺与形式》（Chinese Arts & Crafts: History, Techniques and Forms）（`chinese-arts-and-crafts`，ch02，6 条／core 6）

卡文件：`step3/build/units/publications/chinese-arts-and-crafts.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `bibliographic_boundary` | core | S1 §著作 | 本卡是《中国传统工艺》这一著作（参考文献） |
| 2 | `contents` | core | S1 §文献综述 ¶1 | 提供关于中国早期手工艺和科技的宝贵信息 |
| 3 | `publication_place` | core | S1 §著作 | Beijing |
| 4 | `publication_year` | core | S1 §著作 | 2006 |
| 5 | `publisher` | core | S1 §著作 | China Intercontinental Press |
| 6 | `title_original` | core | S1 §著作 | Chinese Arts & Crafts: History, Techniqu… |

### 10. 硬币（型制）（`coin-undated`，ch02，6 条／core 6）

卡文件：`step3/build/units/works/coin-undated.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `date` | core | S1 §美索不达米亚 ¶19–20 | 公元前7世纪由吕底亚人制造标准重量的硬币；最早的硬币之一铸于公元前560年至公元… |
| 2 | `format_structure` | core | S1 §美索不达米亚 ¶19 | 标准重量；秉承苏美尔印章的外形 |
| 3 | `function_use` | core | S1 §美索不达米亚 ¶19 | 价值的象征，用于交换货物和服务；作为经济价值的符号系统，使财富与实际货物分离、以… |
| 4 | `instance_boundary` | core | S1 §美索不达米亚 ¶19–20 | 本卡是硬币型制，不是图2.04 吕底亚金币单件（另建卡） |
| 5 | `significance` | core | S1 §美索不达米亚 ¶19 | 货币作为符号系统在更广范围促进货物交换；钱币使用普及并最终成为希腊和罗马经济的一… |
| 6 | `title_original` | core | S1 §美索不达米亚 ¶19 | 硬币 |

### 11. 圆柱印章（型制）（`cylinder-seal-bce3400`，ch02，6 条／core 6）

卡文件：`step3/build/units/works/cylinder-seal-bce3400.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `date` | core | S1 §美索不达米亚 ¶18；图2.03 图注 | 大约公元前3400年以圆柱体形式重新设计；图2.03 样例为公元前2350—公元… |
| 2 | `format_structure` | core | S1 §美索不达米亚 ¶18 | 圆柱体；刻印人类与动物斗争的类似场景，在黏土版上模印产生相同浮雕 |
| 3 | `function_use` | core | S1 §美索不达米亚 ¶18 | 压印在广口瓶盖或房门上，证明财产属于拥有或控制刻印图像的个人 |
| 4 | `instance_boundary` | core | S1 §美索不达米亚 ¶18 | 本卡是圆柱印章型制，不是印章（另建卡）；图2.03 是其样例，并入本卡不另建单件 |
| 5 | `medium_material` | core | S1 §美索不达米亚 ¶18 | 硬岩 |
| 6 | `title_original` | core | S1 §美索不达米亚 ¶18 | 印模（圆柱体） |

### 12. 《家具简史》（Furniture: A Concise History）（`furniture-a-concise-history`，ch02，6 条／core 6）

卡文件：`step3/build/units/publications/furniture-a-concise-history.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `bibliographic_boundary` | core | S1 §著作 | 本卡是《家具简史》这一著作（参考文献） |
| 2 | `contents` | core | S1 §文献综述 ¶1 | 提供一些关于埃及家具的信息 |
| 3 | `publication_place` | core | S1 §著作 | New York and Toronto |
| 4 | `publication_year` | core | S1 §著作 | 1979 |
| 5 | `publisher` | core | S1 §著作 | Oxford University Press |
| 6 | `title_original` | core | S1 §著作 | Furniture: A Concise History |

### 13. 丰收者陶罐（the Harvester Vase）（`harvester-vase-bce1500`，ch02，6 条／core 6）

卡文件：`step3/build/units/works/harvester-vase-bce1500.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `date` | core | S1 §爱琴海文明 ¶2 | 约公元前1500年 |
| 2 | `format_structure` | core | S1 §爱琴海文明 ¶2 | 类似「古希腊角状杯」的蛋状容器 |
| 3 | `instance_boundary` | core | S1 §爱琴海文明 ¶2 | 本卡是丰收者陶罐这一礼器，不是卡马瑞斯陶罐（work 另建卡），不是米诺斯文明（… |
| 4 | `medium_material` | core | S1 §爱琴海文明 ¶2 | 滑石（装饰性石材） |
| 5 | `significance` | core | S1 §爱琴海文明 ¶2 | 表现雕刻师精湛技艺；描绘丰收等季节性大事件的喧闹游行场景 |
| 6 | `title_original` | core | S1 §爱琴海文明 ¶2 | 丰收者陶罐（the Harvester Vase） |

### 14. 迈锡尼匕首（型制）（`mycenaean-dagger-bce1500`，ch02，6 条／core 6）

卡文件：`step3/build/units/works/mycenaean-dagger-bce1500.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `date` | core | S1 §爱琴海文明 ¶4 | 公元前1500年左右，迈锡尼竖穴墓 |
| 2 | `format_structure` | core | S1 §爱琴海文明 ¶4 | 绘有人类和动物构成的复杂图案（猎人追踪狮群、猫科动物追逐野禽） |
| 3 | `instance_boundary` | core | S1 §爱琴海文明 ¶4 | 本卡是迈锡尼竖穴墓匕首这一器物，不是迈锡尼文明（term 另建卡） |
| 4 | `medium_material` | core | S1 §爱琴海文明 ¶4 | 金、银、铜等片状材料镶嵌 |
| 5 | `significance` | core | S1 §爱琴海文明 ¶4 | 图像代表与石器时代洞穴狩猎图像的显著分离，很可能来自狩猎本身发展的影响 |
| 6 | `title_original` | core | S1 §爱琴海文明 ¶4 | 匕首 |

### 15. 纸莎草纸（papyrus）（`papyrus`，ch02，6 条／core 6）

卡文件：`step3/build/units/materials/papyrus.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `applications` | core | S1 §埃及 ¶5 | 书写材料；发展出「书」这一保存信息的新事物 |
| 2 | `boundary_note` | core | S1 §埃及 ¶5 | 本卡是纸莎草纸这一材料，不是书（work 另建卡），不是埃及卷轴 |
| 3 | `composition` | core | S1 §埃及 ¶5 | 纸莎草植物编制成薄条带，浸湿晒干，胶状植物汁液黏合 |
| 4 | `material_name_original` | core | S1 §埃及 ¶5 | papyrus |
| 5 | `material_name_zh` | core | S1 §埃及 ¶5 | 纸莎草纸 |
| 6 | `properties` | core | S1 §埃及 ¶5 | 柔韧，用来代替苏美尔人笨重的泥板 |

### 16. 陶轮（型制）（`potters-wheel-undated`，ch02，6 条／core 6）

卡文件：`step3/build/units/works/potters-wheel-undated.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `date` | core | S1 §美索不达米亚 ¶5、¶2 | 奥贝德人可能是最早使用陶轮的人（源内未给具体年份，奥贝德文明约公元前5300–4… |
| 2 | `format_structure` | core | S1 §美索不达米亚 ¶5、¶9 | 慢轮：以手或脚慢慢转动；快轮：应用变速轮原理的圆形装置，上紧发条储存旋转动能 |
| 3 | `function_use` | core | S1 §美索不达米亚 ¶5 | 用泥条盘筑陶泥制壶时转动陶轮以成形 |
| 4 | `instance_boundary` | core | S1 §美索不达米亚 ¶5 | 本卡是陶轮型制，慢轮与快轮同属本卡；中国与欧洲东南部「也被认为可能是陶轮的起源地… |
| 5 | `significance` | core | S1 §美索不达米亚 ¶5、¶9 | 一些学者将其看作第一个机械装置，因为部件可在人力驱动下转动；从机械过程中产生能量… |
| 6 | `title_original` | core | S1 §美索不达米亚 ¶5 | 陶轮 |

### 17. 《古代世界的科技》（Technology in the Ancient World）（`technology-in-the-ancient-world`，ch02，6 条／core 6）

卡文件：`step3/build/units/publications/technology-in-the-ancient-world.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `bibliographic_boundary` | core | S1 §著作 | 本卡是《古代世界的科技》这一著作（参考文献），role source_docum… |
| 2 | `contents` | core | S1 §文献综述 ¶1 | 提供一些有用信息，重点放在之后的时期 |
| 3 | `publication_place` | core | S1 §著作 | New York |
| 4 | `publication_year` | core | S1 §著作 | 1970 |
| 5 | `publisher` | core | S1 §著作 | Barnes & Noble |
| 6 | `title_original` | core | S1 §著作 | Technology in the Ancient World |

### 18. 三排桨座战船（型制）（`trireme-undated`，ch02，6 条／core 6）

卡文件：`step3/build/units/works/trireme-undated.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `date` | core | S1 §腓尼基 ¶3 | 公元前6世纪结束前取代双排桨快艇 |
| 2 | `format_structure` | core | S1 §腓尼基 ¶3、¶5 | 三层桨手位；单层甲板错层设计；桨手坐皮垫、身体来回滑动 |
| 3 | `function_use` | core | S1 §腓尼基 ¶3、¶5 | 战船；结合船帆与桨手两种推进方式；轻便易操纵，用于岛屿海岬间短途航行 |
| 4 | `instance_boundary` | core | S1 §腓尼基 ¶3、¶5 | 本卡是三排桨座战船型制，不是双排桨快艇（work 另建卡），不是图2.05 雅典… |
| 5 | `significance` | core | S1 §腓尼基 ¶5 | 腓尼基船舶中最高效者，因其结合船帆与桨手进行整体系统构思 |
| 6 | `title_original` | core | S1 §腓尼基 ¶3 | 三排桨座战船 |

### 19. 轮车（型制）（`wheeled-vehicle-bce3500`，ch02，6 条／core 6）

卡文件：`step3/build/units/works/wheeled-vehicle-bce3500.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `date` | core | S1 §美索不达米亚 ¶21 | 公元前3500年出现 |
| 2 | `format_structure` | core | S1 §美索不达米亚 ¶21 | 轮子中间有可供车轴穿过的孔洞 |
| 3 | `function_use` | core | S1 §美索不达米亚 ¶21 | 满足城市生活与建筑规划带来的人力和材料运输需求；牛和马先后作为拉车牲畜 |
| 4 | `instance_boundary` | core | S1 §美索不达米亚 ¶21 | 本卡是轮车型制，不是双轮战车（另建卡），也不是带辐条的轮子（源内归入战车演变） |
| 5 | `medium_material` | core | S1 §美索不达米亚 ¶21 | 最初的轮子由木头制成 |
| 6 | `title_original` | core | S1 §美索不达米亚 ¶21 | 轮动车辆 |

### 20. 爱琴海文明（Aegean civilization）（`aegean-civilization`，ch02，6 条／core 5）

卡文件：`step3/build/units/terms/aegean-civilization.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §爱琴海文明 ¶1 | 本卡是爱琴海文明这一总称，不是基克拉迪/克里特/迈锡尼（另建卡） |
| 2 | `distinctions` | core | S1 §爱琴海文明 ¶1 | 由基克拉迪、克里特（米诺斯）、迈锡尼三支组成（各自另建卡） |
| 3 | `scope_note` | core | S1 §爱琴海文明 ¶1 | 包含基克拉迪群岛及其他岛屿、克里特岛和希腊大陆 |
| 4 | `term_zh` | core | S1 §爱琴海文明 ¶1 | 爱琴海文明 |
| 5 | `usage_history` | core | S1 §爱琴海文明 ¶5 | 到公元前1200年因政治经济不稳定开始衰落；公元前900年左右希腊再次崛起 |
| 6 | `time_range` | conditional | S1 §爱琴海文明 ¶1 | 公元前3000年到公元前1000年间 |

### 21. 图2.06 阿希雷姆石棺（`ch02-fig06-bce1000`，ch02，6 条／core 5）

卡文件：`step3/build/units/works/ch02-fig06-bce1000.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `date` | core | S1 图2.06 图注；§腓尼基 ¶8 | 公元前 10 世纪（图注）；正文称可追溯到公元前11世纪 |
| 2 | `instance_boundary` | core | S1 图2.06 图注；§腓尼基 ¶8 | 本卡是图2.06 所示阿希雷姆石棺，不是阿希雷姆（person 另建卡），不是腓… |
| 3 | `medium_material` | core | S1 图2.06 图注 | 石灰岩 |
| 4 | `significance` | core | S1 §腓尼基 ¶8 | 刻有现存最早的腓尼基字母，可追溯到公元前11世纪 |
| 5 | `title_original` | core | S1 图2.06 图注 | 比布鲁斯国王阿希雷姆石棺，石灰岩制，刻有腓尼基铭文 |
| 6 | `image_assets` | conditional | S1 图2.06 图注 | images/9accad821c2b139c25775fe0f4c8adcaf… |

### 22. 埃及家具（型制）（`egyptian-furniture-undated`，ch02，6 条／core 5）

卡文件：`step3/build/units/works/egyptian-furniture-undated.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `format_structure` | core | S1 §埃及 ¶9、¶13 | 椅子、桌子、床、储物箱、木质头靠；座椅一般较矮；桌子矮而少见；模拟人腿和动物足部… |
| 2 | `instance_boundary` | core | S1 §埃及 ¶9、¶12 | 本卡是埃及家具型制，不是图2.07 折叠椅单件（另建卡），不是王座（另建卡） |
| 3 | `medium_material` | core | S1 §埃及 ¶9 | 木质 |
| 4 | `significance` | core | S1 §埃及 ¶9、¶14 | 首先将家中陈设物制造转变成一种艺术形式；家具制造是重要行业 |
| 5 | `title_original` | core | S1 §埃及 ¶9 | 家具 |
| 6 | `production_context` | conditional | S1 §埃及 ¶14 | 皇室家具需木工、雕刻工、镀金工和画师；大众家具需熟练木工，雕刻师或画师被召唤添加… |

### 23. 玻璃壶（型制）（`glass-vessel-bce1500`，ch02，6 条／core 5）

卡文件：`step3/build/units/works/glass-vessel-bce1500.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `date` | core | S1 §埃及 ¶8 | 公元前1500年左右，新王朝时期开始时发现生产方法 |
| 2 | `function_use` | core | S1 §埃及 ¶8 | 含为富人客户制造的装香水小瓶子，有的作天马行空形状（如鱼形） |
| 3 | `instance_boundary` | core | S1 §埃及 ¶8 | 本卡是玻璃壶型制，不是玻璃（material 另建卡）；香水瓶一句带过、不另建卡 |
| 4 | `medium_material` | core | S1 §埃及 ¶8 | 玻璃 |
| 5 | `title_original` | core | S1 §埃及 ¶8 | 玻璃壶 |
| 6 | `production_context` | conditional | S1 §埃及 ¶8 | 制造被严格限制在雇用了专业玻璃工人的皇家工坊；仅埃及上层社会可委托 |

### 24. 腓尼基字母（Phoenician alphabet）（`phoenician-alphabet`，ch02，6 条／core 5）

卡文件：`step3/build/units/terms/phoenician-alphabet.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §腓尼基 ¶8 | 本卡是字母文字系统（term），不是阿希雷姆石棺（work 另建卡），不是楔形文… |
| 2 | `characteristics` | core | S1 §腓尼基 ¶8 | 经腓尼基商人传播至地中海，是该时期应用最广泛的文字系统 |
| 3 | `definition` | core | S1 §腓尼基 ¶8 | 腓尼基人在叙利亚北闪米特字母基础上发明的音标字母系统，被认为是首个字母文字系统 |
| 4 | `term_zh` | core | S1 §腓尼基 ¶8 | 腓尼基字母 |
| 5 | `usage_history` | core | S1 §腓尼基 ¶8 | 是多种字母文字系统直接或间接的源头；直接促进希腊和罗马字母，后形成阿拉伯、希伯来… |
| 6 | `time_range` | conditional | S1 §腓尼基 ¶8 | 现存最早样例可追溯到公元前11世纪 |

### 25. 《视觉艺术史》（The Visual Arts: A History）（`the-visual-arts-a-history`，ch02，6 条／core 5）

卡文件：`step3/build/units/publications/the-visual-arts-a-history.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `bibliographic_boundary` | core | S1 §著作 | 本卡是《视觉艺术史》这一著作（参考文献） |
| 2 | `publication_place` | core | S1 §著作 | Englewood Cliffs, NJ |
| 3 | `publication_year` | core | S1 §著作 | 1995 |
| 4 | `publisher` | core | S1 §著作 | Prentice-Hall |
| 5 | `title_original` | core | S1 §著作 | The Visual Arts: A History |
| 6 | `edition` | conditional | S1 §著作 | 4th ed. |

### 26. 奥贝德文明（Ubaid）（`ubaid`，ch02，6 条／core 5）

卡文件：`step3/build/units/terms/ubaid.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `characteristics` | core | S1 §美索不达米亚 ¶3 | 建立聚居社会；全年性稳定农业；纺织、皮革、金属制品、陶器等行业与广泛贸易网络；创… |
| 2 | `distinctions` | core | S1 §美索不达米亚 ¶9 | 与乌鲁克文化同属美索不达米亚文化序列；源内以是否引入制陶快轮区分两者物质文化 |
| 3 | `term_original` | core | S1 §美索不达米亚 ¶2 | Ubaid |
| 4 | `term_zh` | core | S1 §美索不达米亚 ¶2 | 奥贝德文明 |
| 5 | `usage_history` | core | S1 §美索不达米亚 ¶5、¶6、¶4 | 可能是最早使用陶轮的人；很可能发明了犁；彩陶需制陶与上釉两道工序，精于不同工序的… |
| 6 | `time_range` | conditional | S1 §美索不达米亚 ¶2 | 可追溯到约公元前5300年，延续到公元前4000年 |

### 27. 乌鲁克文化（Uruk）（`uruk`，ch02，6 条／core 5）

卡文件：`step3/build/units/terms/uruk.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `characteristics` | core | S1 §美索不达米亚 ¶7 | 与早期苏美尔文明重叠；贸易增长、阶层分明的城市出现；确立苏美尔城市与政治模式 |
| 2 | `distinctions` | core | S1 §美索不达米亚 ¶9 | 与奥贝德文明以是否引入制陶快轮相区分；快轮从机械过程产生能量，是「机器」与「工具… |
| 3 | `term_original` | core | S1 §美索不达米亚 ¶7 | Uruk |
| 4 | `term_zh` | core | S1 §美索不达米亚 ¶7 | 乌鲁克文化 |
| 5 | `usage_history` | core | S1 §美索不达米亚 ¶9–10 | 引入应用变速轮原理的制陶快轮；产量增加使陶瓷装饰简化，产物为斜缘未加工碗，用途未… |
| 6 | `time_range` | conditional | S1 §美索不达米亚 ¶7 | 约从公元前4000年延续至公元前3100年 |

### 28. 《非洲简史》（A Short History of Africa）（`a-short-history-of-africa`，ch02，5 条／core 5）

卡文件：`step3/build/units/publications/a-short-history-of-africa.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `bibliographic_boundary` | core | S1 §著作 | 本卡是《非洲简史》这一著作（参考文献） |
| 2 | `publication_place` | core | S1 §著作 | Baltimore |
| 3 | `publication_year` | core | S1 §著作 | 1962 |
| 4 | `publisher` | core | S1 §著作 | Penguin Books (Penguin African Library) |
| 5 | `title_original` | core | S1 §著作 | A Short History of Africa |

### 29. 《死亡之书》（Book of the Dead）（`book-of-the-dead-undated`，ch02，5 条／core 5）

卡文件：`step3/build/units/works/book-of-the-dead-undated.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `format_structure` | core | S1 §埃及 ¶6 | 埃及卷轴；象形文字文本配有限有色颜料的图片 |
| 2 | `function_use` | core | S1 §埃及 ¶6 | 放置于死者陵墓，帮助死者在来世渡过难关的咒语 |
| 3 | `instance_boundary` | core | S1 §埃及 ¶6 | 本卡是《死亡之书》这一卷轴，不是埃及卷轴型制（并入书卡），不是象形文字（term… |
| 4 | `significance` | core | S1 §埃及 ¶6 | 最著名的埃及卷轴；文本与图片组合，图像补充抽象象形文字符号 |
| 5 | `title_original` | core | S1 §埃及 ¶6 | 《死亡之书》（Book of the Dead） |

### 30. 书（型制）（`book-undated`，ch02，5 条／core 5）

卡文件：`step3/build/units/works/book-undated.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `format_structure` | core | S1 §埃及 ¶5 | 过渡形式是埃及卷轴 |
| 2 | `function_use` | core | S1 §埃及 ¶5 | 保存信息 |
| 3 | `instance_boundary` | core | S1 §埃及 ¶5 | 本卡是「书」这一型制，不是纸莎草纸（material 另建卡），不是某一部具体的… |
| 4 | `medium_material` | core | S1 §埃及 ¶5 | 纸莎草纸 |
| 5 | `title_original` | core | S1 §埃及 ¶5 | 书 |

### 31. 二轮战车（型制）（`chariot-undated`，ch02，5 条／core 5）

卡文件：`step3/build/units/works/chariot-undated.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `date` | core | S1 §美索不达米亚 ¶21 | 公元前2000年后由苏美尔人创造更轻便的两轮推车，后发展为军用二轮战车 |
| 2 | `format_structure` | core | S1 §美索不达米亚 ¶21 | 引进带辐条的轮子；车前端弯曲以防御敌人投石 |
| 3 | `function_use` | core | S1 §美索不达米亚 ¶21–22 | 军事作战；赫梯人在卡迭石之战部署5000到6000辆，亚述人为士兵装备战车 |
| 4 | `instance_boundary` | core | S1 §美索不达米亚 ¶21–22 | 本卡是二轮战车型制，不是轮车（另建卡），不是卡迭石之战（event 另建卡） |
| 5 | `title_original` | core | S1 §美索不达米亚 ¶21 | 二轮战车 |

### 32. 卡马瑞斯陶罐（Kamares Ware）（`kamares-ware-bce2000`，ch02，5 条／core 5）

卡文件：`step3/build/units/works/kamares-ware-bce2000.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `date` | core | S1 §爱琴海文明 ¶2 | 早在公元前2000年 |
| 2 | `format_structure` | core | S1 §爱琴海文明 ¶2 | 用色丰富、抽象大胆的设计形式；陶瓶形式最可能来源于植物和动物 |
| 3 | `instance_boundary` | core | S1 §爱琴海文明 ¶2 | 本卡是卡马瑞斯陶罐这一陶瓷形制，不是丰收者陶罐（work 另建卡） |
| 4 | `significance` | core | S1 §爱琴海文明 ¶2 | 克里特人闻名的新型陶瓷 |
| 5 | `title_original` | core | S1 §爱琴海文明 ¶2 | 卡马瑞斯陶罐（Kamares Ware） |

### 33. 大篆（large seal script）（`large-seal-script`，ch02，5 条／core 5）

卡文件：`step3/build/units/terms/large-seal-script.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §中国 ¶17 | 本卡是大篆这一文字，不是小篆（term 另建卡），不是古文（term 另建卡） |
| 2 | `characteristics` | core | S1 §中国 ¶17 | 由曲线和直线组成；后来成为多种书法字体的基础 |
| 3 | `definition` | core | S1 §中国 ¶17 | 周代主要的书写文字（也叫篆文、大印章体文字） |
| 4 | `term_zh` | core | S1 §中国 ¶17 | 大篆 |
| 5 | `usage_history` | core | S1 §中国 ¶17 | 之后作为书写文字被遗弃，但长期用于中文印章的印刻文字 |

### 34. 范铸法（piece-mold casting）（`piece-mold-casting`，ch02，5 条／core 5）

卡文件：`step3/build/units/procedures/piece-mold-casting.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `action_name` | core | S1 §中国 ¶6 | 范铸法 |
| 2 | `boundary_note` | core | S1 §中国 ¶6 | 本卡是范铸法这一工艺，不是二里头文化（term 另建卡），不是青铜（materi… |
| 3 | `historical_context` | core | S1 §中国 ¶6 | 商朝最先应用；二里头工匠极可能沿用 |
| 4 | `process_steps` | core | S1 §中国 ¶6 | 制模→母模阴干→软黏土按压母模成陶范→剥离中心陶范表皮→倒入熔化青铜→预铸部件安… |
| 5 | `purpose` | core | S1 §中国 ¶6 | 铸造青铜器 |

### 35. 苏美尔（`sumer`，ch02，5 条／core 5）

卡文件：`step3/build/units/terms/sumer.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `characteristics` | core | S1 §美索不达米亚 ¶7 | 由大约 12 个城邦组成，每个城邦都有各自的神庙，用以供奉城邦的保护神、祭司和国… |
| 2 | `definition` | core | S1 §美索不达米亚 ¶2 | 美索不达米亚南部的早期文明，是首个出现文字的早期文明地 |
| 3 | `distinctions` | core | S1 §美索不达米亚 ¶2、¶7 | 与奥贝德文明、乌鲁克文化同属美索不达米亚早期文化序列，源内未给苏美尔本身的统一起… |
| 4 | `scope_note` | core | S1 §美索不达米亚 ¶11、¶21 | 楔形文字可追溯到公元前3000年前，是苏美尔最重要的发明；印章、轮车、双轮战车等… |
| 5 | `term_zh` | core | S1 §美索不达米亚 ¶2 | 苏美尔 |

### 36. 图坦卡蒙王座（`tutankhamen-throne-undated`，ch02，5 条／core 5）

卡文件：`step3/build/units/works/tutankhamen-throne-undated.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `format_structure` | core | S1 §埃及 ¶11 | 椅靠背浮雕法老与王后；扶手镂空眼镜蛇神；前端狮头狮腿熊爪 |
| 2 | `instance_boundary` | core | S1 §埃及 ¶11 | 本卡是图坦卡蒙王座这一单件，不是图坦卡蒙（person 另建卡），不是埃及家具型… |
| 3 | `medium_material` | core | S1 §埃及 ¶11 | 木质 |
| 4 | `significance` | core | S1 §埃及 ¶11 | 精致装饰兼具叙事性与象征性，暗示其作为国王身份标志、超越普通人的重要性；象征含义… |
| 5 | `title_original` | core | S1 §埃及 ¶11 | 木质王座 |

### 37. 图2.01 奥贝德碗（`ch02-fig01-bce4500`，ch02，5 条／core 4）

卡文件：`step3/build/units/works/ch02-fig01-bce4500.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `date` | core | S1 图2.01 图注 | 公元前 4500 年 |
| 2 | `instance_boundary` | core | S1 图2.01 图注 | 本卡是图2.01 所示一件奥贝德碗，不是奥贝德文明（term 另建卡），不是彩陶… |
| 3 | `medium_material` | core | S1 §美索不达米亚 ¶3 | 彩陶（奥贝德时期工匠创造） |
| 4 | `title_original` | core | S1 图2.01 图注 | 奥贝德碗，出自《Tell Abr》，叙利亚 |
| 5 | `image_assets` | conditional | S1 图2.01 图注 | images/82850cd2f9834335d66e75dfb6eadeecd… |

### 38. 图2.04 吕底亚金币（`ch02-fig04-bce0560`，ch02，5 条／core 4）

卡文件：`step3/build/units/works/ch02-fig04-bce0560.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `date` | core | S1 图2.04 图注 | 公元前560—公元前546年 |
| 2 | `format_structure` | core | S1 §美索不达米亚 ¶20 | 描绘一头牛和一头狮子面对面的情景 |
| 3 | `instance_boundary` | core | S1 图2.04 图注 | 本卡是图2.04 所示一枚金币，不是硬币型制（work 另建卡），不是克利萨斯王… |
| 4 | `title_original` | core | S1 图2.04 图注 | 吕底亚金币 |
| 5 | `image_assets` | conditional | S1 图2.04 图注 | images/7f87849186b2c7423c9dd7146bfa18721… |

### 39. 克利萨斯王（Croesus）（`croesus`，ch02，5 条／core 4）

卡文件：`step3/build/units/persons/croesus.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `active_period` | core | S1 §美索不达米亚 ¶20 | 公元前560年至公元前546年统治时期 |
| 2 | `boundary_note` | core | S1 §美索不达米亚 ¶20 | 本卡是克利萨斯王本人，不是吕底亚（place 另建卡），不是吕底亚金币（work… |
| 3 | `major_contributions` | core | S1 §美索不达米亚 ¶20 | 其统治时期铸造最早的硬币之一，描绘牛与狮面对面；狮子可能代表他自己 |
| 4 | `occupation` | core | S1 §美索不达米亚 ¶20 | 吕底亚国王 |
| 5 | `name_original` | conditional | S1 §美索不达米亚 ¶20 | Croesus |

### 40. 世俗体（demotic）（`demotic`，ch02，5 条／core 4）

卡文件：`step3/build/units/terms/demotic.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §埃及 ¶5 | 本卡是世俗体这一书写形式，不是祭祀体（term 另建卡） |
| 2 | `definition` | core | S1 §埃及 ¶5 | 祭祀体之后更受欢迎、更容易驾驭的书写形式 |
| 3 | `term_original` | core | S1 §埃及 ¶5 | demotic |
| 4 | `term_zh` | core | S1 §埃及 ¶5 | 世俗体 |
| 5 | `etymology` | conditional | S1 §埃及 ¶5 | 「Demotic」来源于希腊词语「demos」，含义「平民」 |

### 41. 《二里头和中国文明的形成：新的范例》（Erlitou and the Formation of Chinese Civilization: Toward a New Paradigm）（`erlitou-formation-chinese-civilization`，ch02，5 条／core 4）

卡文件：`step3/build/units/publications/erlitou-formation-chinese-civilization.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `bibliographic_boundary` | core | S1 §论文 | 本卡是莎拉·艾伦的论文（参考文献） |
| 2 | `contents` | core | S1 §文献综述 ¶1 | 帮助理清中国历史的多种理论 |
| 3 | `publication_year` | core | S1 §论文 | 2007 |
| 4 | `title_original` | core | S1 §论文 | Erlitou and the Formation of Chinese Civ… |
| 5 | `volume_issue` | conditional | S1 §论文 | Journal of Asian Studies 66, no. 2 |

### 42. 印度河流域文明（Indus Valley civilization）（`indus-valley-civilization`，ch02，5 条／core 4）

卡文件：`step3/build/units/terms/indus-valley-civilization.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §印度河流域文明 ¶1 | 本卡是印度河流域文明，不是哈拉帕文化（term 另建卡），不是摩亨佐达罗等城市（… |
| 2 | `definition` | core | S1 §印度河流域文明 ¶1 | 东南亚最早期的文明，继美索不达米亚和埃及后的第三大早期文明 |
| 3 | `term_zh` | core | S1 §印度河流域文明 ¶1 | 印度河流域文明 |
| 4 | `usage_history` | core | S1 §印度河流域文明 ¶6 | 延续约1200年；衰落原因普遍认为是环境变化 |
| 5 | `time_range` | conditional | S1 §印度河流域文明 ¶1 | 公元前2700到公元前1500年 |

### 43. 《他们是否发明了它？撒哈拉以南的非洲地区的铁》（Did They or Didn't They Invent It? Iron in Sub-Saharan Africa）（`iron-in-sub-saharan-africa`，ch02，5 条／core 4）

卡文件：`step3/build/units/publications/iron-in-sub-saharan-africa.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `bibliographic_boundary` | core | S1 §论文 | 本卡是斯坦利·艾尔彭的论文（参考文献） |
| 2 | `contents` | core | S1 §文献综述 ¶1 | 展示关于非洲冶铁起源的各种争论 |
| 3 | `publication_year` | core | S1 §论文 | 2005 |
| 4 | `title_original` | core | S1 §论文 | Did They or Didn't They Invent It? Iron … |
| 5 | `volume_issue` | conditional | S1 §论文 | History in Africa 32 |

### 44. 线形文字B（Linear B）（`linear-b`，ch02，5 条／core 4）

卡文件：`step3/build/units/terms/linear-b.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §爱琴海文明 ¶5 | 本卡是线形文字B，不是线形文字A（term 另建卡） |
| 2 | `characteristics` | core | S1 §爱琴海文明 ¶5 | 克诺索斯附近发现其泥板，后在希腊大陆陆续发现 |
| 3 | `definition` | core | S1 §爱琴海文明 ¶5 | 线形文字A的后来版本 |
| 4 | `term_zh` | core | S1 §爱琴海文明 ¶5 | 线形文字B |
| 5 | `time_range` | conditional | S1 §爱琴海文明 ¶5 | 约公元前1450年左右出现 |

### 45. 龙山文化（Longshan culture）（`longshan-culture`，ch02，5 条／core 4）

卡文件：`step3/build/units/terms/longshan-culture.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §中国 ¶3–4 | 本卡是龙山文化，不是大汶口文化（term 另建卡），不是夏朝（term 另建卡） |
| 2 | `characteristics` | core | S1 §中国 ¶3 | 城市附夯实土墙和护城河；高水平陶匠、磨光薄壁黑陶；饲养驯化桑蚕生产丝绸 |
| 3 | `distinctions` | core | S1 §中国 ¶4 | 黄河流域最晚的新石器时代文化；与夏朝年代有所重叠 |
| 4 | `term_zh` | core | S1 §中国 ¶3 | 龙山文化 |
| 5 | `time_range` | conditional | S1 §中国 ¶3 | 公元前3000—公元前1900年 |

### 46. 奥尔梅克（Olmec）（`olmec`，ch02，5 条／core 4）

卡文件：`step3/build/units/terms/olmec.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §其他早期文化 ¶2 | 本卡是奥尔梅克这一文化，不是萨巴特克文字（源内仅作比较） |
| 2 | `characteristics` | core | S1 §其他早期文化 ¶2 | 生产玉、黑曜石、磁铁矿奢侈手工艺品；可能是西半球首个发明文字系统的人种；可能是长… |
| 3 | `term_original` | core | S1 §其他早期文化 ¶2 | Olmec |
| 4 | `term_zh` | core | S1 §其他早期文化 ¶2 | 奥尔梅克 |
| 5 | `time_range` | conditional | S1 §其他早期文化 ¶2 | 起源于约公元前1400年 |

### 47. 甲骨文（oracle bone script）（`oracle-bone-script`，ch02，5 条／core 4）

卡文件：`step3/build/units/terms/oracle-bone-script.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §中国 ¶16 | 本卡是甲骨文这一文字，不是图2.11 甲骨实物（work 另建卡），不是金文（t… |
| 2 | `definition` | core | S1 §中国 ¶16 | 刻在兽骨和龟甲上、用于占卜的文辞（骨头和龟甲上的文字） |
| 3 | `term_zh` | core | S1 §中国 ¶16 | 甲骨文 |
| 4 | `usage_history` | core | S1 §中国 ¶16 | 将甲骨灸热至裂纹，祭司据裂纹用青铜针刻卜辞；卜辞是极具价值的历史文献（如商朝完整… |
| 5 | `time_range` | conditional | S1 §中国 ¶16 | 起源于大约公元前1200年 |

### 48. 商朝（Shang dynasty）（`shang-dynasty`，ch02，5 条／core 4）

卡文件：`step3/build/units/terms/shang-dynasty.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §中国 ¶4、¶8 | 本卡是商朝这一朝代，不是夏朝（term 另建卡），不是鼎（work 另建卡），不… |
| 2 | `characteristics` | core | S1 §中国 ¶8 | 制造各式青铜器是核心活动；宫殿与皇家陵墓；大量玉象牙漆器金银青铜陪葬；殷人信仰祖… |
| 3 | `distinctions` | core | S1 §中国 ¶4 | 莎拉·艾兰认为是考古发现能证实存在的第一个朝代（区别于有争议的夏朝） |
| 4 | `term_zh` | core | S1 §中国 ¶4 | 商朝 |
| 5 | `time_range` | conditional | S1 §中国 ¶4 | 公元前1600到公元前1046年 |

### 49. 小篆（small seal script）（`small-seal-script`，ch02，5 条／core 4）

卡文件：`step3/build/units/terms/small-seal-script.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §中国汉字 ¶1 | 本卡是小篆这一文字，不是大篆（term 另建卡），不是楷书（term 另建卡） |
| 2 | `characteristics` | core | S1 §中国汉字 ¶1 | 比之前的字体更为抽象 |
| 3 | `definition` | core | S1 §中国汉字 ¶1 | 秦始皇统一文字后的文字阶段 |
| 4 | `term_zh` | core | S1 §中国汉字 ¶1 | 小篆 |
| 5 | `time_range` | conditional | S1 §中国汉字 ¶1 | 公元前2世纪秦始皇统一文字 |

### 50. 图坦卡蒙（Tutankhamen）（`tutankhamen`，ch02，5 条／core 4）

卡文件：`step3/build/units/persons/tutankhamen.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `active_period` | core | S1 §埃及 ¶11 | 新王朝，统治时期公元前1333至公元前1323年 |
| 2 | `boundary_note` | core | S1 §埃及 ¶11–12 | 本卡是图坦卡蒙本人，不是其王座（work 另建卡），不是图2.07 折叠椅（wo… |
| 3 | `major_contributions` | core | S1 §埃及 ¶11 | 其陵墓于1922年发现，满是家具与其他物品，含木质王座 |
| 4 | `occupation` | core | S1 §埃及 ¶11 | 法老 |
| 5 | `name_original` | conditional | S1 §埃及 ¶11 | Tutankhamen |

### 51. 夏朝（Xia dynasty）（`xia-dynasty`，ch02，5 条／core 4）

卡文件：`step3/build/units/terms/xia-dynasty.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §中国 ¶4 | 本卡是夏朝这一朝代，不是商朝（term 另建卡），不是龙山文化（term 另建卡… |
| 2 | `characteristics` | core | S1 §中国 ¶4 | 中国第一个朝代（传统年代学与夏商周年表工程）；存在有很大争议 |
| 3 | `distinctions` | core | S1 §中国 ¶4 | 莎拉·艾兰认为商朝才是考古发现能证实存在的第一个朝代 |
| 4 | `term_zh` | core | S1 §中国 ¶4 | 夏朝 |
| 5 | `time_range` | conditional | S1 §中国 ¶4 | 公元前2070至公元前1600年 |

### 52. 双排桨快艇（型制）（`bireme-undated`，ch02，4 条／core 4）

卡文件：`step3/build/units/works/bireme-undated.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `format_structure` | core | S1 §腓尼基 ¶2–3 | 每边 15 到 25 个桨手；船首配锋利金属尖钉；配有桅杆和船帆 |
| 2 | `function_use` | core | S1 §腓尼基 ¶2–3 | 战船；有限空间内把桨手数量增加为二倍以增航速；无风时命桨手划船 |
| 3 | `instance_boundary` | core | S1 §腓尼基 ¶2–3 | 本卡是双排桨快艇型制，不是三排桨座战船（work 另建卡），不是腓尼基人（gro… |
| 4 | `title_original` | core | S1 §腓尼基 ¶2 | 双排桨快艇 |

### 53. 金文（bronze script）（`bronze-script`，ch02，4 条／core 4）

卡文件：`step3/build/units/terms/bronze-script.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §中国 ¶16 | 本卡是金文这一文字，不是甲骨文（term 另建卡） |
| 2 | `definition` | core | S1 §中国 ¶16 | 雕镌在鼎等青铜器上的文字（青铜器上的文字） |
| 3 | `term_zh` | core | S1 §中国 ¶16 | 金文 |
| 4 | `usage_history` | core | S1 §中国 ¶16 | 还出现在钱币和印章上 |

### 54. 城邦（`city-state`，ch02，4 条／core 4）

卡文件：`step3/build/units/terms/city-state.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `characteristics` | core | S1 §美索不达米亚 ¶7、¶21 | 因运河和边界地区贸易增长，阶层分化的城市兴起而形成城邦；城邦聚合伴随建筑规划 |
| 2 | `definition` | core | S1 §美索不达米亚 ¶7 | 苏美尔文明由大约 12 个城邦组成；每个城邦各有神庙，用以供奉城邦的保护神、祭司… |
| 3 | `distinctions` | core | S1 §美索不达米亚 ¶7 | 是苏美尔文明的组织形式，与埃及「没有城邦体制」形成对照 |
| 4 | `term_zh` | core | S1 §美索不达米亚 ¶7 | 城邦 |

### 55. 鼎（型制）（`ding-undated`，ch02，4 条／core 4）

卡文件：`step3/build/units/works/ding-undated.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `format_structure` | core | S1 §中国 ¶9 | 立鼎：圆腹三足、三足三角分布；方鼎：方腹四足、鼎口两耳；表面饰人物肖像、抽象纹饰… |
| 2 | `function_use` | core | S1 §中国 ¶9 | 极有可能具备一些礼器功能 |
| 3 | `instance_boundary` | core | S1 §中国 ¶9 | 本卡是鼎这一型制，不是图2.10 青铜方鼎单件（另建卡），不是簋（work 另建… |
| 4 | `title_original` | core | S1 §中国 ¶9 | 鼎 |

### 56. 埃及（Egypt）（`egypt`，ch02，4 条／core 4）

卡文件：`step3/build/units/places/egypt.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `administrative_context` | core | S1 §埃及 ¶1 | 北非尼罗河流域 |
| 2 | `boundary_note` | core | S1 §埃及 ¶1 | 本卡是埃及这一地区/文明，不是埃及王朝分期（term 另建卡），不是象形文字、纸… |
| 3 | `modern_name` | core | S1 §埃及 ¶1 | 埃及，位于北非尼罗河流域 |
| 4 | `period_role` | core | S1 §埃及 ¶1–2 | 公元前3100年左右发源；城市为精英型仪礼中心、无城邦体制；经济由国家控制、统治… |

### 57. 簋（型制）（`gui-undated`，ch02，4 条／core 4）

卡文件：`step3/build/units/works/gui-undated.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `format_structure` | core | S1 §中国 ¶11 | 由碗和圆盘组成的盛食器，每个带三足，两个相叠能形成球体 |
| 2 | `function_use` | core | S1 §中国 ¶11 | 盛食器 |
| 3 | `instance_boundary` | core | S1 §中国 ¶11 | 本卡是簋这一型制，不是鼎（work 另建卡） |
| 4 | `title_original` | core | S1 §中国 ¶11 | 簋 |

### 58. 哈拉帕文化（Harappan culture）（`harappan-culture`，ch02，4 条／core 4）

卡文件：`step3/build/units/terms/harappan-culture.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §印度河流域文明 ¶2 | 本卡是哈拉帕文化，不是印度河流域文明（term 另建卡），不是哈拉帕城市（pla… |
| 2 | `characteristics` | core | S1 §印度河流域文明 ¶2 | 随后沿印度河下游发展出更发达的城市（哈拉帕、摩亨佐达罗、昌胡达罗） |
| 3 | `definition` | core | S1 §印度河流域文明 ¶2 | 许多工具和陶器来源的早期文化 |
| 4 | `term_zh` | core | S1 §印度河流域文明 ¶2 | 哈拉帕文化 |

### 59. 祭祀体（hieratic）（`hieratic`，ch02，4 条／core 4）

卡文件：`step3/build/units/terms/hieratic.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §埃及 ¶5 | 本卡是祭祀体这一书写形式，不是世俗体（term 另建卡），不是埃及象形文字（te… |
| 2 | `definition` | core | S1 §埃及 ¶5 | 记录员在埃及卷轴上使用的流线型象形文字 |
| 3 | `term_original` | core | S1 §埃及 ¶5 | hieratic |
| 4 | `term_zh` | core | S1 §埃及 ¶5 | 祭祀体 |

### 60. 铁（Iron）（`iron`，ch02，4 条／core 4）

卡文件：`step3/build/units/materials/iron.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `applications` | core | S1 §美索不达米亚 ¶22 | 制作武器：赫梯人可能第一个用铁制武器，亚述人最有效用于军事（武器、战车、盔甲） |
| 2 | `boundary_note` | core | S1 §美索不达米亚 ¶22 | 本卡是铁这一材料，不是铁匠（通用角色，按裁定不建卡），不是青铜（material… |
| 3 | `material_name_zh` | core | S1 §美索不达米亚 ¶22 | 铁 |
| 4 | `properties` | core | S1 §美索不达米亚 ¶22 | 硬金属；需先加热软化再打造形状，冷却后硬度提升 |

### 61. 漆器（型制）（`lacquerware-undated`，ch02，4 条／core 4）

卡文件：`step3/build/units/works/lacquerware-undated.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `date` | core | S1 §中国 ¶5 | 最早的漆碗可追溯至公元前5000至公元前4500年间的某一时间 |
| 2 | `instance_boundary` | core | S1 §中国 ¶5 | 本卡是漆器这一型制，不是二里头文化（term 另建卡），不是某一具体漆器单件 |
| 3 | `significance` | core | S1 §中国 ¶5、¶12 | 发源于中国的器物；制造传统起源于新石器时代晚期、发展于商朝、周朝延续 |
| 4 | `title_original` | core | S1 §中国 ¶5 | 漆器 |

### 62. 吕底亚（Lydia）（`lydia`，ch02，4 条／core 4）

卡文件：`step3/build/units/places/lydia.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `administrative_context` | core | S1 §美索不达米亚 ¶19 | 安纳托利亚西部 |
| 2 | `boundary_note` | core | S1 §美索不达米亚 ¶19–20 | 本卡是地区，不是吕底亚人（按裁定并入本卡），不是克利萨斯王（person 另建卡… |
| 3 | `modern_name` | core | S1 §美索不达米亚 ¶19 | 吕底亚，位于安纳托利亚西部 |
| 4 | `period_role` | core | S1 §美索不达米亚 ¶19–20 | 公元前7世纪吕底亚人制造标准重量的硬币；吕底亚国王克利萨斯王统治时期（公元前56… |

### 63. 摩亨佐达罗（Mohenjo-Daro）（`mohenjo-daro`，ch02，4 条／core 4）

卡文件：`step3/build/units/places/mohenjo-daro.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §印度河流域文明 ¶2 | 本卡是摩亨佐达罗这一城市，不是哈拉帕文化（term 另建卡），不是印度河流域印模… |
| 2 | `modern_name` | core | S1 §印度河流域文明 ¶2 | 摩亨佐达罗，印度河下游的城市 |
| 3 | `period_role` | core | S1 §印度河流域文明 ¶2 | 布局基于街道路网，确定大量公共建筑、设施、住宅与大型市场；因先进工程设计和城市规… |
| 4 | `relation_to_design` | core | S1 §印度河流域文明 ¶2 | 街道路网、公共建筑与市场布局体现先进的工程设计与城市规划 |

### 64. 腓尼基（Phoenicia）（`phoenicia`，ch02，4 条／core 4）

卡文件：`step3/build/units/places/phoenicia.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `administrative_context` | core | S1 §腓尼基 ¶1 | 西部地区，今黎巴嫩及叙利亚和以色列部分地区 |
| 2 | `boundary_note` | core | S1 §腓尼基 ¶1 | 本卡是地区，不是腓尼基人（group 另建卡），不是比布鲁斯等城市（place … |
| 3 | `modern_name` | core | S1 §腓尼基 ¶1 | 腓尼基，即如今的黎巴嫩以及叙利亚和以色列部分地区 |
| 4 | `period_role` | core | S1 §腓尼基 ¶1 | 腓尼基人的占领地；主要城市有比布鲁斯、西顿、泰尔及北非殖民地等 |

### 65. 楷书（regular script）（`regular-script`，ch02，4 条／core 4）

卡文件：`step3/build/units/terms/regular-script.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §中国汉字 ¶1 | 本卡是楷书这一文字，不是小篆（term 另建卡） |
| 2 | `characteristics` | core | S1 §中国汉字 ¶1 | 使用近2000年；比先前更流畅；赋予书法家更大灵活性发展个人风格 |
| 3 | `definition` | core | S1 §中国汉字 ¶1 | 汉字字体的最后一阶段（真书/楷书，「规范」体） |
| 4 | `term_zh` | core | S1 §中国汉字 ¶1 | 楷书 |

### 66. 斯堪的纳维亚（Scandinavia）（`scandinavia`，ch02，4 条／core 4）

卡文件：`step3/build/units/places/scandinavia.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §其他早期文化 ¶7 | 本卡是斯堪的纳维亚这一地区，不是瓮棺文化（term 另建卡） |
| 2 | `modern_name` | core | S1 §其他早期文化 ¶7 | 斯堪的纳维亚，北欧 |
| 3 | `period_role` | core | S1 §其他早期文化 ¶7 | 无铜锡资源、须进口金属（约公元前1800—500年广泛应用）；手工艺工匠发展丰富… |
| 4 | `relation_to_design` | core | S1 §其他早期文化 ¶7 | 装饰语汇灵感来自外部（如欧洲中部剑）；青铜器按性别区分使用与流通 |

### 67. 皂石（soapstone）（`soapstone`，ch02，4 条／core 4）

卡文件：`step3/build/units/materials/soapstone.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `applications` | core | S1 §印度河流域文明 ¶3 | 雕刻印度河流域小型印模 |
| 2 | `boundary_note` | core | S1 §印度河流域文明 ¶3 | 本卡是皂石这一材料，不是印度河流域印模（work 另建卡） |
| 3 | `material_name_zh` | core | S1 §印度河流域文明 ¶3 | 皂石（块滑石） |
| 4 | `properties` | core | S1 §印度河流域文明 ¶3 | 硬质岩石 |

### 68. 饕餮（taotie）（`taotie`，ch02，4 条／core 4）

卡文件：`step3/build/units/terms/taotie.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §中国 ¶9 | 本卡是饕餮这一纹饰术语，不是鼎（work 另建卡） |
| 2 | `definition` | core | S1 §中国 ¶9 | 可能是描述商朝时期兽面形象的词 |
| 3 | `distinctions` | core | S1 §中国 ¶9 | 也可能是在较晚年代才被设计出来的（两说并存） |
| 4 | `term_zh` | core | S1 §中国 ¶9 | 饕餮 |

### 69. 叙利亚紫（Tyrian purple）（`tyrian-purple`，ch02，4 条／core 4）

卡文件：`step3/build/units/materials/tyrian-purple.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `applications` | core | S1 §腓尼基 ¶1 | 用于紫色印染布匹，是腓尼基人的出口产品 |
| 2 | `boundary_note` | core | S1 §腓尼基 ¶1 | 本卡是染料这一材料，不是腓尼基人（group 另建卡），也不是印染布匹成品 |
| 3 | `composition` | core | S1 §腓尼基 ¶1 | 从海螺中提取的独有染料 |
| 4 | `material_name_zh` | core | S1 §腓尼基 ¶1 | 叙利亚紫 |

### 70. 克里特（米诺斯）文明（Crete / Minoan）（`minoan-civilization`，ch02，5 条／core 3）

卡文件：`step3/build/units/terms/minoan-civilization.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §爱琴海文明 ¶1 | 本卡是克里特（米诺斯）文明，不是克诺索斯（place 另建卡），不是弥诺斯王（源… |
| 2 | `characteristics` | core | S1 §爱琴海文明 ¶1 | 得名于弥诺斯王，宫殿位于克诺索斯 |
| 3 | `term_zh` | core | S1 §爱琴海文明 ¶1 | 克里特（米诺斯）文明 |
| 4 | `time_range` | conditional | S1 §爱琴海文明 ¶1 | 公元前3000年至公元前1400年 |
| 5 | `translation_note` | conditional | S1 §爱琴海文明 ¶1 | 源内作「克里特（Crete）文明」，得名于弥诺斯王（King Minos）；na… |

### 71. 腓尼基人（Phoenicians）（`phoenicians`，ch02，5 条／core 3）

卡文件：`step3/build/units/groups/phoenicians.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §腓尼基 ¶1 | 本卡是腓尼基人族群，不是腓尼基地区（place 另建卡），不是腓尼基字母（ter… |
| 2 | `group_name_zh` | core | S1 §腓尼基 ¶1 | 腓尼基人 |
| 3 | `membership_rule` | core | S1 §腓尼基 ¶1 | 定居于新月沃地、占领西部地区（今黎巴嫩及叙利亚和以色列部分地区） |
| 4 | `period_active` | conditional | S1 §腓尼基 ¶1 | 公元前1550年左右开始活跃；文化高峰公元前1200年到公元前800年 |
| 5 | `representation` | optional | S1 §腓尼基 ¶1–2、¶8 | 作为船员、贸易商和殖民者为人熟知；擅长造船，发明多种船舶；发明首个字母文字系统的… |

### 72. 阿希雷姆（Ahiram）（`ahiram`，ch02，4 条／core 3）

卡文件：`step3/build/units/persons/ahiram.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §腓尼基 ¶8 | 本卡是阿希雷姆本人，不是阿希雷姆石棺（work 另建卡），不是比布鲁斯（plac… |
| 2 | `major_contributions` | core | S1 §腓尼基 ¶8 | 其石棺刻有现存最早的腓尼基字母，可追溯到公元前11世纪 |
| 3 | `occupation` | core | S1 §腓尼基 ¶8 | 比布鲁斯国王 |
| 4 | `name_original` | conditional | S1 §腓尼基 ¶8 | Ahiram |

### 73. 卡迭石之战（Battle of Kadesh）（`battle-of-kadesh-bce1274`，ch02，4 条／core 3）

卡文件：`step3/build/units/events/battle-of-kadesh-bce1274.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §美索不达米亚 ¶22 | 本卡是卡迭石之战这一事件，不是赫梯人（group 另建卡），不是战车（work … |
| 2 | `event_zh` | core | S1 §美索不达米亚 ¶22 | 卡迭石之战 |
| 3 | `process` | core | S1 §美索不达米亚 ¶22 | 赫梯人对抗埃及人，部署5000到6000辆战车用于进攻 |
| 4 | `key_dates` | conditional | S1 §美索不达米亚 ¶22 | 公元前1274年 |

### 74. 《斜缘碗及其对公元前4千纪晚期变化与经济组织的影响》（Bevelled Rim Bowls and Their Implications for Change and Economic Organization in the later Fourth Millennium B.C.）（`bevelled-rim-bowls`，ch02，4 条／core 3）

卡文件：`step3/build/units/publications/bevelled-rim-bowls.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `bibliographic_boundary` | core | S1 §论文 | 本卡是托马斯·怀特·比尔的论文（参考文献） |
| 2 | `publication_year` | core | S1 §论文 | 1978 |
| 3 | `title_original` | core | S1 §论文 | Bevelled Rim Bowls and Their Implication… |
| 4 | `volume_issue` | conditional | S1 §论文 | Journal of Near Eastern Studies 37, no. … |

### 75. 图2.02 苏美尔文与阿卡德文双语楔形铭文（`ch02-fig02-bce0400`，ch02，4 条／core 3）

卡文件：`step3/build/units/works/ch02-fig02-bce0400.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `date` | core | S1 图2.02 图注 | 公元前4世纪至公元前1世纪 |
| 2 | `instance_boundary` | core | S1 图2.02 图注 | 本卡是图2.02 所示一件铭文，不是楔形文字书写系统（term 另建卡） |
| 3 | `title_original` | core | S1 图2.02 图注 | 苏美尔文（Sumerian）和阿卡德文（Akkadian）双语楔形铭文，美索不达… |
| 4 | `image_assets` | conditional | S1 图2.02 图注 | images/0fe573d8942b36fe0946ffc846efee246… |

### 76. 图2.05 雅典三排桨座战船（`ch02-fig05-bce0400`，ch02，4 条／core 3）

卡文件：`step3/build/units/works/ch02-fig05-bce0400.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `date` | core | S1 图2.05 图注 | 公元前 400 年 |
| 2 | `instance_boundary` | core | S1 图2.05 图注 | 本卡是图2.05 所示雅典三排桨座战船的浅浮雕，不是三排桨座战船这一船型（wor… |
| 3 | `title_original` | core | S1 图2.05 图注 | 雅典三排桨座战船，浅浮雕，希腊 |
| 4 | `image_assets` | conditional | S1 图2.05 图注 | images/75d7e333a683384c3df611a335de12a1d… |

### 77. 图2.10 青铜方鼎（`ch02-fig10-bce1600`，ch02，4 条／core 3）

卡文件：`step3/build/units/works/ch02-fig10-bce1600.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `date` | core | S1 图2.10 图注 | 公元前 16 世纪 |
| 2 | `instance_boundary` | core | S1 图2.10 图注 | 本卡是图2.10 所示青铜方鼎单件，不是鼎这一型制（work 另建卡） |
| 3 | `title_original` | core | S1 图2.10 图注 | 青铜方鼎，商朝 |
| 4 | `image_assets` | conditional | S1 图2.10 图注 | images/2c7df8bf1b8268c176b7bb7d9718e5ed8… |

### 78. 基奥普斯（Cheops）（`cheops`，ch02，4 条／core 3）

卡文件：`step3/build/units/persons/cheops.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §埃及 ¶10 | 本卡是基奥普斯本人，不是赫特弗瑞丝（person 另建卡），不是金字塔 |
| 2 | `major_contributions` | core | S1 §埃及 ¶10 | 建造金字塔；为王后赫特弗瑞丝之子 |
| 3 | `occupation` | core | S1 §埃及 ¶10 | 埃及法老，金字塔的建造者 |
| 4 | `name_original` | conditional | S1 §埃及 ¶10 | Cheops（译者注：即法老胡夫） |

### 79. 汉字（Chinese characters）（`chinese-characters`，ch02，4 条／core 3）

卡文件：`step3/build/units/terms/chinese-characters.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §中国汉字 ¶1 | 本卡是汉字这一语标文字系统，不是甲骨文/金文/大篆/小篆/楷书（各自另建卡） |
| 2 | `definition` | core | S1 §中国汉字 ¶1 | 语标文字系统，每个文字代表一种不同的东西（物体或语法要素） |
| 3 | `term_zh` | core | S1 §中国汉字 ¶1 | 汉字 |
| 4 | `time_range` | conditional | S1 §中国汉字 ¶1 | 到公元前1400年约含2500到3000个文字 |

### 80. 基克拉迪（Cycladic）（`cycladic`，ch02，4 条／core 3）

卡文件：`step3/build/units/terms/cycladic.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §爱琴海文明 ¶1 | 本卡是基克拉迪这一文明，不是爱琴海文明总称（term 另建卡） |
| 2 | `term_original` | core | S1 §爱琴海文明 ¶1 | Cycladic |
| 3 | `term_zh` | core | S1 §爱琴海文明 ¶1 | 基克拉迪 |
| 4 | `time_range` | conditional | S1 §爱琴海文明 ¶1 | 公元前3000年至公元前1600年 |

### 81. 居鲁士大帝（Cyrus the Great）（`cyrus-the-great`，ch02，4 条／core 3）

卡文件：`step3/build/units/persons/cyrus-the-great.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `active_period` | core | S1 §美索不达米亚 ¶23 | 公元前539年发动战争 |
| 2 | `boundary_note` | core | S1 §美索不达米亚 ¶23 | 本卡是居鲁士大帝本人，不是波斯人群体（group 另建卡），不是巴比伦（源内未单… |
| 3 | `major_contributions` | core | S1 §美索不达米亚 ¶23 | 公元前539年发动战争，波斯人征服巴比伦 |
| 4 | `name_original` | conditional | S1 §美索不达米亚 ¶23 | Cyrus the Great |

### 82. 大汶口文化（Dawenkou culture）（`dawenkou-culture`，ch02，4 条／core 3）

卡文件：`step3/build/units/terms/dawenkou-culture.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §中国 ¶3 | 本卡是大汶口文化，不是龙山文化（term 另建卡），不是大汶口陶器（不单列） |
| 2 | `characteristics` | core | S1 §中国 ¶3 | 独特陶器「Lou」三足大口陶器（白黏土、可能仪式用）；绿松石、玉、象牙手工艺品 |
| 3 | `term_zh` | core | S1 §中国 ¶3 | 大汶口文化 |
| 4 | `time_range` | conditional | S1 §中国 ¶3 | 公元前4100—公元前2600年 |

### 83. 埃及王朝分期（`egyptian-dynasties`，ch02，4 条／core 3）

卡文件：`step3/build/units/terms/egyptian-dynasties.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §埃及 ¶1 | 本卡是埃及的王朝分期（时间段），不是埃及地区（place 另建卡） |
| 2 | `definition` | core | S1 §埃及 ¶1 | 埃及农村公社经几个阶段演变、凝聚形成的单一王朝分期 |
| 3 | `term_zh` | core | S1 §埃及 ¶1 | 埃及王朝分期 |
| 4 | `time_range` | conditional | S1 §埃及 ¶1 | 早期王朝公元前3100年至公元前2700年；古王朝、中王朝、新王朝公元前2700… |

### 84. 二里岗文化（Erligang culture）（`erligang-culture`，ch02，4 条／core 3）

卡文件：`step3/build/units/terms/erligang-culture.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §中国 ¶7 | 本卡是二里岗文化，不是二里头文化（term 另建卡） |
| 2 | `characteristics` | core | S1 §中国 ¶7 | 青铜铸件广泛使用、器型比二里头更统一；受二里头风格和铸造技艺影响；工艺作坊、工匠… |
| 3 | `term_zh` | core | S1 §中国 ¶7 | 二里岗文化 |
| 4 | `time_range` | conditional | S1 §中国 ¶7 | 公元前1600—公元前1400年 |

### 85. 二里头文化（Erlitou culture）（`erlitou-culture`，ch02，4 条／core 3）

卡文件：`step3/build/units/terms/erlitou-culture.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §中国 ¶5–6 | 本卡是二里头文化，不是二里岗文化（term 另建卡），不是范铸法（procedu… |
| 2 | `characteristics` | core | S1 §中国 ¶5–6 | 带围墙中央宫殿的有序城市结构；道路显露车轮痕迹；早期漆器样例；青铜工坊现场浇铸 |
| 3 | `term_zh` | core | S1 §中国 ¶5 | 二里头文化 |
| 4 | `time_range` | conditional | S1 §中国 ¶5 | 公元前2000到公元前1500年 |

### 86. 赫特弗瑞丝（Hetepheres）（`hetepheres`，ch02，4 条／core 3）

卡文件：`step3/build/units/persons/hetepheres.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §埃及 ¶10 | 本卡是赫特弗瑞丝本人，不是其家具（work 另建），不是基奥普斯（person … |
| 2 | `major_contributions` | core | S1 §埃及 ¶10 | 金字塔建造者法老基奥普斯之母；吉萨大金字塔附近发现其一套家具（镀金扶手椅、头靠、… |
| 3 | `occupation` | core | S1 §埃及 ¶10 | 埃及王后 |
| 4 | `name_original` | conditional | S1 §埃及 ¶10 | Hetepheres |

### 87. 赫梯人（Hittites）（`hittites`，ch02，4 条／core 3）

卡文件：`step3/build/units/groups/hittites.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §美索不达米亚 ¶22 | 本卡是赫梯人族群，不是卡迭石之战（event 另建卡），不是铁或铜（materi… |
| 2 | `group_name_zh` | core | S1 §美索不达米亚 ¶22 | 赫梯人 |
| 3 | `membership_rule` | core | S1 §美索不达米亚 ¶22 | 定居在安纳托利亚 |
| 4 | `representation` | optional | S1 §美索不达米亚 ¶22 | 可能是第一个用铁制作武器的种族；首个在战争中成功运用战车的种族，卡迭石之战部署5… |

### 88. 线形文字A（Linear A）（`linear-a`，ch02，4 条／core 3）

卡文件：`step3/build/units/terms/linear-a.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §爱琴海文明 ¶5 | 本卡是线形文字A，不是线形文字B（term 另建卡） |
| 2 | `definition` | core | S1 §爱琴海文明 ¶5 | 约公元前1700至公元前1550年投入使用的连续音节文字 |
| 3 | `term_zh` | core | S1 §爱琴海文明 ¶5 | 线形文字A |
| 4 | `time_range` | conditional | S1 §爱琴海文明 ¶5 | 约公元前1700至公元前1550年 |

### 89. 迈锡尼文明（Mycenaean）（`mycenaean`，ch02，4 条／core 3）

卡文件：`step3/build/units/terms/mycenaean.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §爱琴海文明 ¶1 | 本卡是迈锡尼文明，不是迈锡尼匕首（work 另建卡） |
| 2 | `term_original` | core | S1 §爱琴海文明 ¶1 | Mycenaean |
| 3 | `term_zh` | core | S1 §爱琴海文明 ¶1 | 迈锡尼文明 |
| 4 | `time_range` | conditional | S1 §爱琴海文明 ¶1 | 公元前1400年至公元前1100年 |

### 90. 裴李岗文化（Peiligang culture）（`peiligang-culture`，ch02，4 条／core 3）

卡文件：`step3/build/units/terms/peiligang-culture.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §中国 ¶1 | 本卡是裴李岗文化，不是磁山文化（term 另建卡） |
| 2 | `characteristics` | core | S1 §中国 ¶1 | 最早生产陶器的文化之一；典型器为带小把手的朴素红陶壶 |
| 3 | `term_zh` | core | S1 §中国 ¶1 | 裴李岗文化 |
| 4 | `time_range` | conditional | S1 §中国 ¶1 | 可追溯至约公元前7000年 |

### 91. 莎拉·艾兰（Sarah Allan）（`sarah-allan`，ch02，4 条／core 3）

卡文件：`step3/build/units/persons/sarah-allan.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §中国 ¶4 | 本卡是莎拉·艾兰这一学者，不是夏朝/商朝（term 另建卡） |
| 2 | `major_contributions` | core | S1 §中国 ¶4 | 对夏朝存在有很大争议；认为商朝才是考古发现能证实的第一个朝代 |
| 3 | `occupation` | core | S1 §中国 ¶4 | 学者 |
| 4 | `name_original` | conditional | S1 §中国 ¶4 | Sarah Allan |

### 92. 瓮棺文化（Urnfield culture）（`urnfield-culture`，ch02，4 条／core 3）

卡文件：`step3/build/units/terms/urnfield-culture.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §其他早期文化 ¶8 | 本卡是瓮棺文化，不是斯堪的纳维亚（place 另建卡） |
| 2 | `characteristics` | core | S1 §其他早期文化 ¶8 | 金属器具比陶器分布更广；包含战车和带轮辐或碟形轮的丧葬马车；装饰倾向影响斯堪的纳… |
| 3 | `term_zh` | core | S1 §其他早期文化 ¶8 | 瓮棺文化 |
| 4 | `time_range` | conditional | S1 §其他早期文化 ¶8 | 约公元前1300—公元前750年 |

### 93. 仰韶文化（Yangshao culture）（`yangshao-culture`，ch02，4 条／core 3）

卡文件：`step3/build/units/terms/yangshao-culture.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §中国 ¶1–2 | 本卡是仰韶文化，不是半坡（place 另建卡），不是仰韶陶器（器物不单列） |
| 2 | `characteristics` | core | S1 §中国 ¶1–2 | 定居农耕；骨制工具和抛光石料；陶器制造为核心活动，模制法和泥条盘筑法，白红黑颜料… |
| 3 | `term_zh` | core | S1 §中国 ¶1 | 仰韶文化 |
| 4 | `time_range` | conditional | S1 §中国 ¶1 | 公元前5200至公元前3000年兴盛于黄河沿岸 |

### 94. 周朝（Zhou dynasty）（`zhou-dynasty`，ch02，4 条／core 3）

卡文件：`step3/build/units/terms/zhou-dynasty.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §中国 ¶10–11、¶13 | 本卡是周朝这一朝代，不是簋（work 另建卡），不是考工记（publicatio… |
| 2 | `characteristics` | core | S1 §中国 ¶10–11、¶13 | 统治800余年、最长朝代；沿用商朝技术；延续青铜器制造；自西周晚期冶铁、约早欧洲… |
| 3 | `term_zh` | core | S1 §中国 ¶10 | 周朝 |
| 4 | `time_range` | conditional | S1 §中国 ¶10 | 公元前1046—公元前256年 |

### 95. 半坡（Banpo）（`banpo`，ch02，3 条／core 3）

卡文件：`step3/build/units/places/banpo.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §中国 ¶2 | 本卡是半坡这一遗址，不是仰韶文化（term 另建卡），不是半坡陶器符号（不单列） |
| 2 | `modern_name` | core | S1 §中国 ¶2 | 半坡，位于西安东部 |
| 3 | `period_role` | core | S1 §中国 ¶2 | 存在致力于陶瓷制造的特殊地区；碗边抽象符号（早期汉字/部落图腾/陶工标志/纯装饰… |

### 96. 青铜（Bronze）（`bronze`，ch02，3 条／core 3）

卡文件：`step3/build/units/materials/bronze.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `applications` | core | S1 §美索不达米亚 ¶6 | 公元前3000年苏美尔人引进青铜刀片，提高犁的效率 |
| 2 | `boundary_note` | core | S1 §美索不达米亚 ¶6、¶22 | 本卡是青铜这一材料，不是铁（material 另建卡）；「铜」是源内与之对照的较… |
| 3 | `material_name_zh` | core | S1 §美索不达米亚 ¶6 | 青铜 |

### 97. 比布鲁斯（Byblos）（`byblos`，ch02，3 条／core 3）

卡文件：`step3/build/units/places/byblos.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §腓尼基 ¶1、¶8 | 本卡是城市，不是阿希雷姆（person 另建卡），不是阿希雷姆石棺（work 另… |
| 2 | `modern_name` | core | S1 §腓尼基 ¶1 | 比布鲁斯，腓尼基的主要城市之一 |
| 3 | `period_role` | core | S1 §腓尼基 ¶1、¶8 | 腓尼基主要城市；现存最早腓尼基字母（阿希雷姆石棺）出土地，公元前11世纪 |

### 98. 剑桥郡（Cambridgeshire）（`cambridgeshire`，ch02，3 条／core 3）

卡文件：`step3/build/units/places/cambridgeshire.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §其他早期文化 ¶7 | 本卡是剑桥郡这一地区，不是埃斯勒姆（place/site 另建卡） |
| 2 | `modern_name` | core | S1 §其他早期文化 ¶7 | 剑桥郡，英国 |
| 3 | `period_role` | core | S1 §其他早期文化 ¶7 | 其埃斯勒姆发现最大的青铜器宝库 |

### 99. 迦太基（Carthage）（`carthage`，ch02，3 条／core 3）

卡文件：`step3/build/units/places/carthage.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §腓尼基 ¶1、¶3 | 本卡是北非的迦太基，「迦太基人」按裁定并入本卡，不另建 group 卡 |
| 2 | `modern_name` | core | S1 §腓尼基 ¶1 | 迦太基，腓尼基在北非的殖民地 |
| 3 | `period_role` | core | S1 §腓尼基 ¶1、¶3 | 成为主要的商业力量；迦太基人与雅典人发明更大的四排桨和五排桨座帆船 |

### 100. 康沃尔（Cornwall）（`cornwall`，ch02，3 条／core 3）

卡文件：`step3/build/units/places/cornwall.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §其他早期文化 ¶7 | 本卡是康沃尔这一地区，不是北威尔士（place 另建卡） |
| 2 | `modern_name` | core | S1 §其他早期文化 ¶7 | 康沃尔，英国 |
| 3 | `period_role` | core | S1 §其他早期文化 ¶7 | 西欧大部分陶罐的发源地 |

### 101. 玻璃（glass）（`glass`，ch02，3 条／core 3）

卡文件：`step3/build/units/materials/glass.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `applications` | core | S1 §埃及 ¶8 | 最早的玻璃物品大都是不透明珠子（公元前3500年，埃及和美索不达米亚东部）；玻璃… |
| 2 | `boundary_note` | core | S1 §埃及 ¶8 | 本卡是玻璃这一材料，不是玻璃壶（work 另建卡），不是吹制玻璃（procedu… |
| 3 | `material_name_zh` | core | S1 §埃及 ¶8 | 玻璃 |

### 102. 古文（guwen）（`guwen`，ch02，3 条／core 3）

卡文件：`step3/build/units/terms/guwen.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §中国 ¶17 | 本卡是古文这一文字，不是甲骨文（term 另建卡），不是大篆（term 另建卡） |
| 2 | `definition` | core | S1 §中国 ¶17 | 与甲骨文相关的文字（古代图形文字），商朝晚期和周朝早期铭文中发现 |
| 3 | `term_zh` | core | S1 §中国 ¶17 | 古文 |

### 103. 哈拉帕（Harappa）（`harappa`，ch02，3 条／core 3）

卡文件：`step3/build/units/places/harappa.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §印度河流域文明 ¶2 | 本卡是哈拉帕这一城市，不是哈拉帕文化（term 另建卡），不是摩亨佐达罗（pla… |
| 2 | `modern_name` | core | S1 §印度河流域文明 ¶2 | 哈拉帕，印度河下游的城市 |
| 3 | `period_role` | core | S1 §印度河流域文明 ¶2 | 哈拉帕文化发展出的更发达城市之一 |

### 104. 埃斯勒姆（Isleham）（`isleham`，ch02，3 条／core 3）

卡文件：`step3/build/units/places/isleham.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §其他早期文化 ¶7 | 本卡是埃斯勒姆这一遗址，不是剑桥郡（place 另建卡），也不是宝库器物本身 |
| 2 | `modern_name` | core | S1 §其他早期文化 ¶7 | 埃斯勒姆，位于剑桥郡 |
| 3 | `period_role` | core | S1 §其他早期文化 ¶7 | 发现最大的青铜器宝库（剑、矛头、箭头、斧子、刀、匕首、盔甲、马具），起源于公元前… |

### 105. 《考工记》（Kaogongji）（`kaogongji`，ch02，3 条／core 3）

卡文件：`step3/build/units/publications/kaogongji.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `bibliographic_boundary` | core | S1 §中国 ¶14 | 本卡是《考工记》这一古籍，不是周朝（term 另建卡），不是其中所列工匠（角色，… |
| 2 | `contents` | core | S1 §中国 ¶14 | 检验和评估工匠的指南；描述6大类的30种工作（木匠、金属工、皮革工、瓷器工、画师… |
| 3 | `title_original` | core | S1 §中国 ¶14 | 《考工记》（工匠检测记录） |

### 106. 克诺索斯（Knossos）（`knossos`，ch02，3 条／core 3）

卡文件：`step3/build/units/places/knossos.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §爱琴海文明 ¶1、¶5 | 本卡是克诺索斯这一地点，不是克里特（米诺斯）文明（term 另建卡），不是线形文… |
| 2 | `modern_name` | core | S1 §爱琴海文明 ¶1 | 克诺索斯，位于克里特岛 |
| 3 | `period_role` | core | S1 §爱琴海文明 ¶1、¶4、¶5 | 弥诺斯王的宫殿所在；有精于武器装备制造的工匠（宝剑工坊）；附近发现线形文字B泥板 |

### 107. 美索不达米亚（`mesopotamia`，ch02，3 条／core 3）

卡文件：`step3/build/units/places/mesopotamia.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `administrative_context` | core | S1 §美索不达米亚 ¶2 | 即现今叙利亚和土耳其的一部分以及伊拉克的大部分地区 |
| 2 | `modern_name` | core | S1 §美索不达米亚 ¶2 | 美索不达米亚，位于底格里斯河和幼发拉底河附近 |
| 3 | `period_role` | core | S1 §美索不达米亚 ¶2–3 | 「文明」概念下的生活方式首次出现的地区；黏土资源非常丰富，而石头、木材、金属则较… |

### 108. 北威尔士（northern Wales）（`northern-wales`，ch02，3 条／core 3）

卡文件：`step3/build/units/places/northern-wales.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §其他早期文化 ¶7 | 本卡是北威尔士这一地区，不是康沃尔（place 另建卡） |
| 2 | `modern_name` | core | S1 §其他早期文化 ¶7 | 北威尔士，英国 |
| 3 | `period_role` | core | S1 §其他早期文化 ¶7 | 铜矿开采的重要地区 |

### 109. 秦朝（Qin dynasty）（`qin-dynasty`，ch02，3 条／core 3）

卡文件：`step3/build/units/terms/qin-dynasty.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §中国 ¶15 | 本卡是秦朝这一朝代，不是周朝（term 另建卡），不是法家（哲学思想，按裁定不建… |
| 2 | `characteristics` | core | S1 §中国 ¶15 | 取代周朝；通过法家改革强大，法家为秦帝国统治提供政治架构 |
| 3 | `term_zh` | core | S1 §中国 ¶15 | 秦朝 |

### 110. 毛笔（型制）（`writing-brush-undated`，ch02，3 条／core 3）

卡文件：`step3/build/units/works/writing-brush-undated.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `function_use` | core | S1 §中国汉字 ¶1 | 中国书法家用其书写，通过笔画变化创造书法 |
| 2 | `instance_boundary` | core | S1 §中国汉字 ¶1 | 本卡是毛笔这一书写工具型制，不是汉字（term 另建卡），不是书法（艺术形式，不… |
| 3 | `title_original` | core | S1 §中国汉字 ¶1 | 毛笔 |

### 111. 亚述人（Assyrians）（`assyrians`，ch02，3 条／core 2）

卡文件：`step3/build/units/groups/assyrians.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §美索不达米亚 ¶22 | 本卡是亚述人族群，不是铁（material 另建卡），不是战车（work 另建卡… |
| 2 | `group_name_zh` | core | S1 §美索不达米亚 ¶22 | 亚述人 |
| 3 | `representation` | optional | S1 §美索不达米亚 ¶22 | 最有效地将铁用于军事用途；为士兵装备武器、战车和耐久材料制成的盔甲 |

### 112. 图2.11 甲骨文（`ch02-fig11-undated`，ch02，3 条／core 2）

卡文件：`step3/build/units/works/ch02-fig11-undated.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `instance_boundary` | core | S1 图2.11 图注 | 本卡是图2.11 所示甲骨实物，不是甲骨文这一文字系统（term 另建卡） |
| 2 | `title_original` | core | S1 图2.11 图注 | 甲骨文，商朝，中国 |
| 3 | `image_assets` | conditional | S1 图2.11 图注 | images/3d83efa6ce9ff3d015cb2f8e499975cc6… |

### 113. 磁山文化（Cishan culture）（`cishan-culture`，ch02，3 条／core 2）

卡文件：`step3/build/units/terms/cishan-culture.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §中国 ¶1 | 本卡是磁山文化，不是裴李岗文化（term 另建卡） |
| 2 | `term_zh` | core | S1 §中国 ¶1 | 磁山文化 |
| 3 | `time_range` | conditional | S1 §中国 ¶1 | 可追溯至约公元前7000年 |

### 114. 吹制玻璃（glass blowing）（`glass-blowing`，ch02，3 条／core 2）

卡文件：`step3/build/units/procedures/glass-blowing.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `action_name` | core | S1 §腓尼基 ¶1 | 吹制玻璃 |
| 2 | `boundary_note` | core | S1 §腓尼基 ¶1 | 本卡是吹制玻璃工艺，不是腓尼基人（group 另建卡），不是玻璃材料（mater… |
| 3 | `period_developed` | conditional | S1 §腓尼基 ¶1 | 公元前50年左右（源内「一些学者认为」） |

### 115. 波斯人（Persians）（`persians`，ch02，3 条／core 2）

卡文件：`step3/build/units/groups/persians.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §美索不达米亚 ¶22–23 | 本卡是波斯人族群，不是居鲁士大帝（person 另建卡），不是硬币（work 另… |
| 2 | `group_name_zh` | core | S1 §美索不达米亚 ¶22 | 波斯人 |
| 3 | `representation` | optional | S1 §美索不达米亚 ¶22、¶23、¶19 | 最终征服整个地区的族群；公元前539年征服巴比伦；大流士一世统治伊始硬币上刻国王… |

### 116. 新月沃地（Fertile Crescent）（`fertile-crescent`，ch02，2 条／core 2）

卡文件：`step3/build/units/places/fertile-crescent.md`

| # | 待补字段 | 级别 | 卡内跨度 | 当前值 |
|---:|---|---|---|---|
| 1 | `boundary_note` | core | S1 §腓尼基 ¶1 | 本卡是新月沃地这一区域，不是美索不达米亚（place 另建卡），不是腓尼基（pl… |
| 2 | `modern_name` | core | S1 §腓尼基 ¶1 | 新月沃地，包括美索不达米亚 |

## 补齐方法（每张卡两条记录）

**一、证据行** —— `step6/inputs/evidence.json` 的 `rows` 数组：

```json
{"card": "mesopotamia", "field": "modern_name",
 "span": "S1 §美索不达米亚 ¶2",
 "quote": "（该跨度内逐字引文，须含支撑该值的那句）",
 "scope": "entity_identity_only"}
```

`scope` 取值：命名/身份用 `entity_identity_only`；年代、数量等基本事实用 `basic_fact`；出版信息用 `bibliographic_fact`；原文断言用 `source_claim`；解释性判断用 `interpretive_claim`。

**二、判读快照** —— `step6/inputs/reviews.json`，两处都要写：

```json
// evidence 数组：一条引文一条
{"card": "mesopotamia", "field": "modern_name",
 "claim": "（该字段当前值，逐字）", "span": "S1 §美索不达米亚 ¶2",
 "stance": "supports", "support_review": "confirmed", "reviewed": true,
 "method": "quote_verbatim+semantic_reading", "note": "（为何这条引文支持该值）"}

// claims 数组：一个字段一条
{"card": "mesopotamia", "field": "modern_name",
 "claim": "（同上值快照）", "outcome": "supported",
 "source_reviews": [{"source_id": "ch02", "verdict": "supported",
                     "reason": "（逐字直述/可直接推出）"}],
 "reason": "单源直接陈述，逐字可回查"}
```

`claim` 必须与卡片字段值**一字不差**，否则 E13 判为失效（改了卡值就要同步改快照）。

**三、重算与自检**（补完一张或一批后跑）：

```bash
python step6/evidence.py && python step6/status.py --fix
python step6/checks/validate_evidence.py   # 看剩余 E10 条数
python step6/checks/list_backlog.py        # 重新生成这份清单，确认已划掉
```

卡内 core 字段全部有证据后，该卡由 `unverified` 转 `source_backed`；最后再跑一遍 `python rebuild.py` 让索引、关系与三张图跟上。

> 提示：这些卡的「知识主体」表里已经写着跨度，补证据主要是回原文取逐字引文，不需要重新判断对象边界。

## 示例：美索不达米亚 / `modern_name`（已用 span 解析器验过逐字可回查）

卡内值：`美索不达米亚，位于底格里斯河和幼发拉底河附近`；跨度 `S1 §美索不达米亚 ¶2`；该段首句即支撑句。

```json
// step6/inputs/evidence.json → rows
{"card": "mesopotamia", "field": "modern_name",
 "span": "S1 §美索不达米亚 ¶2",
 "quote": "归于“文明”概念下的生活方式首次出现于底格里斯河和幼发拉底河附近的美索不达米亚，即现今叙利亚和土耳其的一部分以及伊拉克的大部分地区。",
 "scope": "entity_identity_only"}

// step6/inputs/reviews.json → evidence
{"card": "mesopotamia", "field": "modern_name",
 "claim": "美索不达米亚，位于底格里斯河和幼发拉底河附近",
 "span": "S1 §美索不达米亚 ¶2", "stance": "supports",
 "support_review": "confirmed", "reviewed": true,
 "method": "quote_verbatim+semantic_reading",
 "note": "¶2 首句直接给出区域名与两条河的位置关系"}

// step6/inputs/reviews.json → claims
{"card": "mesopotamia", "field": "modern_name",
 "claim": "美索不达米亚，位于底格里斯河和幼发拉底河附近",
 "outcome": "supported",
 "source_reviews": [{"source_id": "ch02", "verdict": "supported",
                     "reason": "逐字直述"}],
 "reason": "单源直接陈述，逐字可回查"}
```

注意 `claims` 的 `claim` 是**值快照**，必须与卡内值一字不差；`quote` 是原文，可以与值写法不同（这里值压缩成了「位于…附近」）。
