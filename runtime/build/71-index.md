# 71 索引报表（第 1 章 · 45 张卡）

生成物：改卡片或 `step6` 输入后重跑 `python index.py`。这份报表只回答「库里有什么、在哪、覆盖到哪」，不判断内容对错。

## 规模

| 项 | 数 |
|---|---|
| 卡片 | 1552 |
| 陈述 | 6101 |
| 证据行 | 6020 |
| 关系边 | 171 |
| 索引词 | 45298 |

## 类型分布

| 类型 | 卡 | 陈述 | 证据 | 关系边 | 状态 |
|---|---|---|---|---|---|
| concept | 2 | 13 | 16 | 2 | source_backed 2 |
| event | 4 | 10 | 10 | 0 | source_backed 3、unverified 1 |
| group | 23 | 81 | 82 | 1 | source_backed 18、unverified 5 |
| institution | 370 | 1456 | 1456 | 2 | source_backed 329、unverified 41 |
| material | 12 | 48 | 49 | 5 | source_backed 6、unverified 6 |
| movement | 50 | 198 | 198 | 0 | source_backed 47、unverified 3 |
| person | 500 | 1798 | 1798 | 19 | source_backed 448、unverified 52 |
| place | 42 | 145 | 146 | 19 | source_backed 26、unverified 16 |
| procedure | 20 | 79 | 79 | 2 | source_backed 16、unverified 4 |
| publication | 339 | 1275 | 1275 | 6 | source_backed 273、unverified 66 |
| taxon | 3 | 17 | 16 | 9 | source_backed 3 |
| term | 85 | 411 | 402 | 53 | source_backed 46、unverified 39 |
| work | 102 | 570 | 493 | 53 | source_backed 60、unverified 42 |

## 状态分布

| confidence | 卡 |
|---|---|
| `medium` | 8 |
| `low` | 1544 |

| evidence_status | 卡 |
|---|---|
| `source_backed` | 1277 |
| `unverified` | 275 |

软缺口最多的 8 张（缺口只降 confidence，不是错误）：

| 卡 | 类型 | 软缺口 | confidence |
|---|---|---|---|
| `aeolipile-undated` | work | 11 | `low` |
| `greek-trireme-undated` | work | 11 | `low` |
| `roman-water-mill-undated` | work | 11 | `low` |
| `amphora-undated` | work | 10 | `low` |
| `automatic-wine-dispenser-undated` | work | 10 | `low` |
| `blue-and-white-undated` | work | 10 | `low` |
| `breast-harness-undated` | work | 10 | `low` |
| `capitalis-rustica-undated` | work | 10 | `low` |

## 字段覆盖

同一字段出现在几张卡上——跨类型共用的字段（如 `time_range`）越多，后面的对照就越省事；只出现一次的字段是这一章的特产。

