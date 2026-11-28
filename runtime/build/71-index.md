# 71 索引报表（第 1 章 · 45 张卡）

生成物：改卡片或 `step6` 输入后重跑 `python index.py`。这份报表只回答「库里有什么、在哪、覆盖到哪」，不判断内容对错。

## 规模

| 项 | 数 |
|---|---|
| 卡片 | 161 |
| 陈述 | 976 |
| 证据行 | 377 |
| 关系边 | 116 |
| 索引词 | 12267 |

## 类型分布

| 类型 | 卡 | 陈述 | 证据 | 关系边 | 状态 |
|---|---|---|---|---|---|
| concept | 1 | 8 | 11 | 2 | source_backed 1 |
| event | 1 | 4 | 0 | 0 | unverified 1 |
| group | 5 | 20 | 5 | 1 | source_backed 1、unverified 4 |
| institution | 1 | 3 | 3 | 2 | source_backed 1 |
| material | 8 | 37 | 14 | 5 | source_backed 2、unverified 6 |
| person | 11 | 57 | 27 | 8 | source_backed 4、unverified 7 |
| place | 21 | 78 | 27 | 11 | source_backed 5、unverified 16 |
| procedure | 3 | 17 | 9 | 2 | source_backed 1、unverified 2 |
| publication | 13 | 59 | 7 | 1 | source_backed 3、unverified 10 |
| taxon | 3 | 17 | 16 | 6 | source_backed 3 |
| term | 50 | 305 | 118 | 39 | source_backed 11、unverified 39 |
| work | 44 | 371 | 140 | 39 | source_backed 7、unverified 37 |

## 状态分布

| confidence | 卡 |
|---|---|
| `medium` | 8 |
| `low` | 153 |

| evidence_status | 卡 |
|---|---|
| `source_backed` | 39 |
| `unverified` | 122 |

软缺口最多的 8 张（缺口只降 confidence，不是错误）：

| 卡 | 类型 | 软缺口 | confidence |
|---|---|---|---|
| `world-history-a-new-perspective` | publication | 7 | `low` |
| `world-history-roberts` | publication | 7 | `low` |
| `transformations-of-man` | publication | 6 | `low` |
| `mumford` | person | 5 | `low` |
| `potters-wheel-undated` | work | 5 | `low` |
| `plow-6000bp` | work | 4 | `low` |
| `seal-undated` | work | 4 | `low` |
| `sumer` | term | 4 | `low` |

## 字段覆盖

同一字段出现在几张卡上——跨类型共用的字段（如 `time_range`）越多，后面的对照就越省事；只出现一次的字段是这一章的特产。

| 字段 | 卡 | 类型 |
|---|---|---|
| `boundary_note` | 104 | concept、event、group、institution、material、person、place、procedure、taxon、term |
| `title_original` | 57 | publication、work |
| `term_zh` | 50 | term |
| `instance_boundary` | 44 | work |
| `function_use` | 37 | work |
| `characteristics` | 36 | term |
| `date` | 35 | work |
| `format_structure` | 35 | work |
| `time_range` | 35 | term |
| `definition` | 31 | term |
| `significance` | 30 | material、work |
| `medium_material` | 27 | work |
| `visual_features` | 23 | work |
| `distinctions` | 22 | term |
| `modern_name` | 21 | place |
| `period_role` | 20 | place |
| `usage_history` | 20 | term |
| `collection_current` | 16 | work |
| `dimensions` | 16 | work |
| `image_assets` | 15 | work |
| `term_original` | 15 | term |
| `production_context` | 14 | work |
| `translation_note` | 14 | term |
| `bibliographic_boundary` | 13 | publication |
| `design_analysis` | 13 | work |
| `technique` | 13 | work |
| `scope_note` | 12 | term |
| `major_contributions` | 11 | person |
| `name_original` | 10 | person |
| `administrative_context` | 9 | place |
| `occupation` | 9 | person |
| `publication_year` | 9 | publication |
| `applications` | 8 | material |
| `attribution_status` | 8 | work |
| `material_name_zh` | 8 | material |
| `contents` | 7 | publication |
| `relation_to_design` | 7 | place |
| `active_period` | 6 | person |
| `etymology` | 6 | term |
| `publication_place` | 6 | publication |
| `publisher` | 6 | publication |
| `translation_status` | 6 | term |
| `group_name_zh` | 5 | group |
| `properties` | 5 | material |
| `representation` | 5 | group |
| `term_original_language` | 5 | term |
| `contribution_scope` | 4 | person |
| `action_name` | 3 | procedure |
| `behavior_evidence` | 3 | taxon |
| `earliest_use` | 3 | term |
| `existence_range` | 3 | taxon |
| `expertise` | 3 | person |
| `information_encoding` | 3 | work |
| `membership_rule` | 3 | group |
| `taxon_name_zh` | 3 | taxon |
| `volume_issue` | 3 | publication |
| `birth_death` | 2 | person |
| `composition` | 2 | material |
| `development_period` | 2 | material |
| `historical_context` | 2 | procedure |
| `process_steps` | 2 | procedure |
| `purpose` | 2 | procedure |
| `rank` | 2 | taxon |
| `concept_zh` | 1 | concept |
| `constituent_terms` | 1 | concept |
| `constraints` | 1 | material |
| `context` | 1 | concept |
| `core_arguments` | 1 | publication |
| `edition` | 1 | publication |
| `event_zh` | 1 | event |
| `evolution` | 1 | concept |
| `geographic_range` | 1 | taxon |
| `historical_role` | 1 | institution |
| `impact` | 1 | concept |
| `inputs` | 1 | procedure |
| `key_dates` | 1 | event |
| `material_name_original` | 1 | material |
| `nationality` | 1 | person |
| `official_name` | 1 | institution |
| `operating_mechanism` | 1 | procedure |
| `outputs` | 1 | procedure |
| `period` | 1 | concept |
| `period_active` | 1 | group |
| `period_developed` | 1 | procedure |
| `process` | 1 | event |
| `proposition` | 1 | concept |
| `region` | 1 | group |
| `roles` | 1 | procedure |
| `taxon_name_original` | 1 | taxon |
| `taxonomic_debate` | 1 | taxon |

