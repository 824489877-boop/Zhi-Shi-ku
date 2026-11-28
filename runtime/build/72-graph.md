# 72 关系图（第 1 章 · 96 个节点）

生成物：改卡片后重跑 `python graph.py`。空节点（`built: false`）是卡片里标了「待建」的端点，不是卡，只画出来看缺口，不算内容。

## 规模

| 项 | 数 |
|---|---|
| 节点（已建卡） | 83 |
| 空节点（未建端点） | 13 |
| 边 | 116 |
| 连通块 | 44 |
| 桥边 | 3 |

## 连通块

| 块 | 卡数 | 类型构成 |
|---|---|---|
| C1 | 17 | work 5、term 4、place 3、person 2、concept 1、institution 1、material 1 |
| C2 | 15 | term 5、work 4、taxon 3、person 1、place 1、procedure 1 |
| C3 | 4 | work 2、material 1、term 1 |
| C4 | 3 | term 2、place 1 |
| C5 | 3 | person 1、publication 1、term 1 |
| C6 | 2 | group 1、place 1 |
| C7 | 2 | work 2 |
| C8 | 1 | person 1 |
| C9 | 1 | group 1 |
| C10 | 1 | event 1 |
| C11 | 1 | work 1 |
| C12 | 1 | material 1 |
| C13 | 1 | place 1 |
| C14 | 1 | place 1 |
| C15 | 1 | work 1 |
| C16 | 1 | work 1 |
| C17 | 1 | work 1 |
| C18 | 1 | work 1 |
| C19 | 1 | work 1 |
| C20 | 1 | work 1 |
| C21 | 1 | term 1 |
| C22 | 1 | work 1 |
| C23 | 1 | person 1 |
| C24 | 1 | work 1 |
| C25 | 1 | person 1 |
| C26 | 1 | place 1 |
| C27 | 1 | procedure 1 |
| C28 | 1 | group 1 |
| C29 | 1 | material 1 |
| C30 | 1 | place 1 |
| C31 | 1 | group 1 |
| C32 | 1 | place 1 |
| C33 | 1 | term 1 |
| C34 | 1 | group 1 |
| C35 | 1 | work 1 |
| C36 | 1 | work 1 |
| C37 | 1 | work 1 |
| C38 | 1 | work 1 |
| C39 | 1 | material 1 |
| C40 | 1 | term 1 |
| C41 | 1 | term 1 |
| C42 | 1 | work 1 |
| C43 | 1 | publication 1 |
| C44 | 1 | publication 1 |

各块成员：

- **C1**（17）：`adze-bce7000`、`cave-painting-bce40000`、`ch01-fig04-bce3500`、`daniel-wilson`、`english-lake-district`、`greenstone`、`langdale-pike-axe-factory`、`lascaux`、`mesolithic`、`national-museum-of-denmark`、`neolithic`、`paleolithic`、`sickle-18000bp`、`stone-age`、`tassili-rock-art-bce2500`、`thomsen`、`three-age-system`
- **C2**（15）：`acheulean`、`aurignacian`、`ch01-fig01-undated`、`ch01-fig02-bce500000`、`ch01-fig03-bce37000`、`handaxe-bce1700000`、`homo-habilis`、`homo-neanderthalensis`、`homo-sapiens`、`leakey`、`levallois`、`mode-1-to-mode-5`、`mousterian`、`oldowan`、`olduvai-gorge`
- **C3**（4）：`ch01-fig05-bce5000`、`clay`、`jomon`、`pot-bce12000`
- **C4**（3）：`cuneiform`、`mesopotamia`、`sumer`
- **C5**（3）：`hunters-and-gatherers`、`mumford`、`transformations-of-man`
- **C6**（2）：`arnhem-land`、`arnhem-land-aboriginal-artists`
- **C7**（2）：`dugout-canoe-bce9000`、`holmgaard-bow-bce9000`
- **C8**（1）：`ahiram`
- **C9**（1）：`assyrians`
- **C10**（1）：`battle-of-kadesh-bce1274`
- **C11**（1）：`bireme-undated`
- **C12**（1）：`bronze`
- **C13**（1）：`byblos`
- **C14**（1）：`carthage`
- **C15**（1）：`ch02-fig01-bce4500`
- **C16**（1）：`ch02-fig02-bce0400`
- **C17**（1）：`ch02-fig04-bce0560`
- **C18**（1）：`ch02-fig05-bce0400`
- **C19**（1）：`ch02-fig06-bce1000`
- **C20**（1）：`chariot-undated`
- **C21**（1）：`city-state`
- **C22**（1）：`coin-undated`
- **C23**（1）：`croesus`
- **C24**（1）：`cylinder-seal-bce3400`
- **C25**（1）：`cyrus-the-great`
- **C26**（1）：`fertile-crescent`
- **C27**（1）：`glass-blowing`
- **C28**（1）：`hittites`
- **C29**（1）：`iron`
- **C30**（1）：`lydia`
- **C31**（1）：`persians`
- **C32**（1）：`phoenicia`
- **C33**（1）：`phoenician-alphabet`
- **C34**（1）：`phoenicians`
- **C35**（1）：`plow-6000bp`
- **C36**（1）：`potters-wheel-undated`
- **C37**（1）：`seal-undated`
- **C38**（1）：`trireme-undated`
- **C39**（1）：`tyrian-purple`
- **C40**（1）：`ubaid`
- **C41**（1）：`uruk`
- **C42**（1）：`wheeled-vehicle-bce3500`
- **C43**（1）：`world-history-a-new-perspective`
- **C44**（1）：`world-history-roberts`

