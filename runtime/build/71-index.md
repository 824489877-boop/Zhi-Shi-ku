# 71 索引报表（第 1 章 · 45 张卡）

生成物：改卡片或 `step6` 输入后重跑 `python index.py`。这份报表只回答「库里有什么、在哪、覆盖到哪」，不判断内容对错。

## 规模

| 项 | 数 |
|---|---|
| 卡片 | 220 |
| 陈述 | 1240 |
| 证据行 | 377 |
| 关系边 | 140 |
| 索引词 | 14587 |

## 类型分布

| 类型 | 卡 | 陈述 | 证据 | 关系边 | 状态 |
|---|---|---|---|---|---|
| concept | 2 | 13 | 11 | 2 | source_backed 1、unverified 1 |
| event | 1 | 4 | 0 | 0 | unverified 1 |
| group | 9 | 39 | 5 | 1 | source_backed 1、unverified 8 |
| institution | 1 | 3 | 3 | 2 | source_backed 1 |
| material | 9 | 40 | 14 | 5 | source_backed 2、unverified 7 |
| person | 22 | 99 | 27 | 13 | source_backed 4、unverified 18 |
| place | 26 | 97 | 27 | 17 | source_backed 5、unverified 21 |
| procedure | 5 | 26 | 9 | 2 | source_backed 1、unverified 4 |
| publication | 16 | 70 | 7 | 4 | source_backed 3、unverified 13 |
| taxon | 3 | 17 | 16 | 6 | source_backed 3 |
| term | 61 | 360 | 118 | 42 | source_backed 11、unverified 50 |
| work | 65 | 472 | 140 | 46 | source_backed 7、unverified 58 |

## 状态分布

| confidence | 卡 |
|---|---|
| `medium` | 8 |
| `low` | 212 |

| evidence_status | 卡 |
|---|---|
| `source_backed` | 39 |
| `unverified` | 181 |

软缺口最多的 8 张（缺口只降 confidence，不是错误）：

| 卡 | 类型 | 软缺口 | confidence |
|---|---|---|---|
| `aeolipile-undated` | work | 11 | `low` |
| `greek-trireme-undated` | work | 11 | `low` |
| `roman-water-mill-undated` | work | 11 | `low` |
| `amphora-undated` | work | 10 | `low` |
| `automatic-wine-dispenser-undated` | work | 10 | `low` |
| `capitalis-rustica-undated` | work | 10 | `low` |
| `invention-as-design` | concept | 10 | `low` |
| `kismos-undated` | work | 10 | `low` |

## 字段覆盖

同一字段出现在几张卡上——跨类型共用的字段（如 `time_range`）越多，后面的对照就越省事；只出现一次的字段是这一章的特产。

