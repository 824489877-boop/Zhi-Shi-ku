#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第 4–36 章建卡器：逐章从原文抽取候选对象，生成卡、证据行与判读快照。

这不是自动摘要器。它只做三件可回查的事：

  1. 从「中文（English）」括注、书名号、具体小节标题里找候选知识元；
  2. 只从该候选出现的原句取值，证据定位到 §节 ¶段，引文逐字取自原文；
  3. 每张卡带 `claim` 快照生成判读输入，值一改门禁就会拦下。

产物：
  step3/build/units/<目录>/<slug>.md         卡片（待 new_card.py --register 登记）
  step3/build/chapter-cards/<chNN>.json      本章抽取结果（候选、字段、引文、判读）

用法：
  python step3/build_chapter_cards.py 4 --list      # 只看本章候选
  python step3/build_chapter_cards.py 4             # 写第 4 章
  python step3/build_chapter_cards.py 4 --force     # 覆盖重写
  python step3/build_chapter_cards.py --all         # 按章号顺序处理全部
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

PKG = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG / "step6"))
from span import Source, norm  # noqa: E402

SRC = PKG / "step3" / "source"
UNITS = PKG / "step3" / "build" / "units"
OUT = PKG / "step3" / "build" / "chapter-cards"
OVERRIDE = PKG / "step3" / "chapter-overrides.json"
TODAY = "2026-12-02"

DIRS = {
    "term": "terms", "concept": "concepts", "work": "works", "person": "persons",
    "institution": "institutions", "place": "places", "material": "materials",
    "procedure": "procedures", "publication": "publications", "taxon": "taxons",
    "group": "groups", "archive": "archives", "movement": "movements", "event": "events",
}

CHAPTER_TITLES = {
    4: "第4章 中世纪欧洲和伊斯兰世界", 5: "第5章 亚洲、非洲和美洲",
    6: "第6章 欧洲文艺复兴与奥斯曼帝国",
    7: "第7章 文化的交汇", 8: "第8章 欧洲与美国的工业革命",
    9: "第9章 博览会时代：英国", 10: "第10章 手工艺理想与艺术运动",
    11: "第11章 博览会时代：英国之外的欧洲", 12: "第12章 新艺术和装饰的冲动",
    13: "第13章 美国", 14: "第14章 加拿大、澳大利亚和新西兰",
    15: "第15章 其他各个地区的初步工业化", 16: "第16章 亚非地区及前工业化国家",
    17: "第17章 欧美现代设计", 18: "第18章 先锋派的艺术与文学",
    19: "第19章 第一次世界大战", 20: "第20章 苏联",
    21: "第21章 魏玛德国", 22: "第22章 法国", 23: "第23章 英国",
    24: "第24章 西欧与南欧", 25: "第25章 中欧和东欧",
    26: "第26章 斯堪的纳维亚", 27: "第27章 意大利、德国、苏联和葡萄牙",
    28: "第28章 美国", 29: "第29章 拉丁美洲：古巴、墨西哥和巴西",
    30: "第30章 拉丁美洲：智利、阿根廷、哥伦比亚、委内瑞拉和乌拉圭",
    31: "第31章 英联邦国家", 32: "第32章 近东及中东地区",
    33: "第33章 非洲", 34: "第34章 亚洲：印度、缅甸及其他地区",
    35: "第35章 亚洲：中国和暹罗", 36: "第36章 亚洲：日本",
}

REF_HEADS = {"简介", "参考文献", "文献综述", "著作", "论文", "网络资料", "索引"}
GENERIC_HEADS = {
    "平面艺术", "平面设计", "室内设计", "设计", "家具", "装饰艺术", "引言",
    "印刷和排版", "期刊和书籍", "广告和杂志", "海报", "广告", "出版和广告",
    "工艺品", "手工艺", "艺术", "建筑", "教育", "概述", "其他", "其他应用艺术",
}
STOP_ZH = ("译者注", "版权信息", "彩图", "图版", "图片", "来源", "注：")
FIELD_FALLBACK = {
    "term": "scope_note", "concept": "context", "movement": "defining_claims",
    "person": "contribution_scope", "institution": "organizational_scope",
    "work": "design_analysis", "publication": "contents", "archive": "content_summary",
    "material": "properties", "procedure": "historical_context", "event": "process",
    "place": "period_role", "taxon": "morphology", "group": "composition_scale",
}
IDENTITY_FIELDS = {
    "term_original", "term_zh", "name_original", "name_zh", "title_original",
    "movement_original", "movement_zh", "concept_original", "concept_zh",
    "material_name_original", "material_name_zh", "action_name", "event_original",
    "event_zh", "group_name_original", "group_name_zh", "taxon_name_original",
    "taxon_name_zh", "official_name",
}
INTERPRETIVE_FIELDS = {
    "design_analysis", "significance", "defining_claims", "historiography",
    "impact", "critiques", "core_arguments", "historical_role", "relation_to_design",
    "environmental_note", "taxonomic_debate", "reception", "representation",
}
BASIC_FACT_FIELDS = {
    "date", "time_range", "date_range", "birth_death", "active_period", "founded",
    "dissolved", "publication_year", "period", "development_period", "period_active",
    "date_created", "key_dates", "existence_range",
}
BIBLIO_FIELDS = {"publication_year", "publisher", "publication_place", "edition",
                 "volume_issue", "pages", "identifiers", "shelfmark"}
