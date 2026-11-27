# 证据与判读的账（第六步）

每张卡：陈述数、证据数、判读覆盖、组合数。判读缺口在这里先暴露，
不必等到 `status.py` 报 `unverified` 再回头找。

| 卡 | 类型 | 陈述 | 有证据 | 无证据 | 已判读 | 组合 | 证据未确认 |
|---|---|---|---|---|---|---|---|
| `oldowan` | term | 13 | 13 | 0 | 13 | 0 | 2 |
| `acheulean` | term | 13 | 13 | 0 | 13 | 0 | 2 |
| `ch01-fig02-bce500000` | work | 14 | 10 | 4 | 10 | 1 | 2 |
| `homo-habilis` | taxon | 6 | 5 | 1 | 5 | 0 | 0 |
| `homo-sapiens` | taxon | 5 | 4 | 1 | 4 | 0 | 0 |
| `homo-neanderthalensis` | taxon | 6 | 5 | 1 | 5 | 0 | 0 |
| `aurignacian` | term | 13 | 11 | 2 | 11 | 0 | 0 |
| `mousterian` | term | 10 | 8 | 2 | 8 | 0 | 0 |
| `jomon` | term | 13 | 11 | 2 | 11 | 0 | 0 |
| `stone-age` | term | 9 | 7 | 2 | 7 | 0 | 0 |
| `paleolithic` | term | 10 | 8 | 2 | 8 | 0 | 0 |
| `mesolithic` | term | 9 | 7 | 2 | 7 | 0 | 0 |
| `neolithic` | term | 9 | 7 | 2 | 7 | 0 | 0 |
| `handaxe-bce1700000` | work | 12 | 11 | 1 | 12 | 0 | 0 |
| `ch01-fig01-undated` | work | 15 | 8 | 7 | 9 | 0 | 0 |
| `ch01-fig03-bce37000` | work | 15 | 10 | 5 | 11 | 0 | 0 |
| `ch01-fig04-bce3500` | work | 15 | 10 | 5 | 11 | 0 | 0 |
| `ch01-fig05-bce5000` | work | 15 | 10 | 5 | 11 | 0 | 0 |
| `pot-bce12000` | work | 13 | 12 | 1 | 13 | 0 | 0 |
| `dugout-canoe-bce9000` | work | 11 | 10 | 1 | 11 | 0 | 0 |
| `holmgaard-bow-bce9000` | work | 14 | 9 | 5 | 10 | 0 | 0 |
| `sickle-18000bp` | work | 11 | 10 | 1 | 11 | 0 | 0 |
| `adze-bce7000` | work | 11 | 10 | 1 | 11 | 0 | 0 |
| `cave-painting-bce40000` | work | 12 | 11 | 1 | 12 | 0 | 0 |
| `tassili-rock-art-bce2500` | work | 11 | 10 | 1 | 11 | 0 | 0 |
| `olduvai-gorge` | place | 5 | 5 | 0 | 5 | 0 | 1 |
| `english-lake-district` | place | 5 | 5 | 0 | 5 | 0 | 1 |
| `langdale-pike-axe-factory` | place | 5 | 5 | 0 | 5 | 0 | 1 |
| `lascaux` | place | 5 | 5 | 0 | 5 | 0 | 1 |
| `arnhem-land` | place | 5 | 5 | 0 | 5 | 0 | 1 |
| `clay` | material | 6 | 6 | 0 | 6 | 0 | 1 |
| `greenstone` | material | 7 | 7 | 0 | 7 | 0 | 1 |
| `levallois` | procedure | 9 | 9 | 0 | 9 | 0 | 1 |
| `mode-1-to-mode-5` | term | 9 | 9 | 0 | 9 | 0 | 2 |
| `three-age-system` | concept | 8 | 8 | 0 | 8 | 0 | 1 |
| `national-museum-of-denmark` | institution | 3 | 3 | 0 | 3 | 0 | 1 |
| `hunters-and-gatherers` | term | 9 | 9 | 0 | 9 | 0 | 2 |
| `leakey` | person | 7 | 7 | 0 | 7 | 0 | 1 |
| `thomsen` | person | 9 | 9 | 0 | 9 | 0 | 1 |
| `daniel-wilson` | person | 8 | 8 | 0 | 8 | 0 | 1 |
| `mumford` | person | 3 | 3 | 0 | 3 | 0 | 1 |
| `arnhem-land-aboriginal-artists` | group | 5 | 5 | 0 | 5 | 0 | 1 |
| `transformations-of-man` | publication | 3 | 3 | 0 | 3 | 0 | 1 |
| `world-history-a-new-perspective` | publication | 2 | 2 | 0 | 2 | 0 | 1 |
| `world-history-roberts` | publication | 2 | 2 | 0 | 2 | 0 | 1 |
| `mesopotamia` | place | 5 | 0 | 5 | 0 | 0 | 0 |
| `sumer` | term | 7 | 0 | 7 | 0 | 0 | 0 |
| `cuneiform` | term | 9 | 0 | 9 | 0 | 0 | 0 |
| `potters-wheel-undated` | work | 6 | 0 | 6 | 0 | 0 | 0 |
| `plow-6000bp` | work | 7 | 0 | 7 | 0 | 0 | 0 |
| `seal-undated` | work | 7 | 0 | 7 | 0 | 0 | 0 |

## 判读结论分布

| outcome | 条数 |
|---|---|
| `supported` | 313 |
| `not_a_factual_claim` | 44 |

## 组合支持

| 陈述 | 字段 | 成员 | joint | 理由 |
|---|---|---|---|---|
| `claim-937a65ad63dfc8d5` | format_structure | 2 | supported | ¶4 只给形制分类，图注才指明图中是阿舍利手斧；拆开任一条都不足以支撑「图1.02 所示器形属三种形制之一」。 |

## 失效判读

无。357 条陈述判读、377 条证据判读的值快照与卡内现值逐条一致。
