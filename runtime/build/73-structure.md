# 73 发现层：KU → Topic → Theme → Dimension → Domain

生成物：改卡片或 `runtime/inputs/structure.json` 后重跑 `python structure_build.py`。

这一层只做归位与计量。**KU 是事实（卡片本身），上面四层是规则算出来的分组**，规则写在 `structure.json` 里，改规则即改结构。任何一条都不该被当成源内断言引用。

## 五层

| 层 | 单位 | 数 | 说明 |
|---|---|---|---|
| L1 KU | 卡片 | 220 | 知识元，事实层 |
| L2 Topic | 同质对象簇 | 20 | 按对象类型与子类归位，每卡恰好一簇 |
| L3 Theme | 研究面向 | 5 | 若干 Topic 的上位并合 |
| L4 Dimension | 分析维度 | 7 | 跨主题横切：形态／材料／技术／功能／时间／语境／意义 |
| L5 Domain | 域 | 1 | 设计史 · 第1章 史前时代、第2章 早期文明、第3章 古典时期和早期拜占庭 |

归位率 186/220：**34 张卡尚未挂载到任何 Topic**，不参与上三层计数（明细见文末）。

## 域

> 人造物的形态、材料与做法，在文字出现之前如何变化，我们又是凭什么知道的

## 章节

图是叠加的：各章的卡进同一张图，按 `doc_id` 分开计数。章多了以后，「哪几张卡来自哪一章」只看这一节，不靠记忆。

| 章节 | doc_id | 卡 |
|---|---|---|
| 第1章 史前时代 | `ch01` | 45 |
| 第2章 早期文明 | `ch02` | 116 |
| 第3章 古典时期和早期拜占庭 | `ch03` | 59 |
| **合计** | | 220 |

## 树

```
设计史 · 第1章 史前时代、第2章 早期文明、第3章 古典时期和早期拜占庭（220 KU，其中 34 未挂载）
├─ making 造物与技术（66）
│  ├─ lithic-industry 石器工业（序列与工序）（27）：acheulean、aegean-civilization、aurignacian、cishan-culture、cycladic、dawenkou-culture、erligang-culture、erlitou-culture、glass-blowing、harappan-culture、indus-valley-civilization、jomon、levallois、longshan-culture、minoan-civilization、mode-1-to-mode-5、mousterian、mycenaean、oldowan、olmec、peiligang-culture、piece-mold-casting、sumer、ubaid、urnfield-culture、uruk、yangshao-culture
│  ├─ lithic-objects 石器器物（12）：adze-bce7000、ch01-fig01-undated、ch01-fig02-bce500000、ch01-fig03-bce37000、ch01-fig04-bce3500、ch02-fig08-bce2500、cylinder-seal-bce3400、handaxe-bce1700000、plow-6000bp、potters-wheel-undated、seal-undated、sickle-18000bp
│  ├─ ceramics 陶器（4）：ch01-fig05-bce5000、ch02-fig01-bce4500、kamares-ware-bce2000、pot-bce12000
│  ├─ rock-art 岩画与图像（7）：arnhem-land-aboriginal-artists、assyrians、cave-painting-bce40000、hittites、persians、phoenicians、tassili-rock-art-bce2500
│  ├─ woodcraft 木作与复合器具（8）：bireme-undated、ch02-fig09-bce2400、chariot-undated、dugout-canoe-bce9000、holmgaard-bow-bce9000、mycenaean-dagger-bce1500、trireme-undated、wheeled-vehicle-bce3500
│  └─ materials 材料（8）：bronze、clay、glass、greenstone、iron、papyrus、soapstone、tyrian-purple
├─ time-and-agent 时间与主体（15）
│  ├─ periodization 分期与三时代（10）：egyptian-dynasties、mesolithic、neolithic、paleolithic、qin-dynasty、shang-dynasty、stone-age、three-age-system、xia-dynasty、zhou-dynasty
│  ├─ social-form 社会形态（2）：city-state、hunters-and-gatherers
│  └─ hominin 人科演化（3）：homo-habilis、homo-neanderthalensis、homo-sapiens
├─ space 空间与地点（21）
│  └─ places 遗址与地点（21）：arnhem-land、banpo、byblos、cambridgeshire、carthage、cornwall、egypt、english-lake-district、fertile-crescent、harappa、isleham、knossos、langdale-pike-axe-factory、lascaux、lydia、mesopotamia、mohenjo-daro、northern-wales、olduvai-gorge、phoenicia、scandinavia
├─ knowledge 知识生产（25）
│  ├─ scholarship 学者与学科（12）：ahiram、cheops、croesus、cyrus-the-great、daniel-wilson、hetepheres、leakey、mumford、national-museum-of-denmark、sarah-allan、thomsen、tutankhamen
│  └─ publications 文献（13）：a-short-history-of-africa、art-history、bevelled-rim-bowls、chinese-arts-and-crafts、erlitou-formation-chinese-civilization、furniture-a-concise-history、iron-in-sub-saharan-africa、kaogongji、technology-in-the-ancient-world、the-visual-arts-a-history、transformations-of-man、world-history-a-new-perspective、world-history-roberts
└─ classical 古典与拜占庭（59）
   ├─ ch03-crafts 第三章·器物与工程（15）：aeolipile-undated、amphora-undated、automatic-wine-dispenser-undated、crosby-garret-helmet-undated、greek-trireme-undated、gundestrup-cauldron-undated、kismos-undated、kylix-undated、parthenon-undated、portland-vase-0025、roman-water-mill-undated、screw-press-undated、sella-curulis-undated、spear-bearer-undated、x-fold-chair-undated
   ├─ ch03-techniques 第三章·材料与工序（7）：cumaean-alphabet、glassblowing-undated、greek-alphabet、greek-siege-engines、red-figure-undated、roman-catapults、slip-undated
   ├─ ch03-writing 第三章·文字与视觉传播（6）：capitalis-rustica-undated、libelli-undated、roman-shop-signs-undated、roman-square-capitals-undated、star-and-crescent-undated、uncials-undated
   ├─ ch03-publications 第三章·论著（3）：mechanics-hero、mechanike-syntaxis、pneumatics-hero
   ├─ ch03-agents 第三章·人物与行会（15）：adam-lucas、amasis、archimedes、byzas、celts、constantine、ctesibius、euphronios、exekias、goths、hero-of-alexandria、ordinator、philon、polykleitos、vandals-franks-huns
   ├─ ch03-places 第三章·地点（5）：byzantium、constantinople-0330、herculaneum、pompeii、vesuvius
   ├─ ch03-periods 第三章·分期与文化（4）：hallstatt、la-tene、migration-period、roman-iron-age
   └─ ch03-ideas 第三章·观念与制度（4）：banausoi、invention-as-design、makers-of-things、roman-legal-system
```