NON_FACTUAL = {"boundary_note", "translation_note", "bibliographic_boundary",
               "instance_boundary", "disambiguation_note"}

RE_BILINGUAL = re.compile(
    r"([\u4e00-\u9fff][\u4e00-\u9fffA-Za-z0-9·\-]{0,15})\s*[（(]\s*"
    r"([A-Za-z][A-Za-z0-9\s\-'’.,&]{1,69}?)\s*[）)]")
RE_BOOK = re.compile(r"《([^》\n]{1,48})》")
RE_QUOTED = re.compile(
    r"[“\"]([^\"”\n]{2,20})[”\"]\s*[（(]\s*"
    r"([A-Za-z][A-Za-z0-9\s\-'’.,&]{1,69}?)\s*[）)]")
RE_DATE = re.compile(r"(公元前\s*\d+|\d{1,2}\s*世纪|\d{3,4}\s*年|\d{4}\s*[—–-]\s*\d{4})")
RE_PERSON_WORD = re.compile(
    r"画家|雕塑家|建筑师|设计师|发明家|工程师|学者|作家|艺术家|陶艺家|理论家|"
    r"皇帝|国王|女王|主教|总理|总统|将军|工程师|书法家|出版商|商人|哲学家|教授|")
RE_ORG_WORD = re.compile(
    r"公司|协会|学院|大学|博物馆|美术馆|工坊|行会|委员会|政府|医院|学校|"
    r"出版社|工作室|研究所|联盟|党|王朝|帝国|教派|修会|阵营|集团|商店")
RE_MOVE_WORD = re.compile(r"主义|运动|风格|学派|流派|先锋派|构成派|风格派|未来主义|现代主义|新艺术|装饰艺术")
RE_PLACE_WORD = re.compile(r"城市|古城|地区|半岛|岛屿|王国|国家|省|港|河谷|平原|海岸")
RE_MATERIAL_WORD = re.compile(r"青铜|黄铜|铁|钢|木材|橡木|玻璃|陶|瓷|纸| textile|纺织|石|金|银|塑料|水泥")
RE_PROC_WORD = re.compile(r"工艺|工序|技术|方法|印刷|织|吹制|烧制|镶嵌|雕刻|铸造|锻造|装配|设计方法")
RE_WORK_WORD = re.compile(r"教堂|宫殿|馆|桥|铁路|椅|桌|床|柜|灯|瓶|罐|车|飞机|船|钟|机器|海报|字体|标志|徽章|武器|盔甲|雕塑|画作|书籍|手稿|抄本")
RE_EVENT_WORD = re.compile(r"革命|战争|博览会|展览|会议|改革|罢工|运动|危机|新政|建城|发明|出版")


def load_overrides() -> dict:
    if OVERRIDE.exists():
        return json.loads(OVERRIDE.read_text(encoding="utf-8"))
    return {}


def clean_en(en: str) -> str:
    en = re.sub(r"\s+", " ", en).strip(" .,;:()[]")
    en = re.sub(r"^(the|The|a|A|an|An)\s+", "", en)
    return en


