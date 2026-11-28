# 71 索引报表（第 1 章 · 45 张卡）

生成物：改卡片或 `step6` 输入后重跑 `python index.py`。这份报表只回答「库里有什么、在哪、覆盖到哪」，不判断内容对错。

## 规模

| 项 | 数 |
|---|---|
| 卡片 | 83 |
| 陈述 | 605 |
| 证据行 | 377 |
| 关系边 | 116 |
| 索引词 | 8464 |

## 类型分布

| 类型 | 卡 | 陈述 | 证据 | 关系边 | 状态 |
|---|---|---|---|---|---|
| concept | 1 | 8 | 11 | 2 | source_backed 1 |
| event | 1 | 4 | 0 | 0 | unverified 1 |
| group | 5 | 20 | 5 | 1 | source_backed 1、unverified 4 |
| institution | 1 | 3 | 3 | 2 | source_backed 1 |
| material | 5 | 24 | 14 | 5 | source_backed 2、unverified 3 |
| person | 7 | 40 | 27 | 8 | source_backed 4、unverified 3 |
| place | 11 | 45 | 27 | 11 | source_backed 5、unverified 6 |
| procedure | 2 | 12 | 9 | 2 | source_backed 1、unverified 1 |
| publication | 3 | 7 | 7 | 1 | source_backed 3 |
| taxon | 3 | 17 | 16 | 6 | source_backed 3 |
| term | 17 | 159 | 118 | 39 | source_backed 11、unverified 6 |
| work | 27 | 266 | 140 | 39 | source_backed 7、unverified 20 |

## 状态分布

| confidence | 卡 |
|---|---|
| `medium` | 8 |
| `low` | 75 |

| evidence_status | 卡 |
|---|---|
| `source_backed` | 39 |
| `unverified` | 44 |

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
| `boundary_note` | 53 | concept、event、group、institution、material、person、place、procedure、taxon、term |
| `title_original` | 30 | publication、work |
| `instance_boundary` | 27 | work |
| `date` | 26 | work |
| `function_use` | 26 | work |
| `format_structure` | 23 | work |
| `significance` | 21 | material、work |
| `medium_material` | 19 | work |
| `visual_features` | 18 | work |
| `characteristics` | 17 | term |
| `term_zh` | 17 | term |
| `distinctions` | 16 | term |
| `definition` | 15 | term |
| `usage_history` | 15 | term |
| `design_analysis` | 13 | work |
| `technique` | 13 | work |
| `translation_note` | 13 | term |
| `production_context` | 12 | work |
| `collection_current` | 11 | work |
| `dimensions` | 11 | work |
| `modern_name` | 11 | place |
| `scope_note` | 11 | term |
| `time_range` | 11 | term |
| `image_assets` | 10 | work |
| `period_role` | 10 | place |
| `term_original` | 9 | term |
| `administrative_context` | 8 | place |
| `attribution_status` | 8 | work |
| `major_contributions` | 7 | person |
| `name_original` | 6 | person |
| `translation_status` | 6 | term |
| `active_period` | 5 | person |
| `applications` | 5 | material |
| `group_name_zh` | 5 | group |
| `material_name_zh` | 5 | material |
| `occupation` | 5 | person |
| `relation_to_design` | 5 | place |
| `representation` | 5 | group |
| `term_original_language` | 5 | term |
| `contribution_scope` | 4 | person |
| `etymology` | 4 | term |
| `behavior_evidence` | 3 | taxon |
| `bibliographic_boundary` | 3 | publication |
| `earliest_use` | 3 | term |
| `existence_range` | 3 | taxon |
| `expertise` | 3 | person |
| `information_encoding` | 3 | work |
| `membership_rule` | 3 | group |
| `properties` | 3 | material |
| `taxon_name_zh` | 3 | taxon |
| `action_name` | 2 | procedure |
| `birth_death` | 2 | person |
| `development_period` | 2 | material |
| `rank` | 2 | taxon |
| `composition` | 1 | material |
| `concept_zh` | 1 | concept |
| `constituent_terms` | 1 | concept |
| `constraints` | 1 | material |
| `context` | 1 | concept |
| `core_arguments` | 1 | publication |
| `event_zh` | 1 | event |
| `evolution` | 1 | concept |
| `geographic_range` | 1 | taxon |
| `historical_context` | 1 | procedure |
| `historical_role` | 1 | institution |
| `impact` | 1 | concept |
| `inputs` | 1 | procedure |
| `key_dates` | 1 | event |
| `nationality` | 1 | person |
| `official_name` | 1 | institution |
| `operating_mechanism` | 1 | procedure |
| `outputs` | 1 | procedure |
| `period` | 1 | concept |
| `period_active` | 1 | group |
| `period_developed` | 1 | procedure |
| `process` | 1 | event |
| `process_steps` | 1 | procedure |
| `proposition` | 1 | concept |
| `purpose` | 1 | procedure |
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

- 出边为 0 的卡：37 张（`ahiram`、`assyrians`、`battle-of-kadesh-bce1274`、`bireme-undated`、`bronze`、`byblos`、`carthage`、`ch02-fig01-bce4500`、`ch02-fig02-bce0400`、`ch02-fig04-bce0560`、`ch02-fig05-bce0400`、`ch02-fig06-bce1000`、`chariot-undated`、`city-state`、`coin-undated`、`croesus`、`cylinder-seal-bce3400`、`cyrus-the-great`、`fertile-crescent`、`glass-blowing`、`hittites`、`iron`、`lydia`、`persians`、`phoenicia`、`phoenician-alphabet`、`phoenicians`、`plow-6000bp`、`potters-wheel-undated`、`seal-undated`、`trireme-undated`、`tyrian-purple`、`ubaid`、`uruk`、`wheeled-vehicle-bce3500`、`world-history-a-new-perspective`、`world-history-roberts`）
- 指向已建卡：96 条
- 指向未建卡：20 条（标「待建」20 条，未标但无卡 **0 条**）
- 未建端点的提及次数：石器的打磨与抛光×5、陶器制作×3、Mode 5 细石器工艺×1、两面对称打制×1、丹麦×1、制陶×1、圣阿舍利×1、复合工具装柄×1、奥瑞纳克村×1、文献综述所述岩画传统×1、木材削制与塑形×1、玛卡龚杜雷×1、精制岩心打片×1、阿杰尔高原×1

## 查法

```
python index.py -q 三时代
python index.py -q 手斧 打磨 --top 5
python index.py -q "Lewis Mumford" --json
```