| 字段 | 卡 | 类型 |
|---|---|---|
| `boundary_note` | 106 | concept、event、group、institution、material、person、place、procedure、taxon、term |
| `term_zh` | 73 | concept、group、material、place、procedure、term、work |
| `title_original` | 60 | publication、work |
| `function_use` | 49 | place、procedure、term、work |
| `instance_boundary` | 44 | work |
| `date` | 41 | place、work |
| `format_structure` | 41 | work |
| `characteristics` | 39 | term |
| `time_range` | 39 | place、term |
| `significance` | 36 | material、person、procedure、term、work |
| `definition` | 35 | concept、term |
| `medium_material` | 33 | work |
| `term_original` | 33 | group、term、work |
| `distinctions` | 30 | concept、person、term、work |
| `visual_features` | 27 | work |
| `usage_history` | 22 | procedure、term |
| `historical_context` | 21 | group、person、place、procedure、term、work |
| `modern_name` | 21 | place |
| `period_role` | 20 | place |
| `occupation` | 19 | group、person |
| `technique` | 17 | material、procedure、work |
| `collection_current` | 16 | work |
| `dimensions` | 16 | work |
| `major_contributions` | 16 | person |
| `name_zh` | 16 | group、person、place |
| `production_context` | 16 | work |
| `image_assets` | 15 | work |
| `scope_note` | 15 | concept、publication、term |
| `design_analysis` | 14 | work |
| `translation_note` | 14 | term |
| `bibliographic_boundary` | 13 | publication |
| `object_type` | 12 | work |
| `includes_unit` | 11 | group、term |
| `active_period` | 10 | person |
| `applications` | 10 | material、publication、work |
| `name_original` | 10 | person |
| `administrative_context` | 9 | place |
| `material_name_zh` | 9 | material |
| `publication_year` | 9 | publication |
| `attribution_status` | 8 | work |
| `contents` | 8 | publication |
| `development_period` | 8 | material、procedure、term、work |
| `text_author_of` | 8 | person、publication、work |
| `etymology` | 7 | place、term |
| `relation_to_design` | 7 | place |
| `publication_place` | 6 | publication |
| `publisher` | 6 | publication |
| `translation_status` | 6 | term |
| `group_name_zh` | 5 | group |
| `operating_mechanism` | 5 | procedure、work |
| `properties` | 5 | material |
| `representation` | 5 | group |
| `term_original_language` | 5 | term |
| `activity` | 4 | group、person |
| `contribution_scope` | 4 | person |
| `derived_from` | 4 | term、work |
| `membership_rule` | 4 | group、term |
| `action_name` | 3 | procedure |
| `archaeological_findings` | 3 | place、term |
| `behavior_evidence` | 3 | taxon |
| `earliest_use` | 3 | term |
| `existence_range` | 3 | taxon |
| `expertise` | 3 | person |
| `geographic_range` | 3 | taxon、term |
| `information_encoding` | 3 | work |
| `process_steps` | 3 | group、procedure |
| `purpose` | 3 | procedure、work |
| `taxon_name_zh` | 3 | taxon |
| `volume_issue` | 3 | publication |
| `alias` | 2 | term、work |
| `associated_work` | 2 | person |
| `birth_death` | 2 | person |
| `composition` | 2 | material |
| `core_arguments` | 2 | publication |
| `examples` | 2 | concept、work |
| `located_at` | 2 | person、work |
| `outputs` | 2 | procedure |
| `rank` | 2 | taxon |
| `role_description` | 2 | person |
| `source_of` | 2 | work |
| `taxonomic_debate` | 2 | taxon、work |
| `concept_zh` | 1 | concept |
| `constituent_terms` | 1 | concept |
| `constraints` | 1 | material |
| `context` | 1 | concept |
| `disambiguation_note` | 1 | publication |
| `edition` | 1 | publication |
| `event` | 1 | place |
| `event_zh` | 1 | event |
| `evolution` | 1 | concept |
| `excavated_at` | 1 | work |
| `exemplified_by` | 1 | work |
| `exports` | 1 | term |
| `historical_role` | 1 | institution |
| `impact` | 1 | concept |
| `inputs` | 1 | procedure |
| `key_dates` | 1 | event |
| `limitations` | 1 | work |
| `location` | 1 | term |
| `material_name_original` | 1 | material |
| `member_of` | 1 | group |
| `name_authority_for` | 1 | person |
| `nationality` | 1 | person |
| `official_name` | 1 | institution |
| `period` | 1 | concept |
| `period_active` | 1 | group |
| `period_developed` | 1 | procedure |
| `precedent` | 1 | work |
| `process` | 1 | event |
| `proposition` | 1 | concept |
| `region` | 1 | group |
| `renamed_from` | 1 | place |
| `roles` | 1 | procedure |
| `scene_of` | 1 | work |
| `successor` | 1 | term |
| `symbolism` | 1 | work |
| `taxon_name_original` | 1 | taxon |
| `technological_context` | 1 | group |
| `visualized_in` | 1 | work |

## 关系谓词

| 谓词 | 出边 | 逆谓词 |
|---|---|---|
| `part_of` | 16 | `contains` |
| `uses_procedure` | 15 | `procedure_used_by` |
| `includes_unit` | 8 | `member_of` |
| `located_at` | 8 | `location_of` |
| `associated_person` | 6 | **无** |
| `associated_work` | 6 | **无** |
| `created_by` | 6 | `creator_of` |
| `predecessor_of` | 6 | `successor_of` |
| `successor_of` | 6 | `predecessor_of` |
| `exemplified_by` | 5 | `instantiates` |
| `instantiates` | 5 | `exemplified_by` |
| `source_of` | 5 | `derived_from` |
| `authored_by` | 4 | `author_of` |
| `creator_of` | 4 | `created_by` |
| `location_of` | 4 | `located_at` |
| `named_after` | 4 | `name_source_of` |
| `author_of` | 3 | `authored_by` |
| `derived_from` | 3 | `source_of` |
| `variant_of` | 3 | **无** |
| `associated_institution` | 2 | **无** |
| `contains` | 2 | `member_of` |
| `host_of` | 2 | `hosted_by` |
| `procedure_used_by` | 2 | `uses_procedure` |
| `renamed_from` | 2 | **无** |
| `contributed_by` | 1 | `contributor_to` |
| `discovered_by` | 1 | `discoverer_of` |
| `discoverer_of` | 1 | `discovered_by` |
| `excavated_at` | 1 | `excavation_site_of` |
| `excavation_site_of` | 1 | `excavated_at` |
| `introduced_by` | 1 | `introducer_of` |
| `introducer_of` | 1 | `introduced_by` |
| `member_of` | 1 | `contains` |
| `name_source_of` | 1 | `named_after` |
| `occurred_at` | 1 | `scene_of` |
| `produced_at` | 1 | `production_site_of` |
| `production_site_of` | 1 | `produced_at` |
| `visualized_in` | 1 | `visualizes` |