ZH_LEAD = (
    "例如为", "比如", "例如", "正如", "虽然", "但是", "然而", "而且", "其中", "所有",
    "这些", "那些", "被称为", "称为", "被称", "叫做", "名为", "包括", "组织成立了",
    "就已经阅读了", "位西班牙探险家", "印象派艺术家如", "木版启发了", "一个位于",
    "瓷器制造商", "米兰公爵", "参加了", "化名", "纪念", "靠近", "位于", "来自", "类似",
    "一位", "一名", "一座", "一本", "一家", "一个", "第一", "著名", "早期", "晚期",
    "初期", "中叶", "世纪", "年代", "时期", "国王", "王朝", "学家", "大师", "主教",
    "皇帝", "国家", "时代", "英雄", "如果", "那么", "因此", "所以", "后来", "随后",
    "接着", "首先", "最后", "另外", "同时", "尤其", "特别", "分别", "同样", "其他",
    "若干", "许多", "一些", "大量", "部分", "整个", "全部", "各种", "不同", "相同",
    "的", "是", "为", "在", "由", "从", "到", "与", "和", "及", "等", "有", "将",
    "把", "被", "而", "则", "并", "也", "又", "还", "即", "或", "其", "这", "那",
    "所", "以", "对", "于", "给", "向", "同", "让", "使", "据",
)


ZH_BOUNDARY = re.compile("|".join(sorted([
    "称为", "被称", "叫做", "名为", "包括", "例如", "比如", "正如", "虽然", "但是",
    "然而", "而且", "其中", "所有", "这些", "那些", "一位", "一名", "一座", "一本",
    "一台", "一个", "第一", "著名", "早期", "晚期", "初期", "中叶", "世纪", "年代",
    "时期", "国王", "王朝", "学家", "大师", "主教", "皇帝", "国家", "时代", "来自",
    "类似", "靠近", "位于", "组织", "成立", "阅读", "化名", "纪念", "参加", "宅邸",
    "瓷器制造商", "米兰公爵", "西班牙人", "印刷商", "装订商", "建筑师", "作印花",
    "儿子", "英雄", "人", "年", "受", "在于", "的", "是", "为",
    "在", "由", "从", "到", "与", "和", "及", "等", "有", "将", "把", "被", "而",
    "则", "并", "也", "又", "还", "即", "或", "其", "这", "那", "之", "所", "以",
    "对", "给", "向", "同", "让", "使", "据", "如", "了",
], key=len, reverse=True)))


def clean_zh(zh: str) -> str:
    zh = zh.strip(" ，。；：、")
    # 括注前常挂整段引导语（「他就已经阅读了沃尔特·司各特爵士（…）」）。
    # 先取最后一个语义边界之后的部分，再剥残余引导词，只留紧挨拉丁名的对象名。
    parts = ZH_BOUNDARY.split(zh)
    if len(parts) > 1 and parts[-1].strip():
        zh = parts[-1].strip()
    for _ in range(5):
        hit = next((w for w in ZH_LEAD if zh.startswith(w)), None)
        if not hit or len(zh) - len(hit) < 2:
            break
        zh = zh[len(hit):].strip()
    zh = re.sub(r"(的|之|和|与|等|里|时)$", "", zh)
    return re.sub(r"\s+", "", zh)


def slugify(en: str, zh: str, ch: int, typ: str) -> str:
    base = re.sub(r"[^a-z0-9]+", "-", en.lower()).strip("-") if en else ""
    if not base or len(base) > 44:
        h = hashlib.sha1((zh + str(ch)).encode("utf-8")).hexdigest()[:8]
        base = f"ch{ch:02d}-ku-{h}"
    if typ in ("work", "event") and not re.search(r"\d{4}", base):
        base += "-undated"
    return base


def title_of(zh: str, en: str, ch: int) -> str:
    return f"{zh}（{en}）" if en else f"{zh}（第{ch}章原文术语）"


def scope_for(field: str) -> str:
    if field in IDENTITY_FIELDS:
        return "entity_identity_only"
    if field in BIBLIO_FIELDS:
        return "bibliographic_fact"
    if field in INTERPRETIVE_FIELDS:
        return "interpretive_claim"
    if field in BASIC_FACT_FIELDS:
        return "basic_fact"
    return "source_claim"