## 维度覆盖（Theme × Dimension）

单元格是「该主题下写过此维度至少一个字段的卡数／该主题卡数」。`—` 是零覆盖：那一面在这一题里完全没有材料。

| Theme | 形态与结构 | 材料 | 技术与工序 | 功能与用途 | 时间 | 语境与归属 | 意义与解释 |
|---|---|---|---|---|---|---|---|
| 造物与技术（66） | 56/66 | 30/66 | 17/66 | 33/66 | 47/66 | 19/66 | 34/66 |
| 时间与主体（15） | 10/15 | — | 4/15 | — | 13/15 | 4/15 | 9/15 |
| 空间与地点（21） | — | — | — | — | 20/21 | 21/21 | 7/21 |
| 知识生产（25） | — | — | — | — | 6/25 | — | 13/25 |
| 古典与拜占庭（59） | 19/59 | 7/59 | 13/59 | 16/59 | 29/59 | 4/59 | 19/59 |
| **全库** | 108/220 | 43/220 | 34/220 | 63/220 | 132/220 | 57/220 | 105/220 |

## 空在哪

- **形态与结构**（全库 108/220，薄）：2/5 个主题完全没有——缺 空间与地点、知识生产
- **材料**（全库 43/220，薄）：3/5 个主题完全没有——缺 时间与主体、空间与地点、知识生产
- **技术与工序**（全库 34/220，薄）：2/5 个主题完全没有——缺 空间与地点、知识生产
- **功能与用途**（全库 63/220，薄）：3/5 个主题完全没有——缺 时间与主体、空间与地点、知识生产
- **时间**（全库 132/220，够）：四个主题都有材料
- **语境与归属**（全库 57/220，薄）：1/5 个主题完全没有——缺 知识生产
- **意义与解释**（全库 105/220，薄）：四个主题都有材料

零覆盖组合共 11 个（共 35 个格）。空格有两种来源，别混为一谈：「空间与地点」缺形态／材料／技术／功能，是因为地点卡本来就不承担器物层面的字段；「时间与主体」缺材料与功能，才是这一章真的没说。

## 单卡成簇

无。

## 未挂载（34 张）

这些卡在库里、在图里，但还没有归到任何 Topic——因为 `structure.json` 里没有一条规则能命中它们的（类型／子类／标签）组合。**这是缺口，不是错误**：补一条规则或改一下卡的子类，重跑即可；不补就一直留在这里被看见。