| 字段 | 卡 | 类型 |
|---|---|---|
| `contribution_scope` | 993 | person |
| `organizational_scope` | 699 | institution |
| `contents` | 625 | publication |
| `occupation` | 488 | group、person |
| `functions` | 330 | institution |
| `publication_year` | 290 | publication |
| `bibliographic_boundary` | 287 | publication |
| `birth_death` | 243 | person |
| `products_services` | 176 | institution |
| `founded` | 151 | institution |
| `defining_claims` | 144 | movement |
| `boundary_note` | 106 | concept、event、group、institution、material、person、place、procedure、taxon、term |
| `historical_role` | 98 | institution |
| `term_zh` | 73 | concept、group、material、place、procedure、term、work |
| `design_analysis` | 67 | work |
| `title_original` | 60 | publication、work |
| `date` | 59 | place、work |
| `function_use` | 56 | place、procedure、term、work |
| `historical_context` | 55 | group、person、place、procedure、term、work |
| `definition` | 52 | concept、term |
| `time_range` | 52 | place、term |
| `period_role` | 50 | place |
| `format_structure` | 48 | work |
| `medium_material` | 45 | work |
| `instance_boundary` | 44 | work |
| `characteristics` | 41 | term |
| `period` | 41 | concept、movement |
| `significance` | 38 | material、person、procedure、term、work |
| `core_arguments` | 35 | publication |
| `term_original` | 33 | group、term、work |
| `scope_note` | 32 | concept、publication、term |
| `distinctions` | 30 | concept、person、term、work |
| `visual_features` | 27 | work |
| `usage_history` | 23 | procedure、term |
| `composition_scale` | 21 | group |
| `modern_name` | 21 | place |
| `membership_rule` | 18 | group、term |
| `technique` | 17 | material、procedure、work |
| `collection_current` | 16 | work |
| `dimensions` | 16 | work |
| `major_contributions` | 16 | person |
| `name_zh` | 16 | group、person、place |
| `production_context` | 16 | work |
| `image_assets` | 15 | work |
| `diffusion` | 14 | movement |
| `period_developed` | 14 | procedure |
| `relation_to_design` | 14 | place |
| `translation_note` | 14 | term |
| `object_type` | 12 | work |
| `includes_unit` | 11 | group、term |
| `properties` | 11 | material |
| `spatial_scope` | 11 | place |
| `active_period` | 10 | person |
| `applications` | 10 | material、publication、work |
| `name_original` | 10 | person |
| `administrative_context` | 9 | place |
| `development_period` | 9 | material、procedure、term、work |
| `material_name_zh` | 9 | material |
| `attribution_status` | 8 | work |
| `period_active` | 8 | group |
| `process_steps` | 8 | group、procedure |
| `text_author_of` | 8 | person、publication、work |
| `etymology` | 7 | place、term |
| `process` | 6 | event |
| `publication_place` | 6 | publication |
| `publisher` | 6 | publication |
| `translation_status` | 6 | term |
| `group_name_zh` | 5 | group |
| `operating_mechanism` | 5 | procedure、work |
| `representation` | 5 | group |
| `term_original_language` | 5 | term |
| `activity` | 4 | group、person |
| `derived_from` | 4 | term、work |
| `action_name` | 3 | procedure |
| `archaeological_findings` | 3 | place、term |
| `behavior_evidence` | 3 | taxon |
| `composition` | 3 | material |
| `earliest_use` | 3 | term |
| `existence_range` | 3 | taxon |
| `expertise` | 3 | person |
| `geographic_range` | 3 | taxon、term |
| `information_encoding` | 3 | work |
| `outputs` | 3 | procedure |
| `purpose` | 3 | procedure、work |
| `taxon_name_zh` | 3 | taxon |
| `volume_issue` | 3 | publication |
| `alias` | 2 | term、work |
| `associated_work` | 2 | person |
| `examples` | 2 | concept、work |
| `located_at` | 2 | person、work |
| `rank` | 2 | taxon |
| `role_description` | 2 | person |
| `source_of` | 2 | work |
| `taxonomic_debate` | 2 | taxon、work |
| `concept_zh` | 1 | concept |
| `constituent_terms` | 1 | concept |
| `constraints` | 1 | material |
| `context` | 1 | concept |
| `date_range` | 1 | event |
| `disambiguation_note` | 1 | publication |
| `edition` | 1 | publication |
| `event` | 1 | place |
| `event_zh` | 1 | event |
| `evolution` | 1 | concept |
| `excavated_at` | 1 | work |
| `exemplified_by` | 1 | work |
| `exports` | 1 | term |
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
| `precedent` | 1 | work |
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
| `contains` | 9 | `member_of` |
| `includes_unit` | 8 | `member_of` |
| `located_at` | 8 | `location_of` |
| `created_by` | 7 | `creator_of` |
| `creator_of` | 7 | `created_by` |
| `exemplified_by` | 7 | `instantiates` |
| `instantiates` | 7 | `exemplified_by` |
| `predecessor_of` | 7 | `successor_of` |
| `successor_of` | 7 | `predecessor_of` |
| `associated_person` | 6 | `associated_person` |
| `associated_work` | 6 | `associated_work` |
| `location_of` | 6 | `located_at` |
| `variant_of` | 6 | `variant_of` |
| `author_of` | 5 | `authored_by` |
| `authored_by` | 5 | `author_of` |
| `derived_from` | 5 | `source_of` |
| `source_of` | 5 | `derived_from` |
| `named_after` | 4 | `name_source_of` |
| `associated_institution` | 2 | `associated_institution` |
| `host_of` | 2 | `hosted_by` |
| `hosted_by` | 2 | `host_of` |
| `name_source_of` | 2 | `named_after` |
| `procedure_used_by` | 2 | `uses_procedure` |
| `contributed_by` | 1 | `contributor_to` |
| `contributor_to` | 1 | `contributed_by` |
| `discovered_by` | 1 | `discoverer_of` |
| `discoverer_of` | 1 | `discovered_by` |
| `excavated_at` | 1 | `excavation_site_of` |
| `excavation_site_of` | 1 | `excavated_at` |
| `illustrated_by` | 1 | `illustrator_of` |
| `illustrator_of` | 1 | `illustrated_by` |
| `introduced_by` | 1 | `introducer_of` |
| `introducer_of` | 1 | `introduced_by` |
| `member_of` | 1 | `contains` |
| `produced_at` | 1 | `production_site_of` |
| `production_site_of` | 1 | `produced_at` |
| `renamed_from` | 1 | `renamed_to` |
| `renamed_to` | 1 | `renamed_from` |

## 连接状况