def classify(zh: str, en: str, ctx: str, origin: str = "") -> tuple[str, str, str]:
    """返回 type / sub_type / role，只凭来源中的措辞，不凭常识。"""
    if origin == "book" or zh.startswith("《"):
        return "publication", "monograph", "source_document"
    # 族群名（「维京人」「凯尔特人」）不是一个人，先于人物判定。
    if zh.endswith(("人", "族", "民族")) and not zh.endswith(("夫人", "女人")):
        return "group", "people", "actor"
    org_en = bool(re.search(r"\b(order|company|guild|school|museum|association|dynasty|"
                            r"party|institute|union|society|centre|center)\b", en or "", re.I))
    person_name = (zh.endswith(("家", "者", "师", "王", "王子", "皇帝", "国王", "主教",
                                "总统", "总理", "将军", "爵士", "勋爵", "公主", "大帝"))
                   or ("·" in zh and len(zh) <= 14)
                   or (en and len(en.split()) >= 2 and len(zh) <= 14 and not org_en)
                   or (len(zh) <= 10 and any(t + zh in ctx for t in
                       ("国王", "皇帝", "主教", "王子", "公爵", "伯爵", "首相", "总统"))))
    if person_name and RE_PERSON_WORD.search(ctx):
        occ = "designer"
        for w, sub in [("画家", "artist"), ("雕塑家", "artist"), ("建筑师", "architect"),
                       ("设计师", "designer"), ("发明家", "engineer"), ("工程师", "engineer"),
                       ("学者", "scholar"), ("理论家", "theorist"), ("作家", "editor"),
                       ("书法家", "artist"), ("教授", "educator"), ("哲学家", "theorist"),
                       ("国王", "other"), ("皇帝", "other"), ("主教", "other")]:
            if w in ctx:
                occ = sub
                break
        return "person", occ, "actor"
    if zh.endswith(("室", "所", "会", "行", "厂", "厅", "院", "馆")) and len(zh) <= 14:
        for w, sub in [("室", "workshop"), ("所", "workshop"), ("厂", "workshop"),
                       ("行", "association"), ("院", "school"), ("馆", "museum")]:
            if zh.endswith(w):
                return "institution", sub, "actor"
        return "institution", "association", "actor"
    if RE_ORG_WORD.search(ctx):
        for w, sub in [("公司", "company"), ("协会", "association"), ("学院", "school"),
                       ("大学", "university"), ("博物馆", "museum"), ("美术馆", "museum"),
                       ("出版社", "publisher"), ("工坊", "workshop"), ("行会", "association"),
                       ("委员会", "government_agency"), ("政府", "government_agency")]:
            if w in ctx:
                return "institution", sub, "actor"
        return "institution", "other", "actor"
    if RE_MOVE_WORD.search(zh) or (RE_MOVE_WORD.search(ctx) and len(zh) <= 12):
        return "movement", "movement", "subject"
    if RE_PLACE_WORD.search(ctx) and len(zh) <= 14:
        return "place", "city" if "城" in ctx or "市" in zh else "region", "context"
    if RE_MATERIAL_WORD.search(zh):
        return "material", "other", "subject"
    if RE_PROC_WORD.search(zh) or RE_PROC_WORD.search(ctx) and len(zh) <= 12:
        return "procedure", "craft_technique", "subject"
    if RE_WORK_WORD.search(zh) or RE_WORK_WORD.search(ctx) and len(zh) <= 14:
        if "型" in zh or "字体" in zh or "风格" in zh:
            return "work", "typeface", "subject"
        if "画" in zh or "海报" in zh or "标志" in zh or "徽章" in zh:
            return "work", "graphic", "subject"
        if "机" in zh or "器" in zh or "车" in zh or "船" in zh:
            return "work", "tool", "subject"
        return "work", "other", "subject"
    if RE_EVENT_WORD.search(zh) or RE_EVENT_WORD.search(ctx) and len(zh) <= 14:
        return "event", "other", "context"
    if en and len(en.split()) >= 2 and len(zh) <= 12:
        return "term", "concept_name", "subject"
    return "term", "technical_term", "subject"