| 卡 | 类型／子类 | 章 | 原因 |
|---|---|---|---|
| `battle-of-kadesh-bce1274` 卡迭石之战（Battle of Kadesh） | event/other | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `taotie` 饕餮（taotie） | term/style_name | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `bronze-script` 金文（bronze script） | term/technical_term | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `chinese-characters` 汉字（Chinese characters） | term/technical_term | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `cuneiform` 楔形文字 | term/technical_term | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `demotic` 世俗体（demotic） | term/technical_term | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `egyptian-hieroglyphs` 埃及象形文字（hieroglyphs） | term/technical_term | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `guwen` 古文（guwen） | term/technical_term | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `hieratic` 祭祀体（hieratic） | term/technical_term | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `large-seal-script` 大篆（large seal script） | term/technical_term | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `linear-a` 线形文字A（Linear A） | term/technical_term | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `linear-b` 线形文字B（Linear B） | term/technical_term | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `oracle-bone-script` 甲骨文（oracle bone script） | term/technical_term | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `phoenician-alphabet` 腓尼基字母（Phoenician alphabet） | term/technical_term | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `regular-script` 楷书（regular script） | term/technical_term | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `small-seal-script` 小篆（small seal script） | term/technical_term | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `ch02-fig07-bce1333` 图2.07 图坦卡蒙墓出土折叠椅 | work/furniture | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `egyptian-furniture-undated` 埃及家具（型制） | work/furniture | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `tutankhamen-throne-undated` 图坦卡蒙王座 | work/furniture | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `book-of-the-dead-undated` 《死亡之书》（Book of the Dead） | work/other | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `book-undated` 书（型制） | work/other | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `ch02-fig02-bce0400` 图2.02 苏美尔文与阿卡德文双语楔形铭文 | work/other | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `ch02-fig05-bce0400` 图2.05 雅典三排桨座战船 | work/other | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `ch02-fig06-bce1000` 图2.06 阿希雷姆石棺 | work/other | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `ch02-fig10-bce1600` 图2.10 青铜方鼎 | work/other | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `ch02-fig11-undated` 图2.11 甲骨文 | work/other | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `ding-undated` 鼎（型制） | work/other | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `glass-vessel-bce1500` 玻璃壶（型制） | work/other | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `gui-undated` 簋（型制） | work/other | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `harvester-vase-bce1500` 丰收者陶罐（the Harvester Vase） | work/other | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `lacquerware-undated` 漆器（型制） | work/other | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `writing-brush-undated` 毛笔（型制） | work/other | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `ch02-fig04-bce0560` 图2.04 吕底亚金币 | work/product | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |
| `coin-undated` 硬币（型制） | work/product | ch02 | 没有 Topic 规则的（类型／子类／标签）组合命中 |

最常见的成因是「新章节带来了新的子类」——第一章全是石器与陶器，第二章一讲建筑与平面，`work/building`、`work/poster` 就没有归处。此时该动的是规则，不是内容。


## 没进维度的字段（65 个）

以下是名称、身份、边界说明一类，不承担分析维度的角色：

`action_name`、`activity`、`alias`、`archaeological_findings`、`associated_work`、`bibliographic_boundary`、`birth_death`、`boundary_note`、`composition`、`concept_zh`、`constituent_terms`、`contents`、`derived_from`、`disambiguation_note`、`edition`、`etymology`、`event`、`event_zh`、`examples`、`excavated_at`、`exemplified_by`、`expertise`、`exports`、`group_name_zh`、`image_assets`、`includes_unit`、`instance_boundary`、`key_dates`、`limitations`、`located_at`、`location`、`material_name_original`、`member_of`、`name_authority_for`、`name_original`、`name_zh`、`nationality`、`object_type`、`occupation`、`official_name`、`period_active`、`period_developed`、`precedent`、`process`、`publication_place`、`publication_year`、`publisher`、`renamed_from`、`role_description`、`scene_of`、`source_of`、`successor`、`symbolism`、`taxon_name_original`、`taxon_name_zh`、`technological_context`、`term_original`、`term_original_language`、`term_zh`、`text_author_of`、`title_original`、`translation_note`、`translation_status`、`visualized_in`、`volume_issue`

## 口径

- Topic 的规则是「类型 + 子类 + 标签」的合取，按 `structure.json` 里的顺序先到先得；
- 一张卡进两个簇会被报出来（本版 0 例）；没有规则命中则进「未挂载」，不阻塞出图——加新章时缺规则是常态，配错规则才是事故；
- 规则本身写坏了（Theme 指向不存在的 Topic、Dimension 指向不存在的字段）仍然直接报错，不出产物；
- Dimension 按字段归组，字段名拼错会被当场抓住；
- 覆盖只计「字段有值」，不计值的对错——对错在第四、六步。