## 关系谓词

| 谓词 | 出边 | 逆谓词 |
|---|---|---|
| `part_of` | 16 | `contains` |
| `uses_procedure` | 15 | `procedure_used_by` |
| `located_at` | 8 | `location_of` |
| `includes_unit` | 7 | `member_of` |
| `associated_person` | 6 | **无** |
| `associated_work` | 6 | **无** |
| `predecessor_of` | 6 | `successor_of` |
| `exemplified_by` | 5 | `instantiates` |
| `instantiates` | 5 | `exemplified_by` |
| `successor_of` | 5 | `predecessor_of` |
| `location_of` | 4 | `located_at` |
| `created_by` | 3 | `creator_of` |
| `derived_from` | 3 | `source_of` |
| `named_after` | 3 | `name_source_of` |
| `source_of` | 3 | `derived_from` |
| `variant_of` | 3 | **无** |
| `associated_institution` | 2 | **无** |
| `contains` | 2 | `member_of` |
| `procedure_used_by` | 2 | `uses_procedure` |
| `author_of` | 1 | `authored_by` |
| `authored_by` | 1 | `author_of` |
| `creator_of` | 1 | `created_by` |
| `discovered_by` | 1 | `discoverer_of` |
| `discoverer_of` | 1 | `discovered_by` |
| `excavated_at` | 1 | `excavation_site_of` |
| `excavation_site_of` | 1 | `excavated_at` |
| `introduced_by` | 1 | `introducer_of` |
| `introducer_of` | 1 | `introduced_by` |
| `name_source_of` | 1 | `named_after` |
| `produced_at` | 1 | `production_site_of` |
| `production_site_of` | 1 | `produced_at` |

## 连接状况

- 出边为 0 的卡：115 张（`a-short-history-of-africa`、`aegean-civilization`、`ahiram`、`art-history`、`assyrians`、`banpo`、`battle-of-kadesh-bce1274`、`bevelled-rim-bowls`、`bireme-undated`、`book-of-the-dead-undated`、`book-undated`、`bronze`、`bronze-script`、`byblos`、`cambridgeshire`、`carthage`、`ch02-fig01-bce4500`、`ch02-fig02-bce0400`、`ch02-fig04-bce0560`、`ch02-fig05-bce0400`、`ch02-fig06-bce1000`、`ch02-fig07-bce1333`、`ch02-fig08-bce2500`、`ch02-fig09-bce2400`、`ch02-fig10-bce1600`、`ch02-fig11-undated`、`chariot-undated`、`cheops`、`chinese-arts-and-crafts`、`chinese-characters`、`cishan-culture`、`city-state`、`coin-undated`、`cornwall`、`croesus`、`cycladic`、`cylinder-seal-bce3400`、`cyrus-the-great`、`dawenkou-culture`、`demotic`、`ding-undated`、`egypt`、`egyptian-dynasties`、`egyptian-furniture-undated`、`egyptian-hieroglyphs`、`erligang-culture`、`erlitou-culture`、`erlitou-formation-chinese-civilization`、`fertile-crescent`、`furniture-a-concise-history`、`glass`、`glass-blowing`、`glass-vessel-bce1500`、`gui-undated`、`guwen`、`harappa`、`harappan-culture`、`harvester-vase-bce1500`、`hetepheres`、`hieratic`、`hittites`、`indus-valley-civilization`、`iron`、`iron-in-sub-saharan-africa`、`isleham`、`kamares-ware-bce2000`、`kaogongji`、`knossos`、`lacquerware-undated`、`large-seal-script`、`linear-a`、`linear-b`、`longshan-culture`、`lydia`、`minoan-civilization`、`mohenjo-daro`、`mycenaean`、`mycenaean-dagger-bce1500`、`northern-wales`、`olmec`、`oracle-bone-script`、`papyrus`、`peiligang-culture`、`persians`、`phoenicia`、`phoenician-alphabet`、`phoenicians`、`piece-mold-casting`、`plow-6000bp`、`potters-wheel-undated`、`qin-dynasty`、`regular-script`、`sarah-allan`、`scandinavia`、`seal-undated`、`shang-dynasty`、`small-seal-script`、`soapstone`、`taotie`、`technology-in-the-ancient-world`、`the-visual-arts-a-history`、`trireme-undated`、`tutankhamen`、`tutankhamen-throne-undated`、`tyrian-purple`、`ubaid`、`urnfield-culture`、`uruk`、`wheeled-vehicle-bce3500`、`world-history-a-new-perspective`、`world-history-roberts`、`writing-brush-undated`、`xia-dynasty`、`yangshao-culture`、`zhou-dynasty`）
- 指向已建卡：96 条
- 指向未建卡：20 条（标「待建」20 条，未标但无卡 **0 条**）
- 未建端点的提及次数：石器的打磨与抛光×5、陶器制作×3、Mode 5 细石器工艺×1、两面对称打制×1、丹麦×1、制陶×1、圣阿舍利×1、复合工具装柄×1、奥瑞纳克村×1、文献综述所述岩画传统×1、木材削制与塑形×1、玛卡龚杜雷×1、精制岩心打片×1、阿杰尔高原×1

## 查法

```
python index.py -q 三时代
python index.py -q 手斧 打磨 --top 5
python index.py -q "Lewis Mumford" --json
```