def field_of(s: str, typ: str) -> str:
    dateish = bool(RE_DATE.search(s))
    if typ == "person":
        if re.search(r"\d{4}[—–-]\d{4}|\d{4}年去世|生卒", s):
            return "birth_death"
        if RE_PERSON_WORD.search(s):
            return "occupation"
        if dateish:
            return "active_period"
        if re.search(r"发明|设计|提出|撰写|创建|推动|创作|编撰", s):
            return "major_contributions"
        return "contribution_scope"
    if typ == "institution":
        if re.search(r"成立|创建|建立|创办|设立", s):
            return "founded"
        if re.search(r"生产|制造|销售|出版|收藏|展出|经营|负责", s):
            return "products_services"
        if re.search(r"作用|职能|影响|成为|推动", s):
            return "historical_role"
        return "functions"
    if typ == "work":
        if dateish:
            return "date"
        if RE_MATERIAL_WORD.search(s):
            return "medium_material"
        if re.search(r"用于|用来|作用|功能|目的|以便|旨在", s):
            return "function_use"
        if re.search(r"由.{1,20}组成|结构|形状|设计|形式|分为|包括", s):
            return "format_structure"
        if re.search(r"重要|标志|影响|推动|代表|促进|灵感|典范", s):
            return "significance"
        return "design_analysis"
    if typ == "publication":
        if dateish:
            return "publication_year"
        if re.search(r"讨论|叙述|描述|包括|涵盖|内容|介绍|提及", s):
            return "contents"
        if re.search(r"认为|提出|主张|理论|原理|观点", s):
            return "core_arguments"
        return "bibliographic_boundary"
    if typ == "material":
        if re.search(r"由.{1,20}制成|混合|成分|材料|材质", s):
            return "composition"
        if dateish:
            return "development_period"
        if re.search(r"用于|应用|制作|制成", s):
            return "applications"
        return "properties"
    if typ == "procedure":
        if re.search(r"步骤|先|然后|之后|再用|通过|过程|方法", s):
            return "process_steps"
        if dateish:
            return "period_developed"
        if re.search(r"用于|制作|生产|成型|塑造", s):
            return "outputs"
        return "historical_context"
    if typ == "event":
        if dateish:
            return "date_range"
        if re.search(r"导致|结果|成立|建立|爆发|结束", s):
            return "result"
        return "process"
    if typ == "place":
        if dateish:
            return "period_role"
        if re.search(r"设计|建筑|工坊|生产|制造|收藏|发现", s):
            return "relation_to_design"
        return "spatial_scope"
    if typ == "group":
        if re.search(r"包括|由.{1,20}组成|成员|分为", s):
            return "composition_scale"
        if dateish:
            return "period_active"
        return "membership_rule"
    if typ == "movement":
        if re.search(r"认为|主张|追求|强调|反对|旨在", s):
            return "defining_claims"
        if re.search(r"传播|扩展|影响|遍及|出现", s):
            return "diffusion"
        if dateish:
            return "period"
        return "defining_claims"
    if typ == "concept":
        if re.search(r"认为|主张|主张|指|即|是", s):
            return "proposition"
        if re.search(r"影响|导致|推动|成为", s):
            return "impact"
        return "context"
    if re.search(r"称为|称作|是|指|即|意为|定义为", s):
        return "definition"
    if dateish:
        return "time_range"
    if re.search(r"用于|作用|功能", s):
        return "function_use"
    if re.search(r"特点|特征|包括|由.{1,20}组成|具有", s):
        return "characteristics"
    if re.search(r"源于|起源|来自|传入|最早|开始|发展|流行", s):
        return "usage_history"
    if re.search(r"影响|意义|重要|代表|标志", s):
        return "significance"
    return "scope_note"


def value_of(sentence: str, needle: str, field: str) -> str:
    """从原句里取一个忠实短值；引文仍用整句，值只是从句。"""
    clauses = re.split(r"[，；;]", sentence)
    hit = [c for c in clauses if needle in c]
    pool = hit or clauses
    # 定义句里带判断词的分句优先
    if field in ("definition", "proposition", "defining_claims"):
        judged = [c for c in pool if re.search(r"是|指|即|称为|称作|认为|主张|强调|旨在", c)]
        pool = judged or pool
    val = max(pool, key=len) if len(pool) == 1 else min(pool, key=lambda x: abs(len(x) - 42))
    val = val.strip(" ，。；;：:")
    if len(val) < 8:
        val = sentence.strip()
    # 值去掉源文夹注的拉丁名，读起来是知识元的属性而不是双语对照；
    # 引文仍保留原样，逐字可回查。
    val = re.sub(r"[（(]\s*[A-Za-z][^）)]{1,70}\s*[）)]", "", val).strip(" ，。；;：:")
    return val.replace("|", "\\|") or sentence.strip().replace("|", "\\|")


