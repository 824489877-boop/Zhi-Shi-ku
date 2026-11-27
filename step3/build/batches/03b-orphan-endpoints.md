# 第三批副产物：11 个从未进准入台账的关系端点

这份清单不是建卡结果，是**建卡时撞出来的缺口**。

第三批写关系时用到 16 个「待建」端点。其中 5 个（三时代体系、路易斯·利基、丹麦、复合工具、Mode 1—Mode 5）在第五步的分类账里；**其余 11 个从来没被扫到过**——它们不在台账 56 个对象内，也从未过准入四问。

原因不是漏做：第五步的扫描抓的是「被陈述的名词对象」，而这 11 个里有一半在原文里是**动词短语**（对…进行打磨和抛光、制陶）或**从句里的地名状语**（得名于…村庄奥瑞纳克），不是名词对象。它们在关系层是必需端点，在准入层却没有位置。

下表只列事实与建议，**四问裁定属于第五步的职责，本表不做裁定**，也未改台账。

| # | 端点 | 类型 | 引用于 | 源内依据 | 建议 |
|---|---|---|---|---|---|
| 1 | `procedures/pottery.md`<br>制陶／制陶技术 | procedures | `ch01-fig05-bce5000.md`；`clay.md`；`jomon.md`；`pot-bce12000.md` | 在这个时期陶器也几乎是很普遍的，而各个文化的技艺、材料和装饰都各有不同 [S1 §最早的工具 ¶15] | 四问全过：有投入（黏土）、步骤（成形、绳压装饰）、产出（陶罐）、可重复可传授，且源内有独立陈述「各个文化的技艺、材料和装饰都各有不同」。建议 admit，sub_type=manufacturing。 |
| 2 | `procedures/grinding-polishing.md`<br>石器的打磨与抛光 | procedures | `adze-bce7000.md`；`ch01-fig04-bce3500.md`；`english-lake-district.md`；`greenstone.md`；`neolithic.md` | 工具制造者开始对玄武岩和绿岩等不适合做片刀的石头进行打磨和抛光 [S1 §最早的工具 ¶13] | 四问全过：投入（玄武岩、绿岩）、产出（抛光斧头、扁斧）、有明确施作对象与工序差异。建议 admit，sub_type=finishing。 |
| 3 | `procedures/bifacial-flaking.md`<br>两面加工（两面器制作） | procedures | `handaxe-bce1700000.md` | 阿舍利工具在石头的两端经过了对称处理，因此人们用两面器这个名称来描绘其特征 [S1 §最早的工具 ¶5] | 源内只有「石头的两端经过了对称处理，因此人们用两面器这个名称来描绘其特征」一句。步骤不足三步，R5「范围未定」应成立。建议 pending，或并入 `work/handaxe` 的 technique 字段。 |
| 4 | `procedures/prepared-core.md`<br>预制石核（精制岩心） | procedures | `ch01-fig03-bce37000.md` | 其代表是用精制岩心而非粗糙鳞片石打造而成的长火石刀 [S1 §最早的工具 ¶8] | 源内只有「用精制岩心而非粗糙鳞片石打造」一句，与勒瓦卢瓦的第二句高度重叠。**有与 levallois 重复建卡的风险**，建议 reject 或并入 levallois。 |
| 5 | `procedures/composite-hafting.md`<br>复合工具的装柄与捆绑 | procedures | `sickle-18000bp.md` | 这些镰刀有用火石制成的锯齿形刀片，插入弯曲的木头或骨头块里 [S1 §最早的工具 ¶14] | 台账已有「复合工具」，此端点是其实例化。若建，应先把台账里的「复合工具」定性为 term（复合工具这一类别）还是 procedure（装柄这一动作），二者只能取一。建议 pending，待定类型。 |
| 6 | `procedures/mode5-microlith.md`<br>细石器制作（Mode 5） | procedures | `dugout-canoe-bce9000.md` | 智人还发明了“Mode 5”工具，即一种细石器 [S1 §最早的工具 ¶9] | 台账已有「Mode 1—Mode 5」这一 term。Mode 5 作为五阶段之一应写进该 term 卡的分阶段字段，不必单建 procedure。建议 reject，路由到 `terms/mode-1-5`。 |
| 7 | `procedures/wood-shaping.md`<br>木作（削制木条） | procedures | `holmgaard-bow-bce9000.md` | 基础的木条必须由大木块削制，之后塑形以便赋予它拉伸的强度 [S1 §最早的工具 ¶9] | 源内关于木作只有独木舟与候姆皋弓两句，都是成品陈述，没有工序步骤。建议 pending，与「独木舟」「候姆皋弓」两卡的 technique 字段合并考虑。 |
| 8 | `concepts/origin-of-images.md`<br>首批图像的起源问题 | concept | — | — | 源内有「关于第一个史前岩石艺术的时代和位置，考古学家们仍然有争议」与「没有什么理论能够确定性地将洞穴壁画或岩石艺术与第一个文字系统联系起来」两处。属于学术争议而非概念，R3／R4 断言否端点为是。建议 reject，改记入 `works/cave-painting` 的评价与争议节。 |
| 9 | `places/aurignac.md`<br>奥瑞纳克村 | place | `aurignacian.md` | 对奥瑞纳期的命名源于其最早发现于法国南部的村庄奥瑞纳克 [S1 §最早的工具 ¶8] | 源内有「对奥瑞纳期的命名源于其最早发现于法国南部的村庄奥瑞纳克」。是命名锚点，与奥杜韦峡谷同类，那里建了 place 卡。建议 admit，sub_type=site。 |
| 10 | `places/saint-acheul.md`<br>圣阿舍利（亚眠郊区） | place | `acheulean.md` | 名字起源于法国亚眠的圣阿舍利郊区 [S1 §最早的工具 ¶4] | 源内有「它的名字起源于法国亚眠一个叫圣阿舍利的郊区，19世纪人们在那里发现了这些工具的样品」。与奥瑞纳克村同类。建议 admit，sub_type=district。 |
| 11 | `places/melka-kunrure.md`<br>梅尔卡孔图雷（Melka Kunture） | place | `ch01-fig01-undated.md` | 玛卡龚杜雷（Melka Kunrure）出土 [S1 图1.01 图注] | 源内只有图1.01 图注一句「玛卡龚杜雷（Melka Kunrure）出土的奥杜韦文化砍斫器，埃塞俄比亚」——图注把拼写写作 Kunrure，与通行 Melka Kunture 不符。建议 pending：先解决拼写，再定是否建。 |
| 12 | `places/tassili-n-ajjer.md`<br>阿杰尔高原 | place | `tassili-rock-art-bce2500.md` | 在撒哈拉沙漠特别是阿杰尔高原可以找到这些绘画的最好的例子 [S1 §文献综述 ¶1] | 源内有「在撒哈拉沙漠特别是阿杰尔高原可以找到这些绘画的最好的例子，它们可以追溯到公元前2500年至公元前1500年」。既有命名又有年代，且已是 `works/tassili-rock-art` 的所在地。建议 admit，sub_type=region。 |
| 13 | `terms/rock-art.md`<br>岩石艺术（岩画） | term | `tassili-rock-art-bce2500.md` | 欧洲旧石器时代的洞穴壁画之后，在撒哈拉沙漠特别是阿杰尔高原可以找到这些绘画的最好的例子 [S1 §文献综述 ¶1] | 源内以「岩石艺术」「岩石文化」「岩画」「洞穴壁画」多词并用，未作定义。作为术语缺 definition，R5「范围未定」成立。建议 pending，先解决与 `work/cave-painting` 的边界。 |

## 处置建议

**先补 3 张，再谈其余**：`places/aurignac.md`、`places/saint-acheul.md`、`places/tassili-n-ajjer.md` 三个是本批直接撞出来的命名锚点与所在地，与已建的奥杜韦峡谷同类，补建后能消掉 3 条悬空关系。

**两个不该建**：`procedures/prepared-core.md` 与 `procedures/mode5-microlith.md` 分别与 `levallois`、`terms/mode-1-5` 重叠，建了会产生两张讲同一件事的卡。

**一个要先改类型**：`procedures/composite-hafting.md` 与台账里的「复合工具」是同一件事的两种类型（动作 vs 类别），必须先定哪一个，否则两张卡会互相引用成环。

## 这份清单为什么必须留下来

关系表里的「待建」标注不会自己消失。若不把端点补进台账，这张图会长期带着 11 个指向不存在对象的边；若补建而不走四问，就等于绕过第五步设的角色闸门。两条路都要付代价，所以先把账摊开。