- 出边为 0 的卡：1481 张（`a-h-reed`、`a-h-robson`、`a-m-cassandre`、`a-r`、`a-short-history-of-africa`、`abdulhamid-ii`、`abeceda`、`abo`、`academia-de-bellas-artes`、`achimota-college`、`adalberto-libera`、`adam-lucas-2`、`adam-smith`、`adolf-loos`、`adolf-meyer`、`adrian-feint`、`aeg-2`、`aegean-civilization`、`agit-porcelain`、`ahiram`、`ahora`、`aino`、`ainu`、`aircraft-design-bureau`、`akbar`、`akbar-2`、`al-buffet-della-stazione`、`al-misr`、`albarello-undated`、`alco`、`aldine`、`alexander-graham-bell`、`alexander-graham-bell-2`、`alexander-rodchenko-3`、`alexander-rodchenko-6`、`alexander-rodchenko-7`、`alexei-gan`、`alfonse-mucha`、`alfred-a-knopf`、`alfred-h-barr-jr`、`algonquin`、`ali-yusuf-2`、`all-union-polygraphic-exhibition`、`allies`、`almoravid`、`alphonse-mucha`、`alphonse-mucha-2`、`alvar-aalto-2`、`amphora-undated`、`amsterdam-school`、`anglo-japanese`、`ann-lee`、`ann-swainson`、`anta`、`anton-lavinsky`、`apprentice`、`aquitania-2`、`arabia`、`arabia-2`、`arabic-calligraphy`、`aramaic`、`archimedes`、`arieh-el-hanani`、`ark`、`arkitekten`、`arkitekten-2`、`arno`、`ars-publicidad`、`arsenal`、`art-deco`、`art-deco-2`、`art-history`、`art-manufactures`、`art-movement`、`art-nouveau`、`art-nouveau-2`、`art-workers-guild`、`arte-e-letras`、`arte-moderno`、`artemis-yagou`、`arts-and-crafts`、`arts-and-crafts-exhibition-society`、`ashbee`、`ashbee-2`、`ashbee-3`、`ashbee-4`、`ashley-havinden`、`ashoka`、`assyrians`、`aston-martin`、`atakebune`、`atelier-martine`、`atf-2`、`aubrey-beardsley`、`aubrey-beardsley-7`、`audac`、`augsburg`、`auriol`、`austen`、`austin7`、`austral`、`austral-undated`、`australian`、`australian-art`、`austro-hungarian-empire`、`autarky`、`aux-trois-quartiers`、`aztecs`、`baburao-painter`、`balla`、`ballista-undated`、`banpo`、`bantu`、`bantu-2`、`baroque-and-rococo`、`bassett-gray`、`bat`、`bathhouse`、`battle-of-kadesh-bce1274`、`bauhaus-2`、`bayer`、`bayezid-ii`、`beggarstaff-brothers`、`beggarstaff-brothers-4`、`beirut`、`belle-epoque`、`bellifortis`、`berber`、`best`、`bevelled-rim-bowls`、`bida`、`biedermeier`、`biedermeier-2`、`big-bertha`、`binnenhuis-2`、`biomechanics-undated`、`birdwood`、`bireme-undated`、`birmingham`、`black-square`、`blast`、`blok`、`blue-and-white-undated`、`blue-rider`、`bmw`、`boggeri`、`bohemia`、`book-of-the-dead-undated`、`book-undated`、`booker-t-washington`、`booker-t-washington-2`、`booker-t-washington-3`、`booker-t-washington-4`、`booker-t-washington-5`、`boris-schatz`、`boris-schatz-2`、`boris-schatz-3`、`bottle-of-suze`、`brahmi`、`breast-harness-undated`、`bremen-baroque`、`british-petroleum`、`broders`、`bronze`、`bronze-script`、`bruno-munari`、`bruno-munari-2`、`bruno-paul`、`bruno-paul-2`、`bruno-paul-4`、`bucolica`、`budapest-museum-of-applied-art`、`burg-giebichenstein-in-halle`、`byblos`、`c-f-a-voysey`、`cabaret-voltaire`、`cadillac`、`calkins-holden`、`calligramme`、`cambridgeshire`、`campari`、`campari-2`、`campo-grafico`、`canadian-handicrafts-guild`、`canadian-national-railways`、`canadian-pacific`、`canadian-pacific-railroad`、`candace-wheeler`、`cape-colony`、`capitalis-rustica-undated`、`caravel`、`caribbean`、`carioca`、`carrack`、`carteles`、`carthage`、`carwardine-undated`、`cassone`、`catalonia`、`cathedral-crusade`、`cav`、`cbs`、`cca`、`cecil-r-hall`、`celts`、`centenary-of-independence`、`central-powers`、`central-school-of-arts-and-crafts`、`century-furniture-company`、`century-guild`、`ch02-fig01-bce4500`、`ch02-fig02-bce0400`、`ch02-fig04-bce0560`、`ch02-fig05-bce0400`、`ch02-fig06-bce1000`、`ch02-fig07-bce1333`、`ch02-fig08-bce2500`、`ch02-fig09-bce2400`、`ch02-fig10-bce1600`、`ch02-fig11-undated`、`ch04-ku-1ae1169a`、`ch04-ku-2122c973`、`ch04-ku-dcc1eb54`、`ch04-ku-e2a5ac7d`、`ch05-ku-4b9aae71`、`ch05-ku-4cf1517c`、`ch05-ku-9b53183e`、`ch05-ku-b5caa3e7`、`ch06-ku-1b41aa8f`、`ch06-ku-92d9d8eb`、`ch06-ku-9dc4edfd`、`ch06-ku-cd2b1c51`、`ch06-ku-df440fd6`、`ch06-ku-fb85f7c7`、`ch07-ku-390bbe3e`、`ch07-ku-9a8d4f19`、`ch07-ku-9e4e8167`、`ch08-ku-406c55fc`、`ch08-ku-a101c1a1`、`ch08-ku-ad6ffa9d`、`ch09-ku-3fb60420`、`ch09-ku-40887586`、`ch09-ku-603b4194`、`ch09-ku-6dc25f71`、`ch09-ku-bfbd1f9d`、`ch09-ku-c6abd1ba`、`ch10-ku-0fef0cda`、`ch10-ku-8b6bbe07`、`ch10-ku-a80eda8c`、`ch10-ku-bd726261`、`ch10-ku-c519c7ba`、`ch10-ku-d3a2955c`、`ch10-ku-e4e794d3`、`ch11-ku-32af90bc`、`ch11-ku-3c5c7270`、`ch11-ku-41460032`、`ch11-ku-4d0de302`、`ch11-ku-ad855c4c`、`ch11-ku-c6e5d7e2`、`ch12-ku-32b42922`、`ch12-ku-844821f9`、`ch12-ku-e779b14c`、`ch13-ku-08cd2e08`、`ch13-ku-1fbf31ed`、`ch13-ku-3b41414c`、`ch13-ku-724e69bf`、`ch13-ku-8c998f46`、`ch13-ku-98578797`、`ch13-ku-c1571db8`、`ch13-ku-e5c23c39`、`ch13-ku-efb5dbe3`、`ch14-ku-267f26eb`、`ch14-ku-2d919522`、`ch14-ku-38658197`、`ch14-ku-3fea1ff1`、`ch14-ku-5c2cdcb7`、`ch14-ku-63708c7c`、`ch14-ku-7c8e2ba3`、`ch14-ku-895a8c44`、`ch14-ku-8a14e821`、`ch14-ku-9173064a`、`ch14-ku-b4da6876`、`ch14-ku-b5e08af6`、`ch14-ku-d43ed360`、`ch14-ku-de727422`、`ch14-ku-ed4e8468`、`ch14-ku-ff9d48e3`、`ch15-ku-3c39c542`、`ch15-ku-3c42fa0b`、`ch15-ku-46137d7b`、`ch15-ku-49be16b4`、`ch15-ku-5581cf3f`、`ch15-ku-7932efca`、`ch15-ku-833f44a5`、`ch15-ku-8f414d9a`、`ch15-ku-c09a5cc5`、`ch16-ku-5e64f70e`、`ch16-ku-97ab5ce7`、`ch17-ku-5de0f133`、`ch17-ku-809fde7f`、`ch17-ku-bd1b0297`、`ch17-ku-d0835ae5`、`ch17-ku-e7ab0600`、`ch17-ku-ebd2b16e`、`ch18-ku-06badb0e`、`ch18-ku-13f56866`、`ch18-ku-18aa90ad`、`ch18-ku-35e10a83`、`ch18-ku-4089e850`、`ch18-ku-46527586`、`ch18-ku-4e63766d`、`ch18-ku-5bb21f30`、`ch18-ku-6a21ad83`、`ch18-ku-6cd5bf21`、`ch18-ku-7f4a297c`、`ch18-ku-8480190b`、`ch18-ku-9057620a`、`ch18-ku-b2ee1352`、`ch18-ku-f5c2a762`、`ch18-ku-fd0dee10`、`ch20-ku-b2c18d55`、`ch20-ku-e17d0695`、`ch21-ku-16acff2d`、`ch21-ku-63b56037`、`ch21-ku-689356c6`、`ch21-ku-807728a6`、`ch21-ku-db30cc89`、`ch21-ku-e3f01230`、`ch21-ku-f00f0914`、`ch21-ku-f3e2e955`、`ch21-ku-fa6d4815`、`ch22-ku-2d65851d`、`ch22-ku-46443132`、`ch22-ku-669e14c2`、`ch22-ku-db40cf14`、`ch22-ku-e80c9bdf`、`ch22-ku-f24c9a7b`、`ch22-ku-f3a06c05`、`ch23-ku-0630ed55`、`ch23-ku-1e593b99`、`ch23-ku-c2bcee7a`、`ch24-ku-486a4676`、`ch24-ku-488d05ef`、`ch24-ku-9394d9af`、`ch24-ku-bb348b9e`、`ch24-ku-f95b64cf`、`ch25-ku-1c6e7856`、`ch25-ku-536aaf0f`、`ch25-ku-b5611d89`、`ch25-ku-df6ce4db`、`ch27-ku-2662ce8f`、`ch27-ku-6c0b47b6`、`ch27-ku-83483f2b`、`ch27-ku-9d017cb4`、`ch27-ku-b0c0dba6`、`ch27-ku-c32e9621`、`ch27-ku-ed14c2ad`、`ch28-ku-2e303528`、`ch28-ku-521c4c40`、`ch28-ku-52c8181a`、`ch28-ku-849f1cd9`、`ch28-ku-97384d6a`、`ch28-ku-ac47c532`、`ch28-ku-b2edccba`、`ch28-ku-bd0857c3`、`ch28-ku-c7b1b3de`、`ch28-ku-df44678d`、`ch28-ku-e95d34d3`、`ch29-ku-0fdb28e9`、`ch29-ku-2b22afa3`、`ch29-ku-35ea0041`、`ch29-ku-397598e3`、`ch29-ku-486c1fb0`、`ch29-ku-53485890`、`ch29-ku-68a215f4`、`ch29-ku-7d4e5802`、`ch29-ku-80deb44f`、`ch29-ku-a5227825`、`ch29-ku-b628ae52`、`ch29-ku-c92df71e`、`ch29-ku-cd3e482d`、`ch30-ku-467e3239`、`ch30-ku-968df3f9`、`ch30-ku-b5fd43c4`、`ch30-ku-b6198112`、`ch31-ku-066e0781`、`ch31-ku-3d6bfa13`、`ch31-ku-3e0c10b0`、`ch31-ku-8d9ed577`、`ch31-ku-c792f1b2`、`ch31-ku-d51e1a1f`、`ch31-ku-f84906d9`、`ch32-ku-01cf52a8`、`ch32-ku-5c77df0d`、`ch32-ku-7d7901bb`、`ch32-ku-da388e80`、`ch33-ku-02451026`、`ch33-ku-6da79992`、`ch33-ku-a6358b6d`、`ch33-ku-ae656650`、`ch33-ku-e08676e6`、`ch34-ku-0c72d729`、`ch34-ku-42ccd020`、`ch34-ku-982bb8a3`、`ch35-ku-302a61cb`、`ch35-ku-3822f6ba`、`ch35-ku-3e524dd6`、`ch35-ku-49391df2`、`ch35-ku-4a7bc76d`、`ch35-ku-5c515b6e`、`ch35-ku-6d91485c`、`ch35-ku-8d420deb`、`ch35-ku-8d5a182e`、`ch35-ku-a4a46752`、`ch35-ku-bcac0c92`、`ch35-ku-bda973bb`、`ch35-ku-c69e5b0b`、`ch36-ku-0069fd9b`、`ch36-ku-02f60f34`、`ch36-ku-139bd1ce`、`ch36-ku-146250e1`、`ch36-ku-1ad211b2`、`ch36-ku-2519dfcd`、`ch36-ku-2ef4db69`、`ch36-ku-2fd50607`、`ch36-ku-428a2c2f`、`ch36-ku-4ac0203b`、`ch36-ku-538a7f6a`、`ch36-ku-580d942f`、`ch36-ku-63cd6510`、`ch36-ku-657db876`、`ch36-ku-6d9bb123`、`ch36-ku-6e7ead09`、`ch36-ku-72e8f709`、`ch36-ku-7745b9e7`、`ch36-ku-7d1699a9`、`ch36-ku-98da31e6`、`ch36-ku-9b263a4f`、`ch36-ku-a22ca9ed`、`ch36-ku-b6326c7b`、`ch36-ku-b88c3e3e`、`ch36-ku-bd625f27`、`ch36-ku-bfe120ba`、`ch36-ku-c48c0a4b`、`ch36-ku-cf340b9c`、`ch36-ku-d2c3c09c`、`ch36-ku-d864a54a`、`ch36-ku-d9d51684`、`ch36-ku-ebae5b9a`、`ch36-ku-f27fd443`、`ch36-ku-f5a65fa3`、`ch36-ku-f66b73f7`、`ch36-ku-fa986095`、`chad-gadya`、`chain-mail-undated`、`champ-fleury`、`chap-book`、`char-schneider`、`chares-robert-ashbee`、`chariot-undated`、`charlemagne`、`charles-rennie-mackintosh-2`、`cheops`、`chest-undated`、`chinese-arts-and-crafts`、`chinese-characters`、`chinese-national-goods`、`chinoiserie`、`chiswick-press`、`chola`、`christine-frederick-4`、`christopher-dresser`、`christopher-dresser-2`、`christopher-dresser-3`、`christopher-dresser-5`、`chulalongkom`、`cicero`、`circulo-de-bellas-artes`、`circus`、`cishan-culture`、`city-state`、`claridad`、`clarion-guild-of-handicraft`、`cliff`、`cobden-sanderson`、`cobourg-car-works`、`coin-undated`、`collage`、`colleoni-war`、`collier-beale`、`commercial-press`、`commonwealth-of-australia`、`communist-party-s-workers-art-guild`、`compagnia-italia`、`comte-group`、`constantine`、`constantine-2`、`constructeur`、`constructivism`、`constructivism-2`、`constructivist`、`copeland-day`、`core`、`corfo`、`cornwall`、`coventry`、`cpr`、`cracow-2`、`craftsman`、`craftsman-2`、`craftsman-workshops`、`crawford`、`critica`、`croesus`、`cromos`、`crosby-garret-helmet-undated`、`ctesibius`、`cubism`、`cubism-2`、`cumaean-alphabet`、`cunard-line`、`cupboard-undated`、`curtiss-airplane-and-motor-company`、`cycladic`、`cylinder-seal-bce3400`、`cyrenaica`、`cyrenaica-2`、`cyrus-the-great`、`czakowski`、`czas-ii-721`、`d-annunzio`、`d-g-phalke`、`dada`、`dada-2`、`dadaco`、`damascus-2`、`damascus-steel`、`daniel-white`、`danquah`、`darlington`、`das-plakat`、`das-plakat-2`、`david-burliuk`、`david-jones`、`dawenkou-culture`、`de-8-enopbouw`、`de-stijl-2`、`deco`、`deco-style`、`delhi-sultanate`、`demotic`、`department-of-workers-education`、`depero`、`depth-charge-undated`、`der-anbruch`、`der-dada`、`dermetfak`、`des-esseintes`、`design-and-industries-association`、`designer-and-the-museum`、`det-kongelige-danske-kunstakakademi`、`deutsch`、`deutsch-2`、`deutscher-werkbund-2`、`devanagari`、`diamond-sutra`、`die-aktion`、`die-kunstismen`、`diego-rivera`、`dijsselhof`、`ding-undated`、`diwani`、`dlia-golosa`、`dome-of-the-rock`、`domus-nova`、`don-quichotte`、`don-quijote`、`dongfang`、`dongfang-zazhi`、`dorland`、`dorland-hall`、`dorland-hall-2`、`dorset`、`douglas`、`douglas-annand`、`doves-press`、`dresden-2`、`druksels`、`dryad-handicrafts`、`dudovich`、`duncan-fraser`、`dunedin`、`duros`、`dymaxion-car`、`dziga-vertov`、`e-w-godwin`、`e-w-godwin-2`、`e-w-godwin-3`、`eastman-kodak-company`、`eaton-s`、`editorial-cultura`、`editorial-zig-zag`、`edmund-evans`、`edoardo-persico`、`edoardo-persico-2`、`egmont-arens`、`egypt`、`egyptian-dynasties`、`egyptian-furniture-undated`、`egyptian-hieroglyphs`、`ehl-i-hiref`、`ejidos`、`el-arquitecto`、`el-grafico`、`el-lissitzky`、`el-lissitzky-2`、`el-machete`、`el-payaso`、`el-universal`、`eliel-saarinen`、`ellen-gates-starr`、`ellen-laing`、`emancipation`、`empire-marketing-board`、`emporium`、`enapi`、`english-boulle`、`enid-marx`、`enrico-prampolini`、`ephemeris`、`eritrean`、`erligang-culture`、`erlitou-culture`、`erlitou-formation-chinese-civilization`、`escola-d-art`、`escuela-de-artes-y-oficios`、`especial-argentino`、`esquire`、`esquire-coronet`、`estampa`、`et-aeneis`、`euphronios`、`europa`、`exekias`、`f-w-kleukens`、`fabbrica-italiani-automobili-torino`、`familia`、`fap`、`farthing`、`federation-of-socialist-youth`、`felix-summerly`、`fertile-crescent`、`fez`、`first-international-dada-fair`、`fluitschip`、`fokker`、`fontana-arte`、`forma`、`fortunato-depero`、`fraktur`、`fraktur-2`、`frances`、`francesco-griffo`、`francis`、`franco-prussian-war`、`frank-lloyd-wright-2`、`frank-pick`、`frederick-brigden`、`frederick-leyland`、`frederick-winslow-taylor-2`、`fritz`、`fujishima-takeji`、`fukuzawa-yukichi`、`functionalism`、`furniture-a-concise-history`、`futura-4`、`futura-6`、`futuristy-or-futurists`、`galileo`、`gathy-chaves`、`gebrauchsgraphik`、`geniol`、`geoffrey-chaucer`、`georg-jensen`、`george-wallis`、`georges-lemmen`、`georges-lemmen-2`、`georgi`、`georgiana-burne-jones`、`georgica`、`gerard-kiljan`、`german-confederation`、`gesamtkunstwerk-2`、`gesamtkunstwerk-3`、`gil-blas`、`gill-sans`、`ginza`、`giuseppe-pagano`、`glasgow-school-of-art`、`glass`、`glass-blowing`、`glass-vessel-bce1500`、`glassblowing-undated`、`go-yozei`、`gobelins`、`golden`、`golden-cockerel`、`gongyi-meishu`、`gordon-russell-ltd`、`gosizdat`、`gosizdat-2`、`goths`、`gpo`、`great-britain`、`great-mosque-undated`、`great-turkish-bombard`、`great-western`、`great-western-railway`、`greek-alphabet`、`greek-siege-engines`、`greek-trireme-undated`、`green-dining-room`、`grip`、`grip-ltd`、`group-of-seven`、`grupo-minorista-2`、`grupo-montparnasse`、`guatamala`、`gui-undated`、`guild`、`guild-and-school-of-handicraft`、`guillaume-apollinaire`、`gujerat`、`gum`、`gundestrup-cauldron-undated`、`gupta`、`guwen`、`gyorgy-kepes`、`gyorgy-stenberg`、`h-k-frenzel-2`、`h-p-berlage`、`haandvaerkerskole`、`haifa`、`halle-2`、`hallstatt`、`handicraft`、`handicrafts`、`hans-schleger`、`hans-schleger-2`、`harappa`、`harappan-culture`、`harper-brothers`、`harvester-vase-bce1500`、`haus-am-horn`、`hausrat`、`heal-sons`、`heavy-wheel-plough-undated`、`hecla`、`hector-guimard`、`henry`、`henry-cole`、`henry-cole-2`、`henry-van-de-velde`、`hera-roberts`、`herbert-stone`、`herman-rosse`、`hermann-muthesius`、`hetepheres`、`hiawatha`、`hieratic`、`hill-house`、`hiraoka-gompachiro`、`his-master-s-voice`、`hispano-suiza`、`histadrut`、`histadrut-2`、`histadrut-3`、`historicism`、`historietas`、`hitler`、`hittites`、`hms-warrior`、`hobby-horse`、`hogar-obrero-cooperativa`、`hollandsche-mediaeval`、`hollerbaum`、`holmegaard`、`holy-grail`、`horseshoe-undated`、`house-decoration`、`house-decoration-2`、`houses-of-parliament`、`howell-co`、`howell-company`、`huang-chiuju`、`hudson`、`humane-elixir`、`hylaeans`、`iberia-radio`、`ibn-al-bawwab`、`igbo-ukwu`、`ihap-hulusi-gorey`、`ihap-hulusi-gorey-2`、`ihap-hulusi-gorey-3`、`ihap-hulusi-gorey-4`、`iittala-2`、`il-duce`、`imperial-airways`、`imprenta-universo`、`imprenta-y-litografia-barcelona`、`imprimerie-chaix`、`imprint`、`imprint-2`、`inca`、`indian-national-congress`、`indus-valley-civilization`、`industrial-advertising`、`industrial-design-partnership`、`industrial-graphics`、`information`、`inkhuk`、`institute-of-british-architects`、`integralismo`、`interior-decoration`、`interior-design`、`invention-as-design`、`iran`、`iron`、`iron-in-sub-saharan-africa`、`isabella`、`isleham`、`istanbul`、`italo-balbo`、`izmir`、`iznik-2`、`izo`、`j-a-fay-and-co`、`j-george`、`j-j-p-oud-2`、`j-j-school-of-art`、`j-k-huysman`、`j-l-lobmeyr`、`j-r-clarke`、`jacob-tostrup`、`james-northfield`、`james-pryde`、`james-watt`、`jan-tschichold-2`、`jan-tschichold-4`、`jean-dunand`、`jean-gimpel`、`jeanneret`、`jeffrey-and-co`、`jerusalem`、`jewish-and-zionist`、`jintan`、`jocelyne-s-of-johannesburg`、`johanna-drucker`、`john-a-macdonald`、`john-d-barrow`、`john-heartfeld`、`john-heartfield-3`、`johnston`、`jonnart`、`jonnart-2`、`josef-hoffmann-2`、`josef-hoffmann-3`、`joseph-maria-olbrich`、`joseph-needham`、`joseph-sinel`、`josiah-wedgwood`、`journeyman`、`juan-cromberger`、`juan-pablos`、`juliameech-pekarik`、`julius-lessing`、`junk-undated`、`kabel-2`、`kairouan`、`kaiser-wilhelm-der-grosse`、`kajri-jain`、`kalyan`、`kalyan-khajina`、`kamakura`、`kamares-ware-bce2000`、`kaogongji`、`karel-teige`、`karl-gerth`、`katsuhei`、`keiji-kobo`、`kelmscott-press`、`kendon-and-company`、`kenya`、`kerava`、`king-arthur`、`king-leopold-of-belgium`、`king-vajiravudh`、`kino-pravda`、`kinome-sha`、`kipling`、`kismos-undated`、`kiwi-2`、`klaxon`、`klingspor`、`knossos`、`kodak-3`、`koran`、`kpm`、`krupp`、`kufic-undated`、`kumbi-saleh`、`kunstgewerbe`、`kunstgewerbeschule`、`kunstgewerbeschule-4`、`kunstgewerbeschule-5`、`kunstler-kolonie`、`l-art-nouveau`、`l-arte-moderne`、`l-oeuvre`、`l-oeuvre-artistique`、`l-oeuvre-artistique-2`、`l-prang-and-company`、`la-libya`、`la-prensa-2`、`la-tene`、`labyrinth`、`lacquerware-2-undated`、`lacquerware-undated`、`lancia`、`landsforbundet-norsk-brukskunst`、`landsforeningen-dansk-kunsthaandvaerk`、`large-seal-script`、`latin-psalter`、`laurier`、`lba-publicistas`、`le-corbusier`、`le-corbusier-3`、`le-corbusier-4`、`le-figaro`、`leerdam`、`lef`、`lehigh-valley`、`leo`、`leopoldo-mendez`、`lesser-arts`、`levant-2`、`levant-3`、`lewis-f-day`、`libbey-glass-company`、`libelli-undated`、`libyan-tourism-and-hotel-association`、`lili-brik`、`lima`、`limbourg`、`lindesay`、`linear-a`、`linear-b`、`little-willie`、`livraria-do-globo`、`llao-llao-hotel`、`lms`、`lner`、`london-times`、`long-max`、`longshan-culture`、`louis-comfort-tiffany`、`louis-xiv`、`louis-xv-and-louis-xvi`、`lubok`、`luchizm`、`lucia`、`lucian-bernhard`、`lucian-bernhard-3`、`lucien-henry`、`ludovico-sforza`、`ludwig-hohlwein`、`lufthansa`、`lund-humphries-2`、`lusitania`、`lustreware-undated`、`lutetia`、`luther`、`lyautey`、`lyautey-2`、`lydia`、`m-h-baillie-scott`、`ma`、`madero`、`magasin-pittoresque`、`makerere-college`、`makers-of-simple-furniture-ltd`、`mali`、`man`、`manchester`、`manga`、`manilla`、`maples-co`、`marcel-baugniet`、`marcel-breuer-3`、`marcel-breuer-4`、`marcello-dudovich-2`、`marcello-nizzoli-2`、`marcus-garvey`、`margaret-macdonald`、`marianne-brandt`、`marinetti-3`、`mario-sironi`、`mario-sironi-2`、`marion-dorn`、`marki-undated`、`marly`、`marne`、`mart-stam`、`mart-stam-2`、`massey-harris-2`、`master-craftsman`、`master-school-for-german-book-printers`、`materialized-abstractions`、`maura`、`mauritania`、`mavo`、`maxim-gun-undated`、`maxim-s`、`maya`、`mcgrath`、`mci`、`mechanical-clock-undated`、`mechanical-eagle-undated`、`medicis`、`mehmed-ii`、`menalik`、`menuisiers`、`mercedes`、`merton-abbey`、`merz`、`metalsmiths-co-ltd`、`metfak`、`mexica`、`meyerowitz`、`meyerowitz-2`、`miguel-cervantes`、`miller-richard`、`minamoto-yoritomo`、`miniscule`、`minoan-civilization`、`miqwe-ysrael`、`misr-bank`、`mission`、`mitchell-schwarzer`、`mitchell-schwarzer-2`、`moche`、`model-t`、`modern-woodcut`、`modernisme`、`modernistic`、`mohenjo-daro`、`monotype-corporation`、`montgomery-ward`、`montgomery-ward-2`、`montgomery-ward-3`、`moorish`、`morris-marshall-faulkner-and-co`、`moscow-graphics-institute-2`、`mosselprom`、`movable-type`、`movimiento-nacional-socialista`、`muhammad`、`muhammad-ali-pasha`、`mukei`、`multicolor`、`multicolor-2`、`mundo-uruguay`、`munich`、`munka`、`murano`、`muromachi`、`mycenaean`、`mycenaean-dagger-bce1500`、`mysore`、`nahuatl`、`nanyang-brothers-tobacco-company`、`napoleon-bonaparte`、`narkompros`、`nash`、`nebiolo-foundry`、`nebiolo-foundry-2`、`nederland`、`nelson-matter-and-company`、`neo-classicism`、`neue-jugend`、`neurath`、`new-art`、`new-brunswick`、`new-culture`、`new-frankfurt`、`new-life-movement`、`new-typography-2`、`new-typography-3`、`new-ways-of-the-word`、`newcastle`、`next-call`、`nimbus`、`nkf`、`north-german-lloyd-2`、`northern-wales`、`noucentisme`、`nova-scotia`、`novecento-art-movement`、`novyi-lef`、`nupe`、`nupe-2`、`nyugat`、`o-imigrante`、`o-malho`、`o-w-h-hadank`、`o-w-h-hadank-2`、`oceania`、`officine-graphiche-ricordi`、`ohannessian`、`ohannessian-2`、`old-style`、`old-testament`、`olmec`、`olmec-culture`、`olympic`、`omega-workshops`、`opel-2`、`oracle-bone-script`、`ordinator`、`orion`、`orphic-cubism`、`orphism`、`oscar-wilde`、`oscar-wilde-2`、`oscar-wilde-4`、`oskar-schlemmer`、`otava`、`otokode`、`ott-and-brewer`、`ottoman`、`owen-jones`、`painter-and-engineer-of-the-duke`、`paisa-fund-glass-works`、`palais-stoclet`、`papyrus`、`parthenon-undated`、`paterson-wisner`、`paul-nash`、`paul-nash-2`、`paye-and-baker`、`paysana`、`peacock-room`、`pedro-aguirre-cerda`、`pedro-alvarez-caselli`、`peiligang-culture`、`penny`、`penny-farthing`、`perpetual-motion-machine-undated`、`persians`、`peter-behrens`、`peyer-behrens`、`philips`、`phoenicia`、`phoenician-alphabet`、`phoenicians`、`phoenix-foundry`、`phonola`、`piece-mold-casting`、`pilsen`、`pistoia`、`plains`、`plakat`、`plow-6000bp`、`pm`、`poetism`、`point-system`、`popular-front-2`、`porfiriato`、`portland-vase-0025`、`potters-wheel-undated`、`praesens`、`prague-castle`、`pravda`、`primo-de-rivera`、`prinz-friedrich-wilhelm-2`、`propaganda`、`prosper-ricard`、`ptt`、`qin-dynasty`、`queen-mary`、`r-c-dutt`、`r-haughton-james`、`r-t-davis`、`railways-studios`、`random-house`、`ransom-olds`、`rashtrakutas`、`rationalist`、`readymades`、`red-figure-undated`、`red-seal`、`red-star`、`regular-script`、`reklama`、`reklamekunst`、`reza-shah`、`ricard`、`ricas`、`richard-redgrave`、`richard-redgrave-2`、`richard-riemerschmid-2`、`richard-riemerschmid-3`、`richard-riemerschmid-4`、`riemerschmid`、`robert`、`roberto-montenegro`、`rocket`、`roman-catapults`、`roman-legal-system`、`roman-square-capitals-undated`、`roo`、`rookwood-pottery`、`room-for-a-man`、`rosta`、`rotofoto`、`rover`、`rover-safety`、`royal`、`royal-industrial-museum`、`rub-and-paint`、`rumbos`、`ruth-reeves`、`s-balaram`、`s-f-nadel`、`s-paulo`、`sachplakat`、`sachplakat-2`、`sachplakat-5`、`sachplakat-6`、`salon-d-automne-undated`、`san-serif`、`sanka`、`sans-pareil`、`sapajou`、`sarah-allan`、`savoy`、`savoy-2`、`scandinavia`、`scarab`、`schatz`、`school-of-applied-arts`、`school-of-applied-arts-2`、`scientific`、`scribner`、`scriptoria`、`seal-undated`、`sears-roebuck`、`sears-roebuck-2`、`secession`、`securit`、`sei-shonagon`、`selecta`、`selim-i`、`seljuk`、`sella-curulis-undated`、`semper`、`serampore-missionpress`、`serge-chermayeff`、`sergei-eisenstein`、`serrurier-de-roi`、`seto`、`seville`、`shah-jahan-2`、`shang-dynasty`、`sheffield`、`shell`、`shell-mex`、`sherman-cochran`、`short-brothers`、`shotuku`、`siemens-halske`、`silver-dart`、`silver-ghost-2`、`simplicissimus`、`simplicissimus-2`、`sincere`、`sinskul-ptarkh`、`sir-j-j-school-of-art-and-industry`、`sir-roland-storrs`、`skrivekugle-undated`、`sling-undated`、`slip-undated`、`small-seal-script`、`smith-julius-studios`、`smith-s-weekly`、`soapstone`、`soci-t-des-artistes-d-corateurs`、`social-democrats-workers-academy`、`society-of-arts-2`、`soft-modernism`、`soncinos`、`soninke`、`south-africa`、`southern-rhodesia`、`sovkino`、`spanish-civil-war`、`spectacles-undated`、`staffordshire`、`stalin-s-first-five-year-plan`、`stanhope`、`stanniferous-glaze`、`star-and-crescent-undated`、`stavba`、`stein`、`stirrup-undated`、`stockton`、`stone-kimball`、`storrs`、`stroganov-school-of-applied-art`、`student`、`studio`、`studio-2`、`studio-maga`、`sucesos`、`suleymaniye`、`sumerbank`、`summerly-s-art-manufactures`、`sun-stone`、`sun-sun`、`surrealism`、`surrealists`、`sussex`、`sussex-chairs`、`svomas`、`t-j-cobden-sanderson`、`t-m-cleland`、`t-woonhuys`、`tajny-detektyw`、`takrur`、`talashkino`、`tank`、`tank-undated`、`taotie`、`tarta`、`tata-iron-and-steel-company-tisco`、`tatlin-at-home`、`tcdd`、`technology-in-the-ancient-world`、`teotihuacan`、`terracotta-army-undated`、`the-visual-arts-a-history`、`thea-proctor`、`thecrisis`、`theo`、`thonet-6`、`thule`、`tifinagh`、`tiger-balm`、`tipografia-vargas`、`tokugawa-ieyasu`、`tokyo-academy-of-arts`、`tonson-garlick-company`、`topkapi-palace`、`toroczkai-wigand`、`toronto-lithographing-company`、`total-stage`、`toulouse-lautrec-2`、`toy-books`、`trabajo`、`trebuchet-undated`、`tree-frog`、`tripoli`、`tripoli-trade-fair`、`tripolitania`、`tripolitania-2`、`tripolitania-3`、`trireme-undated`、`trowell`、`tughra-undated`、`turnbulland-jones`、`tuscan-2`、`tutankhamen`、`tutankhamen-throne-undated`、`typografia`、`tyrian-purple`、`u-boat-undated`、`uam`、`ubaid`、`uccle`、`uchigatana-undated`、`uganda`、`umayyad`、`uncials-undated`、`unit-one`、`united-africa-company`、`universal`、`universal-2`、`unizm`、`urnfield-culture`、`uruk`、`v-a-n-k`、`valencian`、`valparaiso`、`van-nelle`、`vandals-franks-huns`、`vargas`、`vedomosti`、`ver-sacrum-3`、`vesenkha`、`veshch`、`vickers-machine-gun-undated`、`vienna-secession`、`vienna-secession-2`、`vienna-workshops`、`vikings`、`village-font`、`villard-de-honnecourt`、`viollet-le-duc`、`virgil-2`、`vishwakarma`、`vitebsk-art-institute`、`vkhutemas`、`vladimir-lebedev`、`volney-b-palmer`、`vorticism`、`w-a-massey`、`w-e-b-dubois`、`w-e-roberts`、`w-essumangwira`、`w-g-armstrong`、`wadia-movietone`、`walbaum`、`walter-crane-2`、`walter-gropius-2`、`walter-smith`、`waring-gillow`、`warren`、`wassily`、`water-clock-undated`、`water-mill-undated`、`waterwheel-undated`、`watteau`、`we`、`weissenhof-siedlung-2`、`wells-coates`、`wendingen-2`、`wheeled-vehicle-bce3500`、`white`、`white-porcelain-undated`、`will-bradley-2`、`will-bradley-3`、`will-bradley-4`、`will-bradley-5`、`will-bradley-6`、`william-crawford`、`william-nicholson-2`、`windsor`、`wing-on`、`wirraway`、`woodblock-printing`、`workmanship`、`world-books`、`world-history-a-new-perspective`、`world-history-roberts`、`world-of-art`、`world-war-i-undated`、`wpa`、`writing-brush-undated`、`x-fold-chair-undated`、`xanti-schawinsky`、`xanti-schawinsky-2`、`xia-dynasty`、`yangshao-culture`、`yosano-akiko`、`young-turk-revolution`、`zapotec`、`zenith-2`、`zhou-dynasty`、`zig-zag`、`zig-zag-2`、`zonghua-books`）
- 指向已建卡：151 条
- 指向未建卡：20 条（标「待建」20 条，未标但无卡 **0 条**）
- 未建端点的提及次数：石器的打磨与抛光×5、陶器制作×3、Mode 5 细石器工艺×1、两面对称打制×1、丹麦×1、制陶×1、圣阿舍利×1、复合工具装柄×1、奥瑞纳克村×1、文献综述所述岩画传统×1、木材削制与塑形×1、玛卡龚杜雷×1、精制岩心打片×1、阿杰尔高原×1

## 查法

```
python index.py -q 三时代
python index.py -q 手斧 打磨 --top 5
python index.py -q "Lewis Mumford" --json
```
