# 知识元写作 · 紧凑契约（设计史论）

只列骨架，规则见完整版。三条铁律：无来源写「未核」；关系不进内容；不自封核实等级。

## 类型与字段


**`person` 人物**
- 姓名：name_original
- 基本信息：birth_death, birthplace, nationality, active_period
- 身份：occupation, expertise
- 教育与师承：education_training
- 称号与头衔：awards
- 评价与研究：contribution_scope, major_contributions
- 对象边界：boundary_note

**`institution` 机构**
- 名称：official_name, name_zh
- 基本信息：founded, dissolved, functions, organizational_scope, historical_role
- 地点：headquarters
- 创设与组织：products_services, design_function, publishing_program
- 赞助与收藏：collections
- 对象边界：boundary_note

**`work` 作品**
- 题名：title_original
- 基本信息：date, medium_material, technique, dimensions, format_structure
- 图像与信息：visual_features, information_encoding, image_assets
- 创作者：attribution_status
- 创作过程：production_context
- 功能与使用：function_use
- 收藏与现状：collection_current
- 评价与分析：design_analysis, significance
- 对象边界：instance_boundary

**`publication` 出版物**
- 题名：title_original
- 基本信息：language, edition, volume_issue, pages, identifiers
- 出版：publisher, publication_place, publication_year
- 内容与论证：contents, core_arguments, methodology, key_concepts
- 接受与研究：reception
- 对象边界：bibliographic_boundary

**`archive` 档案**
- 题名：title_original
- 基本信息：carrier, extent, language, content_summary
- 成文：date_created, place_created
- 保管：shelfmark, provenance, access_note
- 出版与转录：publication_status, transcription_status
- 对象边界：boundary_note

**`term` 术语**
- 名称：term_original, term_original_language, term_zh, translation_status, translation_note
- 基本信息：definition, scope_note, time_range, characteristics, etymology
- 历史用法：earliest_use, usage_history
- 概念辨析：distinctions
- 对象边界：boundary_note

**`concept` 观念**
- 名称：concept_original, concept_zh
- 命题与构成：proposition, constituent_terms
- 语境与分期：context, period
- 演变与影响：evolution, impact
- 批评与研究：critiques
- 对象边界：boundary_note

**`movement` 流派**
- 名称：movement_original, movement_zh
- 分期与地理：period, geography
- 主张与形式：defining_claims, formal_repertoire
- 传播与史学：diffusion, historiography
- 对象边界：boundary_note

**`material` 材料**
- 名称：material_name_original, material_name_zh
- 成分与性能：composition, properties
- 分期与应用：development_period, applications
- 约束与代价：constraints, supply_economics, environmental_note
- 意义与评价：significance
- 对象边界：boundary_note

**`procedure` 工艺**
- 名称：action_name
- 基本信息：purpose, period_developed, historical_context
- 参与角色：roles
- 步骤：process_steps, operating_mechanism
- 投入与产出：inputs, tools_equipment, outputs
- 规则与例外：constraints, quality_criteria
- 对象边界：boundary_note

**`event` 事件**
- 名称：event_original, event_zh
- 基本信息：date_range, key_dates, scale_note, location_note
- 背景与缘起：cause
- 经过：process
- 结果与后续：result, legacy
- 对象边界：boundary_note

**`place` 地点**
- 名称：modern_name, historical_names
- 基本信息：coordinates, spatial_scope, administrative_context
- 历史角色：period_role
- 与设计史的关系：relation_to_design
- 对象边界：boundary_note

**`taxon` 分类群**
- 名称：taxon_name_original, taxon_name_zh, common_names
- 基本信息：rank, authority, existence_range
- 分布与形态：geographic_range, morphology
- 行为与技术证据：behavior_evidence
- 分类争议：taxonomic_debate
- 对象边界：boundary_note

**`group` 人群**
- 名称：group_name_original, group_name_zh
- 归属与规模：membership_rule, composition_scale, period_active
- 分布与生计：region, livelihood
- 内部组织：internal_organization
- 表述与研究：representation
- 对象边界：boundary_note

## 正文十二节

描述 / 知识主体 / 来源语境 / 外部补足 / 历史意义 / 评价与争议 / 比较与研究问题 / 在层级体系中的位置 / 关系 / 验证状态 / 验证历史 / 参考文献

## 表格式
`| 字段 | 值 | 证据 |`；证据写 S1/S2 或 未核。

## frontmatter
title, name_en, type, sub_type, sources, created, updated, aliases, status, evidence_status, confidence, consensus, source_count, last_verified, review_due, disambiguation, links, location, tags, conflicts, change_log

## 谓词
associated_institution、associated_person、associated_work、author_of、authored_by、challenged_by、challenges_claim、cited_by、cites、commentary_by、commentator_on、commissioned_by、commissioner_of、compiled_by、compiler_of、contains、contributed_by、contributor_to、created_by、creator_of、derived_from、disambiguates、exemplified_by、has_subject、host_of、hosted_by、illustrated_by、illustrator_of、includes_unit、influenced、influenced_by、instantiates、introduced_by、introducer_of、located_at、location_of、member_of、merged_into、name_authority_for、occurred_at、operated_by、operates、operationalized_by、operationalizes、part_of、popularized_by、popularizer_of、predecessor_of、procedure_used_by、published_by、publisher_of、renamed_from、replaces、same_as、scene_of、source_of、subject_of、successor_of、supported_by、supports_claim、text_author_of、text_authored_by、translation_of、uses_procedure、variant_of、visualized_in、visualizes