## 连接状况

- 出边为 0 的卡：154 张（`a-short-history-of-africa`、`adam-lucas`、`aegean-civilization`、`ahiram`、`amphora-undated`、`archimedes`、`art-history`、`assyrians`、`banpo`、`battle-of-kadesh-bce1274`、`bevelled-rim-bowls`、`bireme-undated`、`book-of-the-dead-undated`、`book-undated`、`bronze`、`bronze-script`、`byblos`、`byzas`、`cambridgeshire`、`capitalis-rustica-undated`、`carthage`、`celts`、`ch02-fig01-bce4500`、`ch02-fig02-bce0400`、`ch02-fig04-bce0560`、`ch02-fig05-bce0400`、`ch02-fig06-bce1000`、`ch02-fig07-bce1333`、`ch02-fig08-bce2500`、`ch02-fig09-bce2400`、`ch02-fig10-bce1600`、`ch02-fig11-undated`、`chariot-undated`、`cheops`、`chinese-arts-and-crafts`、`chinese-characters`、`cishan-culture`、`city-state`、`coin-undated`、`constantine`、`cornwall`、`croesus`、`crosby-garret-helmet-undated`、`ctesibius`、`cumaean-alphabet`、`cycladic`、`cylinder-seal-bce3400`、`cyrus-the-great`、`dawenkou-culture`、`demotic`、`ding-undated`、`egypt`、`egyptian-dynasties`、`egyptian-furniture-undated`、`egyptian-hieroglyphs`、`erligang-culture`、`erlitou-culture`、`erlitou-formation-chinese-civilization`、`euphronios`、`exekias`、`fertile-crescent`、`furniture-a-concise-history`、`glass`、`glass-blowing`、`glass-vessel-bce1500`、`glassblowing-undated`、`goths`、`greek-alphabet`、`greek-siege-engines`、`greek-trireme-undated`、`gui-undated`、`gundestrup-cauldron-undated`、`guwen`、`hallstatt`、`harappa`、`harappan-culture`、`harvester-vase-bce1500`、`hetepheres`、`hieratic`、`hittites`、`indus-valley-civilization`、`invention-as-design`、`iron`、`iron-in-sub-saharan-africa`、`isleham`、`kamares-ware-bce2000`、`kaogongji`、`kismos-undated`、`knossos`、`la-tene`、`lacquerware-undated`、`large-seal-script`、`libelli-undated`、`linear-a`、`linear-b`、`longshan-culture`、`lydia`、`migration-period`、`minoan-civilization`、`mohenjo-daro`、`mycenaean`、`mycenaean-dagger-bce1500`、`northern-wales`、`olmec`、`oracle-bone-script`、`ordinator`、`papyrus`、`parthenon-undated`、`peiligang-culture`、`persians`、`phoenicia`、`phoenician-alphabet`、`phoenicians`、`piece-mold-casting`、`plow-6000bp`、`portland-vase-0025`、`potters-wheel-undated`、`qin-dynasty`、`red-figure-undated`、`regular-script`、`roman-catapults`、`roman-legal-system`、`roman-shop-signs-undated`、`roman-square-capitals-undated`、`sarah-allan`、`scandinavia`、`seal-undated`、`sella-curulis-undated`、`shang-dynasty`、`slip-undated`、`small-seal-script`、`soapstone`、`star-and-crescent-undated`、`taotie`、`technology-in-the-ancient-world`、`the-visual-arts-a-history`、`trireme-undated`、`tutankhamen`、`tutankhamen-throne-undated`、`tyrian-purple`、`ubaid`、`uncials-undated`、`urnfield-culture`、`uruk`、`vandals-franks-huns`、`vesuvius`、`wheeled-vehicle-bce3500`、`world-history-a-new-perspective`、`world-history-roberts`、`writing-brush-undated`、`x-fold-chair-undated`、`xia-dynasty`、`yangshao-culture`、`zhou-dynasty`）
- 指向已建卡：120 条
- 指向未建卡：20 条（标「待建」20 条，未标但无卡 **0 条**）
- 未建端点的提及次数：石器的打磨与抛光×5、陶器制作×3、Mode 5 细石器工艺×1、两面对称打制×1、丹麦×1、制陶×1、圣阿舍利×1、复合工具装柄×1、奥瑞纳克村×1、文献综述所述岩画传统×1、木材削制与塑形×1、玛卡龚杜雷×1、精制岩心打片×1、阿杰尔高原×1

## 查法

```
python index.py -q 三时代
python index.py -q 手斧 打磨 --top 5
python index.py -q "Lewis Mumford" --json
```