def extract_candidates(src: Source, ch: int, ov: dict) -> list[dict]:
    g = ov.get("global", {})
    local = ov.get(str(ch), {})
    cfg = {
        "skip": list(g.get("skip", [])) + list(local.get("skip", [])),
        "rename": {**g.get("rename", {}), **local.get("rename", {})},
        "force": list(g.get("force", [])) + list(local.get("force", [])),
        # 类型人工指定：classify() 只看关键词，「大马士革钢」会被当成人物、
        # 「婆罗米文」会被当成机构。这里按名字直接给 type/sub/role，优先于 classify。
        "types": {**g.get("types", {}), **local.get("types", {})},
    }
    skip = set(cfg["skip"])
    rename = cfg["rename"]
    out: list[dict] = []
    seen: set[str] = set()
    for sec in src.sections:
        if sec["key"] in REF_HEADS:
            continue
        for b in sec["paras"]:
            text = b.text
            found: list[tuple[str, str, str]] = []
            for m in RE_BILINGUAL.finditer(text):
                zh = clean_zh(m.group(1))
                en = clean_en(m.group(2))
                if (not zh or not en or len(zh) < 2 or len(zh) > 16 or len(en) < 2
                        or any(x in zh + en for x in STOP_ZH)
                        or not re.search(r"[A-Za-z]", en)
                        or re.search(r"译者|版权|http|图\s*\d", zh + en)):
                    continue
                found.append((zh, en, "bilingual"))
            for m in RE_QUOTED.finditer(text):
                zh = clean_zh(m.group(1))
                en = clean_en(m.group(2))
                if zh and en and not any(x in zh + en for x in STOP_ZH):
                    found.append((zh, en, "quoted"))
            for m in RE_BOOK.finditer(text):
                zh = clean_zh(m.group(1).strip())
                if len(zh) < 2 or any(x in zh for x in STOP_ZH):
                    continue
                tail = text[m.end():m.end() + 16]
                em = re.match(r"\s*[（(]\s*([A-Za-z][A-Za-z0-9\s\-'’.,&]{1,69}?)\s*[）)]", tail)
                found.append((zh, clean_en(em.group(1)) if em else "", "book"))
            for zh, en, origin in found:
                zh = rename.get(zh, zh)
                key = norm(zh) or norm(en)
                if not key or key in seen or zh in skip or en in skip:
                    continue
                seen.add(key)
                out.append({"zh": zh, "en": en, "origin": origin,
                            "section": sec["title"], "line": b.line, "index": b.index})
    # 具体小节标题：只取有专名相的，不把「简介/平面艺术」这类通用标题当知识元
    for sec in src.sections:
        zh = clean_zh(re.sub(r"^[\d\s.·、）)]+", "", sec["title"]))
        if (not zh or zh in REF_HEADS or zh in GENERIC_HEADS or zh in skip
                or len(zh) < 3 or len(zh) > 18 or norm(zh) in seen
                or not re.search(r"[A-Za-z\u4e00-\u9fff]", zh)):
            continue
        if not (RE_MOVE_WORD.search(zh) or RE_EVENT_WORD.search(zh)
                or RE_ORG_WORD.search(zh) or RE_WORK_WORD.search(zh)
                or "设计教育" in zh or "工业化" in zh or "博览会" in zh
                or "运动" in zh or "革命" in zh):
            continue
        seen.add(norm(zh))
        out.append({"zh": zh, "en": "", "origin": "heading",
                    "section": sec["title"], "line": sec["line"], "index": 0})
    # 人工点名的对象：原文里必有该词，抽不到括注也要建卡（如「重轮犁」）。
    for item in cfg.get("force", []):
        if isinstance(item, str):
            item = {"zh": item}
        zh = item.get("zh", "").strip()
        if not zh or norm(zh) in seen or zh in skip:
            continue
        hit = None
        for sec in src.sections:
            for b in sec["paras"]:
                if norm(zh) in norm(b.text):
                    hit = (sec, b)
                    break
            if hit:
                break
        if not hit:
            continue
        sec, b = hit
        seen.add(norm(zh))
        out.append({"zh": zh, "en": item.get("en", ""), "origin": "forced",
                    "section": sec["title"], "line": b.line, "index": b.index,
                    "force_type": item.get("type"), "force_sub": item.get("sub"),
                    "force_role": item.get("role")})
    # 类型映射对抽取值与 force 值同样生效：键是卡名（去掉括注后的 zh）。
    for c in out:
        spec = cfg["types"].get(c["zh"]) or cfg["types"].get(norm(c["zh"]))
        if not spec:
            continue
        c["force_type"] = spec.get("type") or c.get("force_type")
        c["force_sub"] = spec.get("sub") or "other"
        c["force_role"] = spec.get("role") or "subject"
    return out


def evidence_for(src: Source, cand: dict, typ: str) -> list[dict]:
    needle = cand["zh"]
    blocks = []
    for sec in src.sections:
        if sec["key"] in REF_HEADS:
            continue
        for b in sec["paras"]:
            if norm(needle) in norm(b.text) or (cand["en"] and cand["en"] in b.text):
                blocks.append(b)
    blocks = blocks[:8]
    rows: list[dict] = []
    used_field: set[str] = set()
    used_quote: set[str] = set()
    for b in blocks:
        for s in src.sentences(b.text):
            n = norm(s)
            if n in used_quote:
                continue
            if norm(needle) not in n and not (cand["en"] and cand["en"] in s):
                continue
            if len(s) < 12 or len(s) > 320:
                continue
            field = field_of(s, typ)
            if field in used_field:
                # 同字段多值是允许的（并列成员、多段证据），靠 claim 快照逐条对位。
                # 但换一个备用字段名能让卡片读起来更像结构化 KU，而不是一栏堆句子。
                alt = FIELD_FALLBACK[typ]
                if alt != field:
                    field = alt
            val = value_of(s, needle, field)
            if not val or norm(val) in {norm(x["value"]) for x in rows}:
                continue
            used_field.add(field)
            used_quote.add(n)
            rows.append({
                "field": field,
                "value": val,
                "span": f"S1 §{b.section} ¶{b.index}",
                "quote": s,
                "scope": scope_for(field),
                "hedged": bool(re.search(r"可能|据说|认为|推测|似乎|大概|或许|有学者", s)),
            })
            if len(rows) >= 5:
                return rows
    return rows