## 双向配对

配对指：A 写了 `p` 指向 B，B 也写了逆词指回 A。「无逆词」是谓词本身没有配对定义（`associated_*` 这一族），不是漏写；「对方未建」等补卡后再核。

| 结果 | 边 |
|---|---|
| 已配对（契约逆词） | 48 |
| 已配对（同义逆词） | 16 |
| **缺反向** | 15 |
| 谓词无逆词 | 17 |
| 对方卡未建 | 20 |

同义逆词的意思：卡片用 `part_of`↔`includes_unit`、`includes_unit`↔`part_of`、`contains`↔`part_of` 这类组合配对，契约的逆词表里没有这一对。本库实际用到的是 `contains`↔`part_of` ×2、`includes_unit`↔`part_of` ×7、`part_of`↔`includes_unit` ×7。这不是卡片写错，是词表没覆盖——`part_of → contains → member_of → contains` 这三词在 `22-instance.schema.json` 里构不成两两对合，`includes_unit` 又与 `contains` 同义并存。

缺反向（对端卡已建、契约有逆词、对端没写）：

| 从 | 谓词 | 到 | 对端类型 | 对端应写 |
|---|---|---|---|---|
| `terms/oldowan` | `predecessor_of` | `terms/acheulean` | term/industry_name | `successor_of` |
| `taxons/homo-neanderthalensis` | `part_of` | `taxons/homo-sapiens` | taxon/species | `contains` |
| `terms/mousterian` | `created_by` | `taxons/homo-neanderthalensis` | taxon/subspecies | `creator_of` |
| `works/handaxe-bce1700000` | `part_of` | `terms/acheulean` | term/industry_name | `contains` |
| `works/handaxe-bce1700000` | `exemplified_by` | `works/ch01-fig02-bce500000` | work/tool | `instantiates` |
| `works/ch01-fig01-undated` | `instantiates` | `terms/oldowan` | term/industry_name | `exemplified_by` |
| `works/ch01-fig03-bce37000` | `created_by` | `taxons/homo-sapiens` | taxon/species | `creator_of` |
| `works/ch01-fig04-bce3500` | `located_at` | `places/english-lake-district` | place/region | `location_of` |
| `works/ch01-fig04-bce3500` | `instantiates` | `terms/neolithic` | term/period_name | `exemplified_by` |
| `works/pot-bce12000` | `exemplified_by` | `works/ch01-fig05-bce5000` | work/ceramics | `instantiates` |
| `works/pot-bce12000` | `part_of` | `terms/jomon` | term/industry_name | `contains` |
| `terms/cuneiform` | `located_at` | `terms/sumer` | term/industry_name | `location_of` |

器物 → 时期（3 条），单列而不算漏写：

| 器物 | 谓词 | 时期 |
|---|---|---|
| `works/sickle-18000bp` | `part_of` | `terms/neolithic` |
| `works/adze-bce7000` | `part_of` | `terms/mesolithic` |
| `works/cave-painting-bce40000` | `part_of` | `terms/paleolithic` |

这 3 条用的是 `part_of`，但语义是「年代归属」，不是「组成部分」。受控 97 谓词里没有 `dated_to`／`belongs_to_period` 这一对，时代卡也就没法写一句自然的反向（「本时代包含这件器物」既写不完也没信息量）。这是**谓词缺口**，不是卡片漏写：补词之前，这一族只能单向。

## 桥边

拆掉任一条，所在块就分成两半。改这几条断言要格外小心，它们是本库最经不起改的地方。

| 从 | 谓词 | 到 |
|---|---|---|
| `sickle-18000bp` | `part_of` | `neolithic` |
| `cave-painting-bce40000` | `part_of` | `paleolithic` |
| `cuneiform` | `located_at` | `sumer` |

## 度数

| 节点 | 入 | 出 | 类型 |
|---|---|---|---|
| `acheulean` | 5 | 4 | term |
| `aurignacian` | 4 | 5 | term |
| `mousterian` | 4 | 5 | term |
| `ch01-fig04-bce3500` | 3 | 5 | work |
| `mode-1-to-mode-5` | 4 | 4 | term |
| `oldowan` | 4 | 4 | term |
| `stone-age` | 4 | 4 | term |
| `mesolithic` | 4 | 3 | term |
| `neolithic` | 4 | 3 | term |
| `english-lake-district` | 3 | 3 | place |
| `homo-sapiens` | 4 | 2 | taxon |
| `leakey` | 3 | 3 | person |

- 不出不进：37 张（`ahiram`、`assyrians`、`battle-of-kadesh-bce1274`、`bireme-undated`、`bronze`、`byblos`、`carthage`、`ch02-fig01-bce4500`、`ch02-fig02-bce0400`、`ch02-fig04-bce0560`、`ch02-fig05-bce0400`、`ch02-fig06-bce1000`、`chariot-undated`、`city-state`、`coin-undated`、`croesus`、`cylinder-seal-bce3400`、`cyrus-the-great`、`fertile-crescent`、`glass-blowing`、`hittites`、`iron`、`lydia`、`persians`、`phoenicia`、`phoenician-alphabet`、`phoenicians`、`plow-6000bp`、`potters-wheel-undated`、`seal-undated`、`trireme-undated`、`tyrian-purple`、`ubaid`、`uruk`、`wheeled-vehicle-bce3500`、`world-history-a-new-perspective`、`world-history-roberts`）
- 只有一条边：1 张（`cuneiform`）

## 查法

```
python graph.py --path 手斧 奥瑞纳
```
