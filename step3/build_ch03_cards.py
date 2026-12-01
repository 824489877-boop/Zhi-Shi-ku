#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第 3 章建卡：把章内对象写成单卡，证据定位逐条指向段落／图注。

不是自动抽取器：下面每条对象都对应 §节 ¶段，标点是原文的，判断是人工的。
产物写进 step3/build/units/<类型目录>/，再由 new_card.py --register 登记。

用法：
    python step3/build_ch03_cards.py           生成（已存在则跳过）
    python step3/build_ch03_cards.py --force   覆盖重写
    python step3/build_ch03_cards.py --list    只列将生成的卡
"""

from __future__ import annotations

import argparse
from pathlib import Path

PKG = Path(__file__).resolve().parent.parent
UNITS = PKG / "step3" / "build" / "units"
DIRS = {
    "term": "terms", "concept": "concepts", "work": "works", "person": "persons",
    "institution": "institutions", "place": "places", "material": "materials",
    "procedure": "procedures", "publication": "publications", "taxon": "taxons",
    "group": "groups", "archive": "archives", "movement": "movements", "event": "events",
}
CITE = ("来源文件 MinerU_markdown_202612012151160_3aa2b4d6.md，"
        "第3章 古典时期和早期拜占庭（书名与出版信息未载）")
TODAY = "2026-12-01"
INTRO = "§简介"
GREEK = "§希腊手工艺品及发明"
LETTERS = "§希腊文字"
ROME = "§罗马工艺品及工程建造"
SIGNS = "§罗马标识、海报及字体"
IRON = "§欧洲铁器时代及大迁徙时期"
BYZ = "§拜占庭"
FIG = "图"


def mk(slug, typ, sub, role, zh, en, tags, dz, de, groups, ctx, rels=None, ver=""):
    return dict(slug=slug, typ=typ, sub=sub, role=role, zh=zh, en=en, tags=tags,
                dz=dz, de=de, groups=groups, ctx=ctx, rels=rels or [], ver=ver)


def render(c: dict) -> str:
    lines = ["---",
             f'title: {c["zh"]}（{c["en"]}）',
             f'name_en: {c["en"]}',
             f'type: {c["typ"]}',
             f'sub_type: {c["sub"]}',
             f'role: {c["role"]}',
             "sources:",
             f"  - citation: {CITE}",
             f"    location: {c['groups'][0][1][0][2].replace('S1 ', '')}",
             "    doc_id: ch03",
             f'created: {TODAY}',
             f'updated: {TODAY}',
             "aliases: []",
             "status: active",
             "evidence_status: unverified",
             "confidence: low",
             "consensus: tentative",
             "source_count: 1",
             "process_ref: null",
             "last_verified: null",
             "review_due: null",
             "disambiguation: null",
             "links: []",
             "location: null",
             "tags: [" + ", ".join(["ch03"] + c["tags"]) + "]",
             "conflicts: []",
             "change_log:",
             f"  - date: {TODAY}",
             "    note: 依据第3章建卡；证据定位到节与段序，尚未进入证据判读层",
             "---", "", "## 描述", "",
             f"**中文：** {c['dz']}", "",
             f"**English:** {c['de']}", "", "## 知识主体", ""]
    for title, rows in c["groups"]:
        lines += [f"**{title}**", "", "| 字段 | 值 | 证据 |", "|---|---|---|"]
        for field, value, span in rows:
            lines.append(f"| `{field}` | {value} | {span} |")
        lines.append("")
    lines += ["## 来源语境", "", c["ctx"], "", "## 关系", ""]
    if c["rels"]:
        groups = {}
        for pred, target, note in c["rels"]:
            groups.setdefault(pred, []).append((target, note))
        for pred, items in groups.items():
            lines += [f"**{pred}**", "", "| 方向与关系 | 关联知识元 | 语境与证据 |", "|---|---|---|"]
            for target, note in items:
                lines.append(f"| `{pred}` | {target} | {note} |")
            lines.append("")
    else:
        lines += ["（暂无）", ""]
    lines += ["## 验证状态", "",
              c["ver"] or "单源（S1），来源为第3章正文／图注，定位到节与段序。"
              "尚未进入证据判读层，`evidence_status` 为 `unverified`、`confidence` 为 `low`。"
              "来源未给的信息不据常识补写。", "", "## 参考文献", "",
              f"- {CITE}，对应节段见上表证据列。", ""]
    return "\n".join(lines)


CARDS = [
    # ---------------- 社会与观念 ----------------
    mk("banausoi", "term", "social_form_name", "subject", "手工匠人（Banausoi）", "Banausoi",
       ["希腊", "社会身份"],
       "希腊人对所有设计或制造物品的群体的统称，不论建筑师、雕刻家、工程师、陶艺画家还是修鞋匠；"
       "他们被看作以一项技能为生的体力劳动者。",
       "A Greek term for all who designed or made things - architects, sculptors, engineers, vase painters "
       "and cobblers alike - regarded as manual labourers living by a skill.",
       [("名称", [("term_original", "banausoi", "S1 " + INTRO + " ¶1"),
                  ("term_zh", "手工匠人", "S1 " + INTRO + " ¶1")]),
        ("基本信息", [("definition", "所有设计或制造物品的群体，包括建筑师、雕刻家、工程师、陶艺画家、修鞋匠",
                    "S1 " + INTRO + " ¶1"),
                   ("scope_note", "青铜器铸造者与石雕艺术家同编织、制陶的匠人之间并无区别",
                    "S1 " + INTRO + " ¶1"),
                   ("distinctions", "与脑力劳动相对：希腊人因匠人从事体力而非脑力工作而不重视他们",
                    "S1 " + INTRO + " ¶2")]),
        ("对象边界", [("boundary_note", "本卡是社会身份名，不是具体职业名单；各职业不另以本卡代替",
                    "S1 " + INTRO + " ¶1")])],
       "¶1 给统称与成员范围；¶2 给希腊人的评价（柏拉图《理想国》为例）。评价是来源转述，不是本卡判断。",
       [("member_of", "[器物制造者](terms/makers-of-things.md)", "手工匠人共享同一个社会身份——器物制造者 [S1 " + INTRO + " ¶3]")]),

    mk("makers-of-things", "term", "social_form_name", "subject", "器物制造者（Makers of things）",
       "Makers of things", ["希腊", "社会身份"],
       "希腊文化中被统一看待的手艺人阶层：不同行业的匠人共享同一个社会身份，这一点与苏美尔或埃及不同。",
       "The unified social identity of Greek craftsmen: practitioners of different trades shared one status, "
       "unlike their counterparts in Sumer or Egypt.",
       [("名称", [("term_original", "makers of things", "S1 " + INTRO + " ¶3"),
                  ("term_zh", "器物制造者", "S1 " + INTRO + " ¶3")]),
        ("基本信息", [("definition", "身处手艺人阶层中的各种行业手艺人共享的社会身份",
                    "S1 " + INTRO + " ¶3"),
                   ("distinctions", "与苏美尔或埃及文化中的手艺人角色不同：希腊的匠人作为一个统一阶层获得身份认同",
                    "S1 " + INTRO + " ¶3"),
                   ("historical_context", "大多数工匠是奴隶或被解放的奴隶，手艺从长辈或主人处习得",
                    "S1 " + INTRO + " ¶3")])],
       "¶3 同时给身份定义、跨文明差异与匠人来源；¶2 说明这种身份并未带来尊重。",
       [("includes_unit", "[手工匠人](terms/banausoi.md)", "手工匠人是这一阶层的自称 [S1 " + INTRO + " ¶1、3]")]),

    mk("roman-legal-system", "term", "concept_name", "subject", "罗马法律体系（Roman legal system）",
       "Roman legal system", ["罗马", "制度"],
       "为罗马帝国国内经济活动提供统一且清晰框架的法律体系：保护契约与财产、裁决纠纷，并给予个体商贩合理自由。",
       "The body of Roman law that supplied a uniform framework for economic activity, protected contracts "
       "and property, settled disputes and allowed reasonable freedom to individual traders.",
       [("名称", [("term_zh", "罗马法律体系", "S1 " + INTRO + " ¶6")]),
        ("基本信息", [("definition", "为帝国国内经济活动提供统一且清晰框架的法律体系",
                    "S1 " + INTRO + " ¶6"),
                   ("function_use", "给予个体商贩合理自由，严格保护契约与财产，并可裁决纠纷",
                    "S1 " + INTRO + " ¶6"),
                   ("significance", "是市场经济发展的主要组成部分；促进遥远生产中心之间的贸易交换",
                    "S1 " + INTRO + " ¶6")]),
        ("对象边界", [("boundary_note", "本卡是法律体系，不是贸易活动本身；来源另说罗马人不重视贸易的社交价值",
                    "S1 " + INTRO + " ¶6")])],
       "¶6 把法律体系与帝国行政、市场经济放在同一段；末句是罗马人对贸易的态度，与本卡构成边界。"),

    mk("invention-as-design", "concept", "design_theory", "subject", "发明作为设计新事物（Invention）",
       "Invention", ["希腊", "观念"],
       "希腊人把发明理解为设计新事物而非改进现有事物的独特思想活动；罗马人则把工程设计视为发明的一种形式。",
       "A Greek conception of invention as designing something new rather than improving an existing thing; "
       "Romans treated engineering design as a form of invention.",
       [("名称", [("term_zh", "发明", "S1 " + INTRO + " ¶4")]),
        ("基本信息", [("definition", "设计新事物而非改进现有事物的独特思想活动", "S1 " + INTRO + " ¶4"),
                   ("scope_note", "在希腊成为自发性活动，但未得到广泛实践；罗马人把工程设计视为发明的一种形式",
                    "S1 " + INTRO + " ¶4"),
                   ("examples", "罗马的道路、桥梁、沟渠及下水道系统", "S1 " + INTRO + " ¶4")]),
        ("概念辨析", [("distinctions", "来源明确区分「设计新事物」与「改进现有事物」",
                    "S1 " + INTRO + " ¶4")])],
       "¶4 是本章的论点段：建筑学、金属加工与烹饪被看作人创造自身生活途径的活动，而非既定秩序的简单元素。"),

    # ---------------- 希腊器物与发明 ----------------
    mk("kylix-undated", "work", "ceramics", "subject", "基里克斯（Kylix）", "Kylix",
       ["希腊", "陶器", "器物"],
       "希腊陶艺画家在陶土花瓶上创作图像时使用的一种颈短面宽的水杯；图3.01 为雅典赤陶基里克斯，约公元前540年。",
       "A short-necked, broad-faced drinking cup decorated by Greek vase painters; fig. 3.01 is an Attic "
       "terracotta kylix of about 540 BCE.",
       [("名称", [("term_original", "kylix", "S1 " + GREEK + " ¶2")]),
        ("基本信息", [("object_type", "颈短面宽的水杯", "S1 " + GREEK + " ¶2"),
                   ("medium_material", "赤陶", "S1 " + FIG + "3.01 图注"),
                   ("date", "约公元前540年（图3.01）", "S1 " + FIG + "3.01 图注"),
                   ("scene_of", "杯面显示马厩场景，内有四匹马及两名骑手", "S1 " + FIG + "3.01 图注"),
                   ("text_author_of", "作者为画家阿玛西斯", "S1 " + FIG + "3.01 图注")])],
       "¶2 给器形定义；图3.01 图注给年代、材质、画面与作者。图片文件未随源提供，本卡不描述画面色彩与构图。",
       [("created_by", "[阿玛西斯](persons/amasis.md)", "图3.01 图注写明作者为画家阿玛西斯 [S1 " + FIG + "3.01 图注]"),
        ("visualized_in", "[阿玛西斯](persons/amasis.md)", "画家署名见 ¶2 [S1 " + GREEK + " ¶2]")]),

    mk("amphora-undated", "work", "ceramics", "subject", "双耳瓶（Amphora）", "Amphora",
       ["希腊", "陶器", "容器"],
       "带有凸起把手的大体量圆形贮存容器，是希腊陶艺画家创作图像的常见器形之一。",
       "A large rounded storage vessel with raised handles, one of the standard shapes decorated by Greek "
       "vase painters.",
       [("名称", [("term_zh", "双耳瓶", "S1 " + GREEK + " ¶2")]),
        ("基本信息", [("object_type", "带有凸起把手的大体量圆形贮存容器", "S1 " + GREEK + " ¶2"),
                   ("function_use", "贮存", "S1 " + GREEK + " ¶2")])],
       "¶2 只给器形与用途，未给年代与具体出土地；本卡不补。"),

    mk("kismos-undated", "work", "furniture", "subject", "克里斯莫斯椅（Kismos）", "Kismos",
       ["希腊", "家具"],
       "希腊新式椅子，与女性相关，为居家舒适和美观而设计；弧形椅背与曲形椅腿比例精巧，约公元前5世纪规格统一。",
       "A Greek chair associated with women, made for domestic comfort and beauty rather than ritual; its "
       "curved back and legs were standardised by the fifth century BCE.",
       [("名称", [("term_original", "kismos", "S1 " + GREEK + " ¶5")]),
        ("基本信息", [("object_type", "轻便座椅，与女性相关", "S1 " + GREEK + " ¶5"),
                   ("purpose", "居家舒适和美观，并非仪式所需", "S1 " + GREEK + " ¶6"),
                   ("format_structure", "从弧形椅背到曲形椅腿，所有部分比例精巧", "S1 " + GREEK + " ¶6"),
                   ("development_period", "希腊早期大量实验，直到公元前5世纪才规格统一", "S1 " + GREEK + " ¶6"),
                   ("visualized_in", "赫格索石碑上的浮雕，约公元前420年（图3.02）", "S1 " + FIG + "3.02 图注")]),
        ("概念辨析", [("distinctions", "不同于埃及与希腊的仪式用椅：本椅为居家舒适而作",
                    "S1 " + GREEK + " ¶5–6")])],
       "¶5–6 给器形、用途与年代；¶7–8 被图版切断，讲朴素之美与功能外形联系；图3.02 图注给浮雕年代。"),

    mk("x-fold-chair-undated", "work", "furniture", "subject", "X型折叠椅（X-shaped folding chair）",
       "X-shaped folding chair", ["希腊", "家具"],
       "与埃及早期椅子相似的希腊折叠椅，造型和克里斯莫斯椅一样简单；轻便可能与奴隶携带有关。",
       "A Greek folding chair resembling earlier Egyptian examples, as simple in form as the kismos; its "
       "lightness may reflect the need for slaves to carry it.",
       [("名称", [("term_zh", "X型折叠椅", "S1 " + GREEK + " ¶8")]),
        ("基本信息", [("format_structure", "X型折叠，造型简单", "S1 " + GREEK + " ¶8"),
                   ("distinctions", "与埃及早期椅子有相似之处，造型与克里斯莫斯椅一样简单",
                    "S1 " + GREEK + " ¶8"),
                   ("function_use", "轻便设计可能与奴隶在主人外出时携带有关，以便随处歇坐",
                    "S1 " + GREEK + " ¶8")])],
       "¶8 是被图版切断后的续段，来源以「根据一名希腊作家记载」引出携带说，属转述而非确证。"),

    mk("slip-undated", "material", "ceramic", "subject", "化妆土（Slip）", "Slip",
       ["希腊", "陶器", "材料"],
       "泥土和水的混合物，陶艺画家在烧制前于陶坯上处理它，烧制后才出现所需颜色。",
       "A mixture of clay and water used by vase painters on unfired clay bodies; the intended colour appears "
       "only after firing.",
       [("名称", [("term_zh", "化妆土", "S1 " + GREEK + " ¶4")]),
        ("基本信息", [("material_name_zh", "泥土和水的混合物", "S1 " + GREEK + " ¶4"),
                   ("technique", "烧制前图案几乎看不清，烧制后才出现所需颜色", "S1 " + GREEK + " ¶4")])],
       "¶4 是被图版切断的续段（原文从「陶 」接「器技师」），本卡只取其中可独立成立的化妆土陈述。"),

    mk("red-figure-undated", "procedure", "craft_technique", "subject", "红绘法（Red-figure）",
       "Red-figure technique", ["希腊", "陶器", "工序"],
       "希腊陶器装饰的做法之一：早期在红色陶器上绘黑色图形，之后改为在黑色陶器上绘红色图形。",
       "A Greek vase-painting practice: figures were first painted black on red ware, later red on black ware.",
       [("名称", [("term_zh", "红绘法", "S1 " + GREEK + " ¶4")]),
        ("基本信息", [("technique", "早期在红色陶器上绘制黑色图形，之后变成在黑色陶器上绘制红色图形",
                    "S1 " + GREEK + " ¶4"),
                   ("function_use", "描绘希腊神话场景与日常生活图像", "S1 " + GREEK + " ¶4"),
                   ("usage_history", "随着公众文化修养提高，神话故事逐渐减少，希腊晚期完全消失",
                    "S1 " + GREEK + " ¶4")])],
       "¶4 讲陶艺画家的技艺，既含工序也含题材变迁；题材的消失是来源陈述，不是本卡推断。"),

    mk("exekias", "person", "craftsperson", "actor", "埃克塞基亚斯（Exekias）", "Exekias",
       ["希腊", "陶艺家"],
       "希腊陶艺家兼画家：来源以他为例说明有时陶艺家与画家是同一个人。",
       "A Greek potter and painter cited as a case where the potter and the painter were the same person.",
       [("名称", [("name_zh", "埃克塞基亚斯", "S1 " + GREEK + " ¶2")]),
        ("基本信息", [("occupation", "既是陶艺家也是画家", "S1 " + GREEK + " ¶2"),
                   ("significance", "作为「有时同一个人」的例证", "S1 " + GREEK + " ¶2")])],
       "¶2 只给身份与例证关系，未给生卒年与作品清单。"),

    mk("euphronios", "person", "artist", "actor", "欧弗洛尼奥斯（Euphronios）", "Euphronios",
       ["希腊", "陶艺画家"],
       "希腊陶艺画家：来源以他为例说明有的署名者只是画家，不是陶艺家。",
       "A Greek vase painter cited as a case where the signed name belongs to the painter rather than the potter.",
       [("名称", [("name_zh", "欧弗洛尼奥斯", "S1 " + GREEK + " ¶2")]),
        ("基本信息", [("occupation", "只是画家", "S1 " + GREEK + " ¶2"),
                   ("distinctions", "与埃克塞基亚斯不同：后者既是陶艺家也是画家", "S1 " + GREEK + " ¶2")])],
       "¶2 把三种署名情形并列：同一人、只画家、首字母缩写。"),

    mk("amasis", "person", "artist", "actor", "阿玛西斯（Amasis）", "Amasis",
       ["希腊", "陶艺画家"],
       "图3.01 雅典赤陶基里克斯的画家，来源据图注署名认定。",
       "The painter named in the caption of the Attic terracotta kylix shown in fig. 3.01.",
       [("名称", [("name_zh", "阿玛西斯", "S1 " + FIG + "3.01 图注")]),
        ("基本信息", [("occupation", "画家", "S1 " + FIG + "3.01 图注"),
                   ("associated_work", "约公元前540年的雅典赤陶基里克斯", "S1 " + FIG + "3.01 图注")])],
       "只由图注支撑；正文 ¶2 另列埃克塞基亚斯与欧弗洛尼奥斯，未提阿玛西斯。",
       [("creator_of", "[基里克斯](works/kylix-undated.md)", "图注写明杯面作者 [S1 " + FIG + "3.01 图注]")]),

    mk("polykleitos", "person", "artist", "actor", "波留克列特斯（Polykleitos）", "Polykleitos",
       ["希腊", "雕塑家"],
       "希腊雕塑家，来源以他设计的比例匀称的执矛人和奥林匹亚的作品为例，说明希腊人对美好艺术与建筑的骄傲。",
       "A Greek sculptor cited for the proportioned Spear Bearer and for works at Olympia as evidence of Greek "
       "pride in art and architecture.",
       [("名称", [("name_zh", "波留克列特斯", "S1 " + INTRO + " ¶3")]),
        ("基本信息", [("occupation", "雕塑家", "S1 " + INTRO + " ¶7"),
                   ("associated_work", "执矛人（Spear Bearer），比例匀称", "S1 " + INTRO + " ¶3"),
                   ("located_at", "奥林匹亚", "S1 " + INTRO + " ¶7")])],
       "¶3 讲比例匀称的执矛人；¶7 借普鲁塔克的话提奥林匹亚的波留克列特斯。两处都是来源举例。",
       [("creator_of", "[执矛人](works/spear-bearer-undated.md)", "执矛人由波留克列特斯设计 [S1 " + INTRO + " ¶3]")]),

    mk("spear-bearer-undated", "work", "other", "subject", "执矛人（Spear Bearer）", "Spear Bearer",
       ["希腊", "雕塑"],
       "波留克列特斯设计的比例匀称的雕像，来源用它作为希腊人创造美好艺术与建筑物的例证。",
       "A proportioned statue designed by Polykleitos, cited as evidence of Greek pride in art and building.",
       [("名称", [("term_zh", "执矛人", "S1 " + INTRO + " ¶3")]),
        ("基本信息", [("format_structure", "比例匀称", "S1 " + INTRO + " ¶3"),
                   ("object_type", "雕像", "S1 " + INTRO + " ¶7"),
                   ("significance", "希腊人创造美好艺术的例证", "S1 " + INTRO + " ¶3")])],
       "来源未给年代、材质与现存地点，本卡一律不补。",
       [("created_by", "[波留克列特斯](persons/polykleitos.md)", "由波留克列特斯设计 [S1 " + INTRO + " ¶3]")]),

    mk("parthenon-undated", "work", "building", "subject", "帕特农神庙（Parthenon）", "Parthenon",
       ["希腊", "建筑"],
       "希腊美好建筑物的例证；来源把它的比例关注与克里斯莫斯椅的设计相提并论。",
       "A Greek building cited as an example of fine architecture, whose concern with proportion is compared "
       "to the design of the kismos chair.",
       [("名称", [("term_original", "Parthenon", "S1 " + INTRO + " ¶3")]),
        ("基本信息", [("object_type", "建筑物", "S1 " + INTRO + " ¶3"),
                   ("design_analysis", "结构元素间的平衡美同样体现在帕特农神庙的设计上",
                    "S1 " + GREEK + " ¶6")])],
       "¶3 作为艺术骄傲的例证；希腊手工艺品段 ¶6 把它与椅子设计并列，说明同一个美学关注。"),

    mk("philon", "person", "engineer", "actor", "菲隆（Philon）", "Philon",
       ["希腊", "拜占庭", "发明家"],
       "拜占庭的发明家与力学理论家，约公元前280至公元前220年；编撰《力学纲要》，把力学一般原理用于军事与民用工程。",
       "A Byzantine inventor and theorist of mechanics (c. 280-220 BCE) whose Mechanike Syntaxis applied general "
       "principles to military and civil projects.",
       [("名称", [("name_zh", "菲隆", "S1 " + GREEK + " ¶9")]),
        ("基本信息", [("occupation", "发明家、机械装置理论家", "S1 " + GREEK + " ¶9"),
                   ("active_period", "约公元前280—公元前220年", "S1 " + GREEK + " ¶9"),
                   ("text_author_of", "《力学纲要》（Mechanike Syntaxis）", "S1 " + BYZ + " ¶3"),
                   ("text_author_of", "《气体力学》（Pneumatics）", "S1 " + BYZ + " ¶4"),
                   ("major_contributions", "力学原理用于港口、大炮、堡垒与机械玩具；水磨、弩上链条装置、自动盥洗盆",
                    "S1 " + BYZ + " ¶3–4")])],
       "希腊发明段 ¶9 给年代与地位；拜占庭段 ¶3–4 给著作与应用。来源称其为「拜占庭的早期居民希腊工程师」。",
       [("author_of", "[《力学纲要》](publications/mechanike-syntaxis.md)", "¶3 明写编撰 [S1 " + BYZ + " ¶3]"),
        ("author_of", "[《气体力学》](publications/pneumatics-hero.md)",
         "¶4 称水磨等「首次出现在他所著的《气体力学》」；书名与希罗著作重名，待核 [S1 " + BYZ + " ¶4]")]),

    mk("ctesibius", "person", "engineer", "actor", "特西比乌斯（Ctesibius）", "Ctesibius",
       ["希腊", "发明家"],
       "亚历山大的发明家，公元前285至公元前222年；撰写第一本关于压缩空气的论著，并制造第一台气泵。",
       "An inventor from Alexandria (285-222 BCE) who wrote the first treatise on compressed air and built the "
       "first air pump.",
       [("名称", [("name_zh", "特西比乌斯", "S1 " + GREEK + " ¶9")]),
        ("基本信息", [("occupation", "理论型发明家", "S1 " + GREEK + " ¶9"),
                   ("active_period", "公元前285—公元前222年", "S1 " + GREEK + " ¶9"),
                   ("major_contributions", "第一本压缩空气论著、第一台气泵", "S1 " + GREEK + " ¶9")])],
       "¶9 把他与菲隆、阿基米德、希罗并列为希腊理论型发明家；¶10 再作为「设计研究人员」的例子。"),

    mk("archimedes", "person", "theorist", "actor", "阿基米德（Archimedes）", "Archimedes",
       ["希腊", "发明家"],
       "最初作为数学家被人熟知，发现并提出机械原理，据此创造杠杆秤、滑轮组与蜗杆等模型。",
       "Known first as a mathematician, he discovered mechanical principles and built models such as the lever "
       "balance, pulley systems and the worm screw.",
       [("名称", [("name_zh", "阿基米德", "S1 " + GREEK + " ¶9")]),
        ("基本信息", [("occupation", "数学家、机械原理发现者", "S1 " + GREEK + " ¶9"),
                   ("active_period", "公元前287—公元前212年", "S1 " + GREEK + " ¶9"),
                   ("major_contributions", "杠杆秤、滑轮组、蜗杆模型", "S1 " + GREEK + " ¶9")])],
       "¶9 给原理与模型；¶11 说采用其新能源设备的设想可节约劳动力，是文献转述的推断。"),

    mk("hero-of-alexandria", "person", "theorist", "actor", "希罗（Hero of Alexandria）",
       "Hero of Alexandria", ["希腊", "发明家"],
       "亚历山大的理论家与多产实验者，约10至70年；著《气体力学》《折光仪》《弹弩》《力学》，描述螺旋压榨机、风轮与汽转球。",
       "A theorist and prolific experimenter from Alexandria (c. 10-70 CE), author of Pneumatics, Dioptra, "
       "Belopoica and Mechanics, describing the screw press, wind wheel and aeolipile.",
       [("名称", [("name_zh", "希罗", "S1 " + GREEK + " ¶9")]),
        ("基本信息", [("occupation", "理论家及多产的实验者", "S1 " + GREEK + " ¶9"),
                   ("active_period", "约10—70年", "S1 " + GREEK + " ¶9"),
                   ("text_author_of", "《气体力学》《折光仪》《弹弩》《力学》", "S1 " + GREEK + " ¶9"),
                   ("major_contributions", "螺旋压榨机、风轮、汽转球", "S1 " + GREEK + " ¶9")])],
       "¶9 给著作与装置；¶11 提「许多学者认为汽转球是早期蒸汽机」，是学界看法，本卡不升格为定论。",
       [("creator_of", "[汽转球](works/aeolipile-undated.md)", "汽转球最初由希罗设计 [S1 " + FIG + "3.03 图注]")]),

    mk("aeolipile-undated", "work", "tool", "subject", "汽转球（Aeolipile）", "Aeolipile",
       ["希腊", "机械", "蒸汽"],
       "希罗设计的旋转球装置：底部蓄水池加热，蒸汽从两喷嘴喷出产生助推力使球滚动；许多学者认为它是早期蒸汽机。",
       "A rotating sphere designed by Hero: steam from two nozzles drives the ball; many scholars regard it as "
       "an early steam engine.",
       [("名称", [("term_original", "aeolipile", "S1 " + GREEK + " ¶9")]),
        ("基本信息", [("object_type", "带底部热源的蓄水池和两喷嘴旋转球", "S1 " + GREEK + " ¶9"),
                   ("operating_mechanism", "热水顺管道流入球体，蒸汽从喷嘴喷出，产生助推力使球体滚动",
                    "S1 " + GREEK + " ¶9"),
                   ("historical_context", "许多学者认为是早期蒸汽机；图3.03 标为1世纪",
                    "S1 " + GREEK + " ¶9；" + FIG + "3.03 图注"),
                   ("alias", "希罗引擎", "S1 " + GREEK + " ¶9")])],
       "¶9 给结构与原理，图3.03 图注给设计者与年代；「早期蒸汽机」是来源保留的学界判断。",
       [("created_by", "[希罗](persons/hero-of-alexandria.md)", "图注写明最初由希罗（亚历山大）设计 [S1 " + FIG + "3.03 图注]")]),

    mk("pneumatics-hero", "publication", "monograph", "source_document", "《气体力学》（Pneumatics）",
       "Pneumatics", ["希腊", "著作"],
       "希罗的论著之一，与《折光仪》《弹弩》《力学》并列；来源还在拜占庭段提到菲隆的《气体力学》，两处书名相同需分辨。",
       "One of Hero's treatises, listed alongside Dioptra, Belopoica and Mechanics; a work with the same title "
       "is also attributed to Philon in the Byzantine section.",
       [("名称", [("title_original", "Pneumatics", "S1 " + GREEK + " ¶9")]),
        ("基本信息", [("text_author_of", "希罗", "S1 " + GREEK + " ¶9"),
                   ("scope_note", "与《折光仪》《弹弩》《力学》同列为希罗的论著", "S1 " + GREEK + " ¶9"),
                   ("disambiguation_note", "拜占庭段把《气体力学》系于菲隆名下，本卡按希罗段建卡，归属待核",
                    "S1 " + BYZ + " ¶4")])],
       "两处同名著作必须并存记录，不合并、不替来源纠正。",
       [("authored_by", "[希罗](persons/hero-of-alexandria.md)", "¶9 列为希罗论著 [S1 " + GREEK + " ¶9]")]),

    mk("mechanics-hero", "publication", "monograph", "source_document", "《力学》（Mechanics）", "Mechanics",
       ["希腊", "著作"],
       "希罗的论著之一；来源在本书中描述螺旋压榨机压榨橄榄与葡萄。",
       "A treatise by Hero in which the screw press is described being used for olives and grapes.",
       [("名称", [("title_original", "Mechanics", "S1 " + GREEK + " ¶9")]),
        ("基本信息", [("text_author_of", "希罗", "S1 " + GREEK + " ¶9"),
                   ("contents", "螺旋压榨机从橄榄中压榨橄榄油、从葡萄中萃取红酒", "S1 " + GREEK + " ¶9")])],
       "来源只给这两项内容举例，未给卷数、年代或版本。",
       [("authored_by", "[希罗](persons/hero-of-alexandria.md)", "¶9 列为希罗论著 [S1 " + GREEK + " ¶9]")]),

    mk("screw-press-undated", "work", "tool", "subject", "螺旋压榨机（Screw press）", "Screw press",
       ["希腊", "机械"],
       "希罗在《力学》中描述的装置，用于从橄榄中压榨橄榄油、从葡萄中萃取红酒。",
       "A device described by Hero in Mechanics for pressing oil from olives and wine from grapes.",
       [("名称", [("term_zh", "螺旋压榨机", "S1 " + GREEK + " ¶9")]),
        ("基本信息", [("operating_mechanism", "螺旋压榨", "S1 " + GREEK + " ¶9"),
                   ("function_use", "压榨橄榄油、萃取红酒", "S1 " + GREEK + " ¶9"),
                   ("source_of", "希罗《力学》", "S1 " + GREEK + " ¶9")])],
       "只由《力学》一段支撑；来源未给结构图或尺寸。",
       [("described_in", "[《力学》](publications/mechanics-hero.md)", "见希罗《力学》 [S1 " + GREEK + " ¶9]")
        if False else ("source_of", "[《力学》](publications/mechanics-hero.md)", "见希罗《力学》 [S1 " + GREEK + " ¶9]")]),

    mk("greek-siege-engines", "term", "technical_term", "subject", "希腊攻城机器（Greek siege engines）",
       "Greek siege engines", ["希腊", "军事", "机械"],
       "希腊制造、后被罗马采用并改进的攻城设备：投石器、龟盾攻城车与攻城槌。",
       "Siege machines made by the Greeks and later adopted and improved by the Romans: the sling, the tortoise "
       "and the battering ram.",
       [("名称", [("term_zh", "攻城机器", "S1 " + GREEK + " ¶12")]),
        ("基本信息", [("includes_unit", "投石器：显著提高弓的投掷能力", "S1 " + GREEK + " ¶12"),
                   ("includes_unit", "龟盾攻城车：以轮子驱动攻击要塞城墙，组装木板成一定角度类似房顶",
                    "S1 " + GREEK + " ¶12"),
                   ("includes_unit", "攻城槌：绳索悬挂在木框上的大型木桩，源自古代中东亚述人",
                    "S1 " + GREEK + " ¶12"),
                   ("usage_history", "后来被罗马人采用并加以改进", "S1 " + GREEK + " ¶12")])],
       "¶12 把三件设备并列，本卡按来源的分组建卡，不拆成三张无证据的薄卡。"),

    mk("greek-trireme-undated", "work", "vehicle", "subject", "三排桨座战船（Trireme）", "Trireme",
       ["希腊", "船舶"],
       "希腊造船技术在桨手驱动战船与帆船上的革新之一；来源明说大量借鉴腓尼基人和埃及人的早期设计。",
       "One of the Greek innovations in oared warships and sailing vessels, drawing heavily on earlier Phoenician "
       "and Egyptian designs.",
       [("名称", [("term_original", "trireme", "S1 " + GREEK + " ¶13")]),
        ("基本信息", [("object_type", "桨手驱动的战船", "S1 " + GREEK + " ¶13"),
                   ("derived_from", "大量借鉴腓尼基人和埃及人的早期设计", "S1 " + GREEK + " ¶13"),
                   ("historical_context", "希腊生活与海息息相关，船舶建造技术达到较高水平", "S1 " + GREEK + " ¶13")])],
       "¶13 既给革新也给借鉴来源，本卡保留这种双重表述。"),

    mk("greek-alphabet", "term", "technical_term", "subject", "希腊字母（Greek alphabet）",
       "Greek alphabet", ["希腊", "文字"],
       "约公元前1000年早期希腊人采用腓尼基字母并传播至城邦，把一些辅音变成元音，约公元前400年编制成通用字母表。",
       "Adopted from the Phoenicians around 1000 BCE, spread to the city-states, turned some consonants into "
       "vowels and standardised around 400 BCE.",
       [("名称", [("term_zh", "希腊字母", "S1 " + LETTERS + " ¶1")]),
        ("基本信息", [("derived_from", "约公元前1000年采用腓尼基字母", "S1 " + LETTERS + " ¶1"),
                   ("characteristics", "把一些腓尼基语辅音变成元音", "S1 " + LETTERS + " ¶1"),
                   ("development_period", "约公元前400年编制字母表，成为全希腊通用标准", "S1 " + LETTERS + " ¶1"),
                   ("function_use", "支撑以高水平哲学论述为特点的希腊文化", "S1 " + LETTERS + " ¶1")])],
       "¶1 给出采用、改造、标准化三步；¶2 讲石刻家开发的对称字母结构，是另一件事。"),

    mk("uncials-undated", "work", "typeface", "subject", "安色尔字体（Uncials）", "Uncials",
       ["希腊", "字体"],
       "公元2世纪希腊抄写员创造的圆形文字，写在莎草纸手稿上，成为记录希腊思想的主要方式，也见于木板、蜡板与泥板。",
       "A rounded script created by Greek scribes in the second century CE on papyrus manuscripts, also found on "
       "wood, wax and clay tablets.",
       [("名称", [("term_original", "uncials", "S1 " + LETTERS + " ¶2")]),
        ("基本信息", [("format_structure", "圆形文字", "S1 " + LETTERS + " ¶2"),
                   ("development_period", "公元2世纪", "S1 " + LETTERS + " ¶2"),
                   ("medium_material", "莎草纸手稿；亦见于木板、蜡板或泥板", "S1 " + LETTERS + " ¶2"),
                   ("function_use", "记录希腊思想的一种主要方式", "S1 " + LETTERS + " ¶2")])],
       "¶2 还给书写方向由右到左改为其他顺序的变化，本卡不把那条归给安色尔字体本身。"),

    # ---------------- 罗马工艺与工程 ----------------
    mk("roman-water-mill-undated", "work", "tool", "subject", "罗马直轮水磨（Roman water mill）",
       "Roman water mill", ["罗马", "机械", "水力"],
       "2世纪前半叶在罗马帝国广泛应用的直轮水磨；按亚当·卢卡斯的说法，还被用于锯木厂、大理石切割与锻造厂制铁。",
       "A vertical-wheel water mill widespread in the Roman Empire in the first half of the second century, "
       "used also in sawmills, marble cutting and iron forging.",
       [("名称", [("term_zh", "直轮水磨", "S1 " + ROME + " ¶1")]),
        ("基本信息", [("operating_mechanism", "水力驱动", "S1 " + ROME + " ¶1"),
                   ("development_period", "2世纪前半叶开始被广泛应用", "S1 " + ROME + " ¶1"),
                   ("applications", "锯木厂、切割大理石及锻造厂制铁", "S1 " + ROME + " ¶1"),
                   ("source_of", "亚当·卢卡斯的论述", "S1 " + ROME + " ¶1")])],
       "¶1 以「正如亚当·卢卡斯提到的」引出，是来源转述的学术判断。",
       [("source_of", "[亚当·卢卡斯](persons/adam-lucas.md)", "¶1 明确引用其说法 [S1 " + ROME + " ¶1]")]),

    mk("adam-lucas", "person", "scholar", "actor", "亚当·卢卡斯（Adam Lucas）", "Adam Lucas",
       ["罗马", "学者"],
       "来源引用其关于罗马水力利用的说法，具体涉及2世纪前半叶直轮水磨的广泛应用。",
       "A scholar cited for the claim that vertical-wheel water mills became widespread in the Roman Empire "
       "in the first half of the second century.",
       [("名称", [("name_zh", "亚当·卢卡斯", "S1 " + ROME + " ¶1")]),
        ("基本信息", [("occupation", "学者（来源引用其论述）", "S1 " + ROME + " ¶1"),
                   ("major_contributions", "罗马水力利用与直轮水磨的年代判断", "S1 " + ROME + " ¶1")])],
       "正文只给姓名与被引用的论断，未给著作名。"),

    mk("crosby-garret-helmet-undated", "work", "weapon", "subject",
       "克罗斯比·加勒特头盔（Crosby Garret Helmet）", "Crosby Garret Helmet",
       ["罗马", "军事", "金属"],
       "带自然主义面具的青铜阅兵头盔，最早可追溯至1世纪或2世纪；面甲形似年轻男性面庞，头盔形似弗里吉亚帽。",
       "A bronze parade helmet with a naturalistic face mask, dated to the first or second century; its face "
       "resembles a young man and its cap a Phrygian cap.",
       [("名称", [("term_original", "Crosby Garret Helmet", "S1 " + ROME + " ¶2")]),
        ("基本信息", [("object_type", "青铜阅兵头盔", "S1 " + ROME + " ¶2"),
                   ("date", "1世纪或2世纪", "S1 " + ROME + " ¶2"),
                   ("format_structure", "带自然主义特色面具，面甲形似年轻男性面庞", "S1 " + ROME + " ¶2"),
                   ("symbolism", "头盔类似弗里吉亚帽，象征从专制中获得自由", "S1 " + ROME + " ¶2"),
                   ("production_context", "罗马金工及铁匠的军工生产任务", "S1 " + ROME + " ¶2")])],
       "¶2 把它称为军工装备的最佳典范，并给象征解释；解释是来源陈述。"),

    mk("roman-catapults", "term", "technical_term", "subject", "罗马弹射器（Roman catapults）",
       "Roman catapults", ["罗马", "军事", "机械"],
       "罗马工程师投入的军事科技：床弩炮、轻弩炮与蝎式弩，其中蝎式弩可单人操作。",
       "Military technology developed by Roman engineers: the ballista, the carroballista and the scorpio, the "
       "last operable by one person.",
       [("名称", [("term_zh", "弹射器", "S1 " + ROME + " ¶3")]),
        ("基本信息", [("includes_unit", "床弩炮（ballista）：射击远程目标的投射工具", "S1 " + ROME + " ¶3"),
                   ("includes_unit", "轻弩炮（carroballista）：由马车驱动的可移动火炮，与弩炮联合使用",
                    "S1 " + ROME + " ¶3"),
                   ("includes_unit", "蝎式弩（scorpio）：小型类似弹弓的武器，可单人操作", "S1 " + ROME + " ¶3"),
                   ("historical_context", "攻城机械设备结构复杂，可视为人力驱动的武器装备", "S1 " + ROME + " ¶3")])],
       "¶3 把三型并列；本卡按来源分组，避免把未给独立段落的型号硬拆成薄卡。"),

    mk("glassblowing-undated", "procedure", "craft_technique", "subject", "玻璃吹制（Glassblowing）",
       "Glassblowing", ["罗马", "玻璃", "工序"],
       "公元前1世纪发明的工序：融化后的玻璃通过由内而外吹胀被塑造成容器或其他物品，有时再置于模具中成特殊形状。",
       "Invented in the first century BCE, the process inflates molten glass from within into vessels or other "
       "objects, sometimes shaped in moulds.",
       [("名称", [("term_zh", "玻璃吹制", "S1 " + ROME + " ¶6")]),
        ("基本信息", [("technique", "融化后的玻璃由内而外吹胀成型", "S1 " + ROME + " ¶6"),
                   ("development_period", "公元前1世纪", "S1 " + ROME + " ¶6"),
                   ("outputs", "容器或其他物品；有时置于模具中塑成特殊形状", "S1 " + ROME + " ¶6"),
                   ("significance", "使罗马手工艺改革中玻璃制品再次兴起", "S1 " + ROME + " ¶6")])],
       "¶6 另述玻璃切削与浮雕，本卡只收吹制工序，浮雕另见波特兰花瓶卡。"),

    mk("portland-vase-0025", "work", "other", "subject", "波特兰花瓶（Portland Vase）", "Portland Vase",
       ["罗马", "玻璃"],
       "公元前1世纪的紫罗兰双耳瓶，外层覆盖坚硬白色玻璃并雕刻人物；来源以它说明罗马玻璃切削与浮雕技艺。",
       "A violet amphora of the first century BCE coated with hard white glass and carved with figures, cited "
       "for Roman glass cutting and cameo relief.",
       [("名称", [("term_original", "Portland Vase", "S1 " + ROME + " ¶6")]),
        ("基本信息", [("date", "5—25年（图3.05 图注）", "S1 " + FIG + "3.05 图注"),
                   ("medium_material", "紫罗兰玻璃，外层覆盖坚硬白色玻璃", "S1 " + ROME + " ¶6"),
                   ("technique", "玻璃切削，将表层制成浮雕图形", "S1 " + ROME + " ¶6"),
                   ("visual_features", "雕刻一名身体略微倾斜的女性与侧面的几名裸体男性",
                    "S1 " + ROME + " ¶6"),
                   ("distinctions", "画面带神话色彩但人物不具特定性，不像希腊陶器表现具体神话故事",
                    "S1 " + ROME + " ¶6")])],
       "正文称「公元前1世纪」，图注称「5-25年」；两处并存保留，不替来源统一。"),

    mk("sella-curulis-undated", "work", "furniture", "subject", "克尔利斯椅（Sella curulis）",
       "Sella curulis", ["罗马", "家具"],
       "地方法官使用的公务家具，是一种X型折叠椅，类似埃及人和希腊人此前的设计。",
       "A magistrate's official chair, an X-shaped folding seat similar to earlier Egyptian and Greek designs.",
       [("名称", [("term_original", "sella curulis", "S1 " + ROME + " ¶5")]),
        ("基本信息", [("object_type", "X型折叠椅", "S1 " + ROME + " ¶5"),
                   ("function_use", "地方法官使用的公务家具", "S1 " + ROME + " ¶5"),
                   ("derived_from", "类似埃及人和希腊人此前的设计", "S1 " + ROME + " ¶5")])],
       "¶5 以「数量较少的公务家具」引出，与富人长沙发对照。"),

    # ---------------- 罗马标识、海报与字体 ----------------
    mk("roman-shop-signs-undated", "work", "graphic", "subject", "罗马商铺标识（Roman shop signs）",
       "Roman shop signs", ["罗马", "标识", "视觉传播"],
       "罗马街道与店铺使用的象征性图形：灌木表示酒馆，山羊指奶制品，拉磨的骡子指面包师。",
       "Symbolic images used by Roman streets and shops: a bush for a tavern, a goat for dairy and a mill mule "
       "for a baker.",
       [("名称", [("term_zh", "商铺标识", "S1 " + SIGNS + " ¶1")]),
        ("基本信息", [("visual_features", "由特定图形组成，商人把它们当作象征性标志", "S1 " + SIGNS + " ¶1"),
                   ("examples", "灌木＝酒馆；山羊＝奶制品；拉磨的骡子＝面包师", "S1 " + SIGNS + " ¶1"),
                   ("medium_material", "彩色、石头或赤陶浮雕；也有手绘", "S1 " + SIGNS + " ¶2"),
                   ("located_at", "赫库兰尼姆与庞贝废墟中发现的实例", "S1 " + SIGNS + " ¶2"),
                   ("significance", "叙事性策略把产品嵌入故事或情景，如巴克斯踩葡萄与酒馆关联",
                    "S1 " + SIGNS + " ¶3")])],
       "¶1–3 给符号体系、实物与叙事策略；¶2 的酒馆标识约公元70年，本卡只收可定位的一段。"),

    mk("libelli-undated", "work", "poster", "subject", "罗马海报（Libelli）", "Libelli",
       ["罗马", "海报", "传播"],
       "用于宣传在售地产、公布潜逃债务人及招领失物的罗马海报，由专业文字书写员写在便笺上并张贴于柱子。",
       "Roman notices advertising property for sale, announcing runaway debtors and lost items, written by "
       "professional scribes on slips and posted on columns.",
       [("名称", [("term_original", "libelli", "S1 " + SIGNS + " ¶4")]),
        ("基本信息", [("object_type", "早期海报", "S1 " + SIGNS + " ¶4"),
                   ("function_use", "公示信息及宣传贩售商品：地产、潜逃债务人、招领失物", "S1 " + SIGNS + " ¶4"),
                   ("production_context", "由专业文字书写员书写在某种材料的便笺上，张贴于柱子",
                    "S1 " + SIGNS + " ¶4"),
                   ("limitations", "书写在便笺上，传播效果受到限制", "S1 " + SIGNS + " ¶4")])],
       "¶4 另提庞贝墙上的公告（浴室开业、选举、商品广告、斗剑表演），来源称「类似公告」，不混为 libelli。"),

    mk("ordinator", "group", "occupation_group", "actor", "造字师（Ordinator）", "Ordinator",
       ["罗马", "职业", "字体"],
       "负责文字排布的人员：先用画笔把字母形状画在石头上，之后由石匠接手雕刻。",
       "The person responsible for letter layout, who painted letterforms on stone before masons carved them.",
       [("名称", [("term_original", "ordinator", "S1 " + SIGNS + " ¶5")]),
        ("基本信息", [("occupation", "负责文字排布", "S1 " + SIGNS + " ¶5"),
                   ("process_steps", "先用画笔把字母形状画在石头上，石匠随后雕刻成型", "S1 " + SIGNS + " ¶5"),
                   ("historical_context", "公共纪念碑上的皇家碑文用于记录庆祝军事胜利", "S1 " + SIGNS + " ¶5")])],
       "¶5 把造字师与石匠分工写清，本卡只记这一分工，不把碑文作者归给造字师。"),

    mk("roman-square-capitals-undated", "work", "typeface", "subject", "罗马方块大写字母（Roman square capitals）",
       "Roman square capitals", ["罗马", "字体"],
       "用于公共纪念碑皇家碑文的方形大写字母，刻在石头上；来源称其早期阶段已具形式美感，后来字体设计师几乎无法超越。",
       "Square capitals carved into public monuments for royal inscriptions, already formally perfect at an early "
       "stage according to the source.",
       [("名称", [("term_zh", "罗马方块大写字母", "S1 " + SIGNS + " ¶5")]),
        ("基本信息", [("format_structure", "方形大写字母", "S1 " + SIGNS + " ¶5"),
                   ("medium_material", "石头雕刻", "S1 " + SIGNS + " ¶5"),
                   ("function_use", "公共纪念碑上的皇家碑文，记录庆祝军事胜利", "S1 " + SIGNS + " ¶5"),
                   ("historical_context", "公元1世纪到公元3世纪王室碑文在整个罗马帝国兴起",
                    "S1 " + SIGNS + " ¶8")])],
       "¶5 讲形式与工序，¶8 讲年代与公共地位；两者合在一张卡是为了不拆散同一字体的证据。"),

    mk("capitalis-rustica-undated", "work", "typeface", "subject", "简写大写字体（Capitalis rustica）",
       "Capitalis rustica", ["罗马", "字体"],
       "罗马人发明的两种非正式简略字体之一，见于庞贝与赫库兰尼姆墙上张贴的告示；图3.07 为维吉尔梵蒂冈抄本实例。",
       "One of two informal cursive capital scripts invented by the Romans, seen on notices in Pompeii and "
       "Herculaneum; fig. 3.07 shows a Vatican Virgil manuscript.",
       [("名称", [("term_original", "capitalis rustica", "S1 " + SIGNS + " ¶8")]),
        ("基本信息", [("object_type", "简略字体", "S1 " + SIGNS + " ¶8"),
                   ("function_use", "非正式交流，见于庞贝和赫库兰尼姆古城墙壁上的告示", "S1 " + SIGNS + " ¶8"),
                   ("exemplified_by", "维吉尔梵蒂冈抄本，约400年（图3.07）", "S1 " + FIG + "3.07 图注")])],
       "¶8 与方形大写字体并列；图3.07 图注给抄本年代，不等于字体创制年代。"),

    mk("pompeii", "place", "city", "context", "庞贝（Pompeii）", "Pompeii",
       ["罗马", "遗址"],
       "罗马古城，公元79年维苏威火山爆发后掩埋；废墟中发现的标识与墙上公告是本章视觉传播材料的实物来源。",
       "A Roman city buried by the eruption of Mt. Vesuvius in 79 CE; its signs and wall notices supply the "
       "chapter's material evidence for visual communication.",
       [("名称", [("name_zh", "庞贝", "S1 " + SIGNS + " ¶2")]),
        ("基本信息", [("historical_context", "公元79年维苏威火山爆发，庞贝一片狼藉", "S1 " + SIGNS + " ¶4"),
                   ("archaeological_findings", "废墟中的标识、房屋和商店墙壁上的公告", "S1 " + SIGNS + " ¶2、4")])],
       "¶2 讲标识实物，¶4 讲火山与公告；来源未给城市建置年代。",
       [("host_of", "[罗马商铺标识](works/roman-shop-signs-undated.md)", "标识发现于庞贝废墟 [S1 " + SIGNS + " ¶2]"),
        ("occurred_at", "[维苏威火山](places/vesuvius.md)", "公元79年火山爆发 [S1 " + SIGNS + " ¶4]")]),

    mk("herculaneum", "place", "city", "context", "赫库兰尼姆（Herculaneum）", "Herculaneum",
       ["罗马", "遗址"],
       "罗马古城，废墟中发现商铺标识与墙上的非正式字体告示。",
       "A Roman city whose ruins yielded shop signs and informal script notices on walls.",
       [("名称", [("name_zh", "赫库兰尼姆", "S1 " + SIGNS + " ¶2")]),
        ("基本信息", [("archaeological_findings", "标识、手绘鞋匠标志", "S1 " + SIGNS + " ¶2"),
                   ("historical_context", "墙面告示可见简写大写字体", "S1 " + SIGNS + " ¶8")])],
       "¶2 与 ¶8 各给一类发现，来源未给城市沿革。",
       [("host_of", "[罗马商铺标识](works/roman-shop-signs-undated.md)", "标识发现于赫库兰尼姆 [S1 " + SIGNS + " ¶2]")]),

    mk("vesuvius", "place", "site", "context", "维苏威火山（Mt. Vesuvius）", "Mt. Vesuvius",
       ["罗马", "遗址"],
       "公元79年爆发的火山；来源以这次爆发作为庞贝公告材料被保存下来的时间锚点。",
       "The volcano whose eruption in 79 CE provides the chronological anchor for the preserved Pompeian notices.",
       [("名称", [("name_zh", "维苏威火山", "S1 " + SIGNS + " ¶4")]),
        ("基本信息", [("event", "公元79年爆发", "S1 " + SIGNS + " ¶4"),
                   ("historical_context", "爆发使庞贝一片狼藉，房屋和商店墙壁上的公告得以留存",
                    "S1 " + SIGNS + " ¶4")])],
       "只由 ¶4 一句话支撑，不补地质或灾情细节。"),

    mk("cumaean-alphabet", "term", "technical_term", "subject", "库迈字母（Cumaean alphabet）",
       "Cumaean alphabet", ["罗马", "文字"],
       "罗马字母的旧称，源自西方样式的希腊文字系统，经伊楚利亚人采用与发展后由古罗马人改造为书写拉丁语的字母。",
       "The former name of the Roman alphabet, derived from a western Greek script adopted by the Etruscans and "
       "further developed by the Romans for Latin.",
       [("名称", [("term_original", "Cumaean", "S1 " + SIGNS + " ¶6")]),
        ("基本信息", [("derived_from", "西方样式的希腊文字系统", "S1 " + SIGNS + " ¶6"),
                   ("historical_context", "早期罗马统治者伊楚利亚人采用并发展这一文字系统", "S1 " + SIGNS + " ¶6"),
                   ("development_period", "古罗马人把字母数量由24个缩减至23个；中世纪又添加三个成为26个",
                    "S1 " + SIGNS + " ¶6–7")])],
       "¶6 与 ¶7 被图3.06、3.07 图版隔断，段落顺序仍连续，本卡按跨块拼接处理。"),

    # ---------------- 铁器时代与大迁徙 ----------------
    mk("hallstatt", "term", "industry_name", "subject", "哈尔斯塔特文化（Hallstatt culture）",
       "Hallstatt culture", ["铁器时代", "考古学文化"],
       "前罗马时期欧洲考古遗址代表的文化，以奥地利上奥地利州哈尔斯塔特遗址的铁剑、匕首陪葬品与青铜、铁、金制品为特点。",
       "A pre-Roman European culture represented by the Hallstatt site in Upper Austria, with iron swords and "
       "daggers as grave goods and bronze, iron and gold objects.",
       [("名称", [("term_original", "Hallstatt", "S1 " + IRON + " ¶1")]),
        ("基本信息", [("time_range", "前罗马时期欧洲铁器时代", "S1 " + IRON + " ¶1"),
                   ("location", "奥地利上奥地利州哈尔斯塔特遗址", "S1 " + IRON + " ¶1"),
                   ("characteristics", "青铜容器、头盔、盾牌及马饰；内部刻复杂曲线图案，部分为动物或植物形象",
                    "S1 " + IRON + " ¶1"),
                   ("archaeological_findings", "铁剑与匕首是死者陪葬品", "S1 " + IRON + " ¶1")])],
       "¶1 先讲考古学家按材质区分前罗马与罗马时期，再给哈尔斯塔特实例。"),

    mk("la-tene", "term", "industry_name", "subject", "拉坦诺文化（La Tène culture）",
       "La Tène culture", ["铁器时代", "考古学文化"],
       "公元前450年到公元1世纪蓬勃发展的文化，之后被罗马帝国征服；分布从爱尔兰、英国到法国、西班牙与奥地利部分地区。",
       "A culture flourishing from 450 BCE to the first century CE before Roman conquest, spread from Ireland and "
       "Britain to parts of France, Spain and Austria.",
       [("名称", [("term_original", "La Tène", "S1 " + IRON + " ¶2")]),
        ("基本信息", [("time_range", "公元前450年到公元1世纪", "S1 " + IRON + " ¶2"),
                   ("geographic_range", "爱尔兰部分地区、英国、法国、西班牙和奥地利部分地区", "S1 " + IRON + " ¶2"),
                   ("membership_rule", "凯尔特人与高卢人均属已知拉坦诺文化族群", "S1 " + IRON + " ¶2"),
                   ("successor", "之后被罗马帝国征服", "S1 " + IRON + " ¶2"),
                   ("exports", "手工艺品出口至地中海区域", "S1 " + IRON + " ¶2")])],
       "¶2 给年代、分布、族群与出口；¶1 说明它与哈尔斯塔特文化并列。"),

    mk("gundestrup-cauldron-undated", "work", "product", "subject",
       "古讷斯楚普大锅（Gundestrup Cauldron）", "Gundestrup Cauldron",
       ["铁器时代", "金属", "器物"],
       "拉坦诺文化后期的银制器皿，出土于丹麦希默兰半岛，发源地仍有争议；面板带希腊神灵头像与动物形象。",
       "A silver vessel of the late La Tène period found in Himmerland, Denmark, of disputed origin, with panels "
       "showing Greek deities and animals.",
       [("名称", [("term_original", "Gundestrip Cauldron", "S1 " + IRON + " ¶2")]),
        ("基本信息", [("medium_material", "银", "S1 " + IRON + " ¶2"),
                   ("date", "公元前1世纪", "S1 " + IRON + " ¶2"),
                   ("excavated_at", "丹麦希默兰半岛", "S1 " + IRON + " ¶2"),
                   ("visual_features", "带浮雕图形的面板，每张面板有希腊神灵头像及野猪、狗、飞马等动物",
                    "S1 " + IRON + " ¶2"),
                   ("taxonomic_debate", "发源地仍极具争议", "S1 " + IRON + " ¶2")])],
       "来源拼写为 Gundestrip，本卡保留原拼写；不据常识改为 Gundestrup。"),

    mk("celts", "group", "people", "actor", "凯尔特人（Celts）", "Celts",
       ["铁器时代", "族群"],
       "来源认定为拉坦诺文化族群之一，其手工艺品出口至地中海；民族大迁徙时期被列为来自东部的游牧民族之一。",
       "Identified by the source as a La Tène people whose crafts reached the Mediterranean, and later listed "
       "among the migrating peoples.",
       [("名称", [("name_zh", "凯尔特人", "S1 " + IRON + " ¶2")]),
        ("基本信息", [("member_of", "拉坦诺文化族群", "S1 " + IRON + " ¶2"),
                   ("historical_context", "民族大迁徙时期来自东部的游牧民族之一", "S1 " + IRON + " ¶4"),
                   ("activity", "大部分精力用于战争", "S1 " + IRON + " ¶4")])],
       "¶2 与 ¶4 两处身份并列保留；来源未给族群起源地的进一步证据。"),

    mk("migration-period", "term", "period_name", "subject",
       "欧洲民族大迁徙时期（Migration Period）", "Migration Period",
       ["铁器时代", "分期"],
       "罗马铁器时代之后的日耳曼铁器时代，战事从罗马衰落绵延至约公元800年，与某些历史学家所称「中世纪早期」重合。",
       "The Germanic Iron Age following the Roman Iron Age, with warfare lasting from Rome's decline to about "
       "800 CE, overlapping with what some historians call the early Middle Ages.",
       [("名称", [("term_zh", "欧洲民族大迁徙时期", "S1 " + IRON + " ¶4")]),
        ("基本信息", [("time_range", "从罗马衰落至约公元800年", "S1 " + IRON + " ¶4"),
                   ("alias", "日耳曼铁器时代", "S1 " + IRON + " ¶4"),
                   ("historical_context", "部分族群定居并形成基本政治体系，引领欧洲中世纪到来", "S1 " + IRON + " ¶4"),
                   ("distinctions", "与中世纪早期的划分有所重合；中世纪按来源分期为早期至1000年、中期1000—1300年、后期1300—1453年",
                    "S1 " + IRON + " ¶4")])],
       "¶4 把分期、族群与中世纪三段划分写在一起；本卡只取分期口径，族群另建卡。"),

    mk("roman-iron-age", "term", "period_name", "subject", "罗马铁器时代（Roman Iron Age）",
       "Roman Iron Age", ["铁器时代", "分期"],
       "特指斯堪的纳维亚半岛、德国北部及荷兰的铁器时代，反映罗马帝国对日耳曼部族的影响。",
       "An iron age specific to Scandinavia, northern Germany and the Netherlands, reflecting Roman influence "
       "on Germanic peoples.",
       [("名称", [("term_zh", "罗马铁器时代", "S1 " + IRON + " ¶3")]),
        ("基本信息", [("geographic_range", "斯堪的纳维亚半岛、德国北部及荷兰", "S1 " + IRON + " ¶3"),
                   ("historical_context", "反映罗马帝国对日耳曼部族的影响", "S1 " + IRON + " ¶3"),
                   ("characteristics", "斯堪的纳维亚人制造铁制工具也制造铜制品，形成动物四肢缠绕的装饰风格",
                    "S1 " + IRON + " ¶3")])],
       "¶3 同时给 5 世纪铁制品分布范围与罗马铁器时代的狭义定义，本卡保留这一范围差。",
       [("successor_of", "[欧洲民族大迁徙时期](terms/migration-period.md)",
         "来源称罗马铁器时代之后是日耳曼铁器时代，即民族大迁徙时期 [S1 " + IRON + " ¶4]")]),

    mk("goths", "group", "people", "actor", "哥特人（Goths）", "Goths",
       ["铁器时代", "族群"],
       "来源在民族大迁徙时期列出的族群，分为西哥特人与东哥特人；大部分精力用于战争。",
       "Peoples listed in the Migration Period, divided into Visigoths and Ostrogoths, devoting most effort to "
       "warfare.",
       [("名称", [("term_zh", "哥特人", "S1 " + IRON + " ¶4")]),
        ("基本信息", [("includes_unit", "西哥特人（Visigoths）", "S1 " + IRON + " ¶4"),
                   ("includes_unit", "东哥特人（Ostrogoths）", "S1 " + IRON + " ¶4"),
                   ("historical_context", "民族大迁徙时期来自东部的游牧民族", "S1 " + IRON + " ¶4"),
                   ("activity", "大部分精力用于战争", "S1 " + IRON + " ¶4")])],
       "来源把西哥特、东哥特与汪达尔、法兰克等并列；本卡按「哥特人」这一总名建卡，不臆造两族的差异。"),

    mk("vandals-franks-huns", "group", "people", "actor", "汪达尔人、法兰克人与匈奴人（Vandals, Franks and Huns）",
       "Vandals, Franks and Huns", ["铁器时代", "族群"],
       "来源在民族大迁徙时期列出的三支族群，与凯尔特人、哥特人、盎格鲁-撒克逊人同列，大部分精力用于战争。",
       "Three of the peoples listed for the Migration Period alongside Celts, Goths and Anglo-Saxons, devoting "
       "most effort to warfare.",
       [("名称", [("includes_unit", "汪达尔人（Vandals）", "S1 " + IRON + " ¶4"),
                  ("includes_unit", "法兰克人（Franks）", "S1 " + IRON + " ¶4"),
                  ("includes_unit", "匈奴人（Huns）", "S1 " + IRON + " ¶4")]),
        ("基本信息", [("historical_context", "民族大迁徙时期来自东部的游牧民族", "S1 " + IRON + " ¶4"),
                   ("activity", "大部分精力用于战争", "S1 " + IRON + " ¶4"),
                   ("technological_context", "打磨铁制器物，尤其是宝剑、匕首、头盔及盾牌",
                    "S1 " + IRON + " ¶5")])],
       "来源只给名单与共同特征，没给这三支的单独事迹；合并建卡是为了不把同一句话拆成三张空卡。"),

    # ---------------- 拜占庭 ----------------
    mk("byzantium", "place", "city", "context", "拜占庭（Byzantium）", "Byzantium",
       ["拜占庭", "城市"],
       "公元前667年由希腊殖民者发现的城市，以希腊国王拜占斯命名；因地处欧亚之间而起初是贸易城市，后成为拜占庭帝国首都。",
       "A city founded by Greek colonists in 667 BCE and named after King Byzas; initially a trading city owing "
       "to its position between Europe and Asia, later the capital of the Byzantine Empire.",
       [("名称", [("term_zh", "拜占庭", "S1 " + BYZ + " ¶1")]),
        ("基本信息", [("date", "公元前667年", "S1 " + BYZ + " ¶1"),
                   ("etymology", "以希腊国王拜占斯之名命名", "S1 " + BYZ + " ¶1"),
                   ("function_use", "起初是贸易城市", "S1 " + BYZ + " ¶1"),
                   ("historical_context", "330年康斯坦丁在此重建皇宫，337年他去世后城市更名君士坦丁堡",
                    "S1 " + BYZ + " ¶1")])],
       "¶1 一行内给建城、命名、地理优势与更名；本卡保留全链条，不把「发现」改写成来源未说的「建城」。",
       [("named_after", "[拜占斯](persons/byzas.md)", "以希腊国王拜占斯之名命名 [S1 " + BYZ + " ¶1]"),
        ("renamed_from", "[君士坦丁堡](places/constantinople-0330.md)", "337年后更名 [S1 " + BYZ + " ¶1]")]),

    mk("byzas", "person", "other", "actor", "拜占斯（Byzas）", "Byzas",
       ["拜占庭", "人名"],
       "希腊国王；来源称拜占庭城以其名命名。",
       "A Greek king after whom the city of Byzantium was named, according to the source.",
       [("名称", [("name_zh", "拜占斯", "S1 " + BYZ + " ¶1")]),
        ("基本信息", [("role_description", "希腊国王", "S1 " + BYZ + " ¶1"),
                   ("name_authority_for", "拜占庭城名", "S1 " + BYZ + " ¶1")])],
       "仅由 ¶1 的命名句支撑，未给生卒年与事迹。"),

    mk("constantine", "person", "other", "actor", "康斯坦丁大帝（Constantine the Great）",
       "Constantine the Great", ["拜占庭", "罗马"],
       "罗马皇帝，330年在拜占庭重建皇宫；337年去世后该城更名君士坦丁堡。",
       "The Roman emperor who rebuilt the imperial palace at Byzantium in 330; after his death in 337 the city "
       "was renamed Constantinople.",
       [("名称", [("name_zh", "康斯坦丁大帝", "S1 " + BYZ + " ¶1")]),
        ("基本信息", [("role_description", "皇帝", "S1 " + BYZ + " ¶1"),
                   ("activity", "330年在拜占庭重建皇宫", "S1 " + BYZ + " ¶1"),
                   ("historical_context", "337年去世后城市更名君士坦丁堡", "S1 " + BYZ + " ¶1")])],
       "¶1 用「罗马康斯坦丁大帝」称呼；本卡不补在位年表。"),

    mk("constantinople-0330", "place", "city", "context", "君士坦丁堡（Constantinople）",
       "Constantinople", ["拜占庭", "城市"],
       "337年康斯坦丁大帝去世后由拜占庭更名而来的城市，延续千年，直到1453年奥斯曼土耳其进攻。",
       "The city renamed from Byzantium after Constantine's death in 337, lasting a thousand years until the "
       "Ottoman attack of 1453.",
       [("名称", [("name_zh", "君士坦丁堡", "S1 " + BYZ + " ¶1")]),
        ("基本信息", [("renamed_from", "拜占庭", "S1 " + BYZ + " ¶1"),
                   ("date", "337年更名", "S1 " + BYZ + " ¶1"),
                   ("time_range", "延续千年，至1453年", "S1 " + BYZ + " ¶1"),
                   ("historical_context", "1453年奥斯曼土耳其对其发动进攻", "S1 " + BYZ + " ¶1")])],
       "¶1 末尾原句被换行截断（「在它矗」），本卡只取可完整成立的更名与延续信息。",
       [("renamed_from", "[拜占庭](places/byzantium.md)", "337年后更名 [S1 " + BYZ + " ¶1]")]),

    mk("star-and-crescent-undated", "work", "graphic", "subject", "星月市徽（Star and crescent emblem）",
       "Star and crescent emblem", ["拜占庭", "标识"],
       "拜占庭的市徽，以星星和新月为标志；来源说其历史可追溯至苏美尔时期，并在拜占庭货币之前出现于波斯萨珊王朝硬币上。",
       "The Byzantine city emblem of star and crescent, traced by the source to Sumerian times and appearing on "
       "Sassanid coins before Byzantine currency.",
       [("名称", [("term_zh", "星月市徽", "S1 " + BYZ + " ¶2")]),
        ("基本信息", [("visual_features", "星星和新月", "S1 " + BYZ + " ¶2"),
                   ("historical_context", "历史可追溯至苏美尔时期", "S1 " + BYZ + " ¶2"),
                   ("precedent", "波斯萨珊王朝已将它做在硬币上", "S1 " + BYZ + " ¶2")])],
       "¶2 给符号与流传顺序，未给首次出现于拜占庭货币的确切年代。"),

    mk("mechanike-syntaxis", "publication", "monograph", "source_document", "《力学纲要》（Mechanike Syntaxis）",
       "Mechanike Syntaxis", ["拜占庭", "著作", "力学"],
       "菲隆编撰的大型力学著作，旨在把力学一般原理用于军事与民用工程，包括港口、大炮、堡垒与机械玩具。",
       "A large work on mechanics by Philon applying general principles to military and civil projects such as "
       "harbours, artillery, fortresses and mechanical toys.",
       [("名称", [("title_original", "Mechanike Syntaxis", "S1 " + BYZ + " ¶3")]),
        ("基本信息", [("text_author_of", "菲隆", "S1 " + BYZ + " ¶3"),
                   ("core_arguments", "把力学的一般原理用于特定工程", "S1 " + BYZ + " ¶3"),
                   ("applications", "修建港口、制造大炮、建造堡垒、制作机械玩具", "S1 " + BYZ + " ¶3")])],
       "¶3 同时说拜占庭的基督教建筑、教会艺术与工程兴趣；本卡只取著作陈述。",
       [("authored_by", "[菲隆](persons/philon.md)", "¶3 明写菲隆编撰 [S1 " + BYZ + " ¶3]")]),

    mk("automatic-wine-dispenser-undated", "work", "system", "subject",
       "自动酒壶装置（Automatic wine dispenser）", "Automatic wine dispenser",
       ["拜占庭", "机械", "自动装置"],
       "菲隆设想的自动装置：右手持酒壶的人形，把杯子放左手时激发倾倒装置，按预期将水与酒混合。",
       "An automaton imagined by Philon: a figure holding a wine jug in its right hand that pours when a cup is "
       "placed in the left, mixing water and wine as intended.",
       [("名称", [("term_zh", "自动酒壶装置", "S1 " + BYZ + " ¶4")]),
        ("基本信息", [("object_type", "类似人类的自动装置", "S1 " + BYZ + " ¶4"),
                   ("operating_mechanism", "右手持酒壶，左手放杯激发倾倒，之后按预期混合水与酒",
                    "S1 " + BYZ + " ¶4"),
                   ("text_author_of", "菲隆的设想", "S1 " + BYZ + " ¶4"),
                   ("significance", "依据基础机械原理设想多种应用，是早期综合思考手工艺品的案例",
                    "S1 " + BYZ + " ¶4")])],
       "¶4 还列水磨与弩上链条装置；本卡只收有明确操作描述的酒壶装置。",
       [("contributed_by", "[菲隆](persons/philon.md)", "¶4 明写菲隆对自动装置的兴趣 [S1 " + BYZ + " ¶4]")]),
]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--list", action="store_true")
    a = ap.parse_args()
    if a.list:
        for c in CARDS:
            print(f"{DIRS[c['typ']]}/{c['slug']}.md  {c['zh']}")
        print(f"共 {len(CARDS)} 张")
        return 0
    seen, n, skip = set(), 0, 0
    for c in CARDS:
        if c["slug"] in seen:
            raise SystemExit(f"重复 slug：{c['slug']}")
        seen.add(c["slug"])
        dest = UNITS / DIRS[c["typ"]] / f"{c['slug']}.md"
        if dest.exists() and not a.force:
            skip += 1
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(render(c), encoding="utf-8")
        n += 1
    print(f"写入 {n} 张，跳过已存在 {skip} 张 → {UNITS.relative_to(PKG)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