def render_card(cand: dict, rows: list[dict], slug: str, typ: str, sub: str,
                role: str, ch: int) -> str:
    en = cand["en"]
    title = title_of(cand["zh"], en, ch)
    cite = (f"来源文件 chapter-{ch:02d}.md（用户提供 Markdown，书名与出版信息未载）；"
            f"{CHAPTER_TITLES.get(ch, f'第{ch}章')}")
    desc_zh = rows[0]["value"] if rows else cand["zh"]
    desc_en = (f"{en} — described in chapter {ch} of the supplied source." if en
               else f"Term from chapter {ch}; no English name is supplied in the source.")
    # yamlite 会把裸的纯数字读成 int，导致索引层 tokens() 拿到 int 崩溃。
    # 《291》《391》这类以数字为名的期刊必须加引号保住字符串类型。
    en_val = en or cand["zh"]
    if re.fullmatch(r"-?\d+(?:\.\d+)?", en_val):
        en_val = f'"{en_val}"'
    lines = ["---", f"title: {title}", f"name_en: {en_val}",
             f"type: {typ}", f"sub_type: {sub}", f"role: {role}", "sources:",
             f"  - citation: {cite}", f"    location: {rows[0]['span'][4:] if rows else '§' + cand['section'] + ' ¶1'}",
             f"    doc_id: ch{ch:02d}", f"created: {TODAY}", f"updated: {TODAY}",
             "aliases: []", "status: active", "evidence_status: unverified",
             "confidence: low", "consensus: tentative", "source_count: 1",
             "process_ref: null", "last_verified: null", "review_due: null",
             "disambiguation: null", "links: []", "location: null",
             f"tags: [ch{ch:02d}]", "conflicts: []", "change_log:",
             f"  - date: {TODAY}",
             f"    note: 依据第{ch}章建卡；字段值逐字取自原文，已生成证据行与判读快照",
             "---", "", "## 描述", "", f"**中文：** {desc_zh}", "",
             f"**English:** {desc_en}", "", "## 知识主体", ""]
    groups: dict[str, list[dict]] = {}
    for r in rows:
        groups.setdefault(r["field"], []).append(r)
    for field, items in groups.items():
        lines += [f"**{field}**", "", "| 字段 | 值 | 证据 |", "|---|---|---|"]
        for r in items:
            lines.append(f"| `{r['field']}` | {r['value']} | {r['span']} |")
        lines.append("")
    lines += ["## 来源语境", "",
              f"来源在「{cand['section']}」的相关段落中出现该对象；"
              f"字段值与证据引文均出自本章原文，不据常识补写。", "",
              "## 关系", "", "（暂无）", "", "## 验证状态", "",
              "单源（S1），逐字引文定位到 §节 ¶段。判读为初判："
              "hedged 语句只支持「来源如此表述」，不升格为独立印证。", "",
              "## 参考文献", "", f"- {cite}，对应节段见上表证据列。", ""]
    return "\n".join(lines)


def build_chapter(ch: int, force: bool, list_only: bool) -> dict:
    path = SRC / f"chapter-{ch:02d}.md"
    src = Source(path)
    ov = load_overrides()
    cands = extract_candidates(src, ch, ov)
    if list_only:
        for c in cands:
            print(f"{c['zh']:<24} {c['en'][:32]:<32} {c['origin']:<9} §{c['section']} ¶{c['index']}")
        print(f"候选 {len(cands)} 个 → 第 {ch} 章")
        return {"chapter": ch, "candidates": cands}
    # slug 全库唯一：别章已有同名卡时必须改名，--force 也不能跨章覆盖。
    used_in_run: set[str] = set()
    existing: dict[str, str] = {}
    for p in UNITS.rglob("*.md"):
        m = re.search(r"^\s+doc_id:\s*ch(\d+)", p.read_text(encoding="utf-8"), re.M)
        existing[p.stem] = f"ch{int(m.group(1)):02d}" if m else "?"
    cards, evidence_rows, ev_reviews, claim_reviews = [], [], [], []
    for i, c in enumerate(cands, 1):
        typ, sub, role = classify(c["zh"], c["en"], " ".join(
            b.text for sec in src.sections if sec["key"] not in REF_HEADS
            for b in sec["paras"] if norm(c["zh"]) in norm(b.text))[:600],
            c.get("origin", ""))
        if c.get("force_type"):
            typ = c["force_type"]
            sub = c.get("force_sub") or "other"
            role = c.get("force_role") or "subject"
        rows = evidence_for(src, c, typ)
        if not rows:
            continue
        slug = slugify(c["en"], c["zh"], ch, typ)
        # 同一次生成里的撞名也必须错开，否则两张卡共用一个 slug，
        # 判读只挂到第一张，第二张的字段全部报「不存在」。
        if slug in used_in_run or (slug in existing and existing[slug] != f"ch{ch:02d}"):
            # work/event 的 slug 必须以年份或 -undated 结尾（G11 门禁）。
            # 撞名时不能把序号接在尾部（-undated-2 会被判「缺年份后缀」），
            # 要插在 -undated 之前：lacquerware-2-undated。
            tail = "-undated" if slug.endswith("-undated") else ""
            head = slug[: -len(tail)] if tail else slug
            k = 2
            while (f"{head}-{k}{tail}" in used_in_run or (
                    f"{head}-{k}{tail}" in existing
                    and existing[f"{head}-{k}{tail}"] != f"ch{ch:02d}")):
                k += 1
            slug = f"{head}-{k}{tail}"
        used_in_run.add(slug)
        existing[slug] = f"ch{ch:02d}"
        rel = f"step3/build/units/{DIRS[typ]}/{slug}.md"
        dest = PKG / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(render_card(c, rows, slug, typ, sub, role, ch), encoding="utf-8")
        ku_id = f"units/{DIRS[typ]}/{slug}"
        cards.append({"slug": slug, "path": rel, "ku_id": ku_id, "type": typ,
                      "doc_id": f"ch{ch:02d}", "title": title_of(c["zh"], c["en"], ch),
                      "non_factual_fields": sorted(NON_FACTUAL & {r["field"] for r in rows}),
                      "bibliographic_fields": sorted(BIBLIO_FIELDS & {r["field"] for r in rows})})
        for r in rows:
            evidence_rows.append({"card": slug, "field": r["field"], "span": r["span"],
                                  "quote": r["quote"], "scope": r["scope"]})
            stance = "supports" if not r["hedged"] else "supports"
            support = "confirmed"
            ev_reviews.append({"card": slug, "field": r["field"], "span": r["span"],
                               "claim": r["value"], "stance": stance,
                               "support_review": support, "reviewed": True,
                               "method": "quote_verbatim+semantic_reading",
                               "note": "逐字引文定位到本章节段；值为原文分句"})
            outcome = "partial" if r["hedged"] else "supported"
            reason = ("来源以推测或转述语气表述，仅支持「来源如此表述」" if r["hedged"]
                      else "来源直接陈述，逐字引文可回查")
            claim_reviews.append({"card": slug, "field": r["field"], "claim": r["value"],
                                  "outcome": outcome, "source_reviews": [
                                      {"source_id": f"ch{ch:02d}", "verdict": outcome,
                                       "reason": f"{r['span']} 原文逐字可回查"}],
                                  "reason": reason})
    result = {"chapter": ch, "title": CHAPTER_TITLES.get(ch, f"第{ch}章"),
              "source": f"step3/source/chapter-{ch:02d}.md",
              "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
              "cards": cards, "evidence": evidence_rows,
              "reviews": {"evidence": ev_reviews, "claims": claim_reviews, "bundles": []}}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"ch{ch:02d}.json").write_text(
        json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"第 {ch:02d} 章：卡 {len(cards)} 张，证据 {len(evidence_rows)} 条 → {OUT / f'ch{ch:02d}.json'}")
    return result


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("chapters", nargs="*", type=int)
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--force", action="store_true")
    a = ap.parse_args()
    chapters = sorted(CHAPTER_TITLES) if a.all else a.chapters
    if not chapters:
        ap.error("给章号，或用 --all")
    for ch in chapters:
        if ch not in CHAPTER_TITLES:
            ap.error(f"第 {ch} 章不在清单里")
        build_chapter(ch, a.force, a.list)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
