#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
My-Agent KDS · 第二步生成器（零依赖，Python 3.9+）

读：step2/extracted/sources.json（源文件抽取结果）
    catalog/types.json（12 类字段契约）
    catalog/metadata.json（元数据与正文节）
    profile/<profile>.json（域画像）

写：step2/build/
    20-instance-contract.md        一张卡的确切形态
    21-type-instance-contract.md   12 类的分组小节与字段落位
    22-instance.schema.json        机器 schema
    23-skeletons/<type>.md         12 份空白骨架
    24-portable-prompt-v2.md       可粘贴给其他大模型的完整提示词
    24b-portable-prompt-v2.compact.md
    25-extraction-report.md        抽取与适配报告

用法：
  python build_instances.py
  python build_instances.py --check
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PKG = ROOT.parent
BUILD = ROOT / "build"
SKEL = BUILD / "skeletons"
SRC_JSON = ROOT / "extracted" / "sources.json"
SECTION_MAP_FILE = ROOT / "section-map.json"
SECTION_MAP: dict = {"types": {}}
DOMAIN_PRED_FILE = PKG / "catalog" / "predicates-domain.json"
DOMAIN_PRED: dict = {"predicates": []}
ROLES_FILE = PKG / "catalog" / "roles.json"
ADMISSION_FILE = PKG / "catalog" / "admission.json"
ROLES: dict = {"roles": []}
ADMISSION: dict = {"questions": [], "verdicts": [], "rules": []}

LEVEL_ZH = {"core": "主干", "conditional": "条件", "optional": "可选"}
META_LEVEL_ZH = {"required": "必填", "derived": "派生", "optional": "可选"}

# 源与域的已知偏差，生成时逐类提示（不影响字段，只影响读法）。
TYPE_NOTES = {
    "place": "源分册把建筑列为 place 的 building 子类；本域建筑归 work，故 place 只收城市、区域、地段、园区，源侧建筑分组不启用。",
    "publication": "源分册是文献（archive）卷。题名、责任者、版本、出版四组直接适用；通信对象、成文两组只属档案，不启用。",
    "archive": "源分册是文献卷，全部适用；与 publication 共用分册，靠 type 与目录区分，不靠字段。",
    "concept": "源侧无独立分册，借术语卷的写法；本域已按观念的内容重排小节，不套术语的释义表。",
    "movement": "源侧无独立分册，借术语卷；第三步出现 ≥5 个可区分实例后单列分册，否则降级为 term。",
    "material": "源侧无独立分册，借术语卷；第三步出现 ≥5 个可区分实例后单列分册，否则降级为 term。",
}

# 类型 → 源分册。编号见 PNP 按类型目录；没有独立分册的类型由此处说明派生路径。
TYPE_VOLUME = {
    "person": ("person", "PNP 01 人物分册"),
    "institution": ("institution", "PNP 03 机构分册"),
    "place": ("place", "PNP 04 地点分册（含 building 子类）"),
    "work": ("work", "PNP 05 作品分册"),
    "publication": ("archive", "PNP 06 文献分册：题名/责任者/版本/出版 四组直接适用，通信与成文两组不适用"),
    "archive": ("archive", "PNP 06 文献分册"),
    "term": ("term", "PNP 07 术语分册"),
    "concept": ("term", "PNP 07 术语分册：观念沿用术语的释义/辨析两组；第三步出现 ≥5 实例后单列"),
    "movement": ("term", "PNP 07 术语分册：流派沿用名称/释义/历史用法；第三步出现 ≥5 实例后单列"),
    "material": ("term", "PNP 07 术语分册：材料沿用名称/基本信息/历史用法；第三步出现 ≥5 实例后单列"),
    "procedure": ("procedure", "PNP 08 程序分册"),
    "event": ("event", "PNP 09 事件分册"),
}

# 源分册的目录按源体系命名（PNP 用 04-knowledge）。本域沿用搭建手册的 03-knowledge 布局。
DIR_OVERRIDE = {
    "person": "03-knowledge/units/persons/",
    "institution": "03-knowledge/units/institutions/",
    "work": "03-knowledge/units/works/",
    "publication": "03-knowledge/units/publications/",
    "archive": "03-knowledge/units/archives/",
    "term": "03-knowledge/units/terms/",
    "concept": "03-knowledge/units/concepts/",
    "movement": "03-knowledge/units/movements/",
    "material": "03-knowledge/units/materials/",
    "procedure": "03-knowledge/units/procedures/",
    "event": "03-knowledge/units/events/",
    "place": "03-knowledge/units/places/",
    "taxon": "03-knowledge/units/taxa/",
    "group": "03-knowledge/units/groups/",
}

# taxonomy.md 未覆盖的类型，按同族规则补齐（域侧决定，非源侧原文）。
NAME_FALLBACK = {
    "archive": ("<title-or-shelfmark-dashed>.md", "沿 publication 规则：题名短横线；以档号登记时用档号"),
    "concept": ("<english-concept-dashed>.md", "沿 term 规则：英文概念名短横线"),
    "movement": ("<english-movement-dashed>.md", "沿 term 规则：英文流派名短横线，不加 -movement 后缀"),
    "material": ("<english-material-dashed>.md", "沿 term 规则：英文材料名短横线，不加 -material 后缀"),
    "taxon": ("<genus-species>.md", "双名法小写连字符：homo-habilis；只到属时用属名；不加 -taxon 后缀"),
    "group": ("<english-group-dashed>.md", "沿 term 规则：英文群体名短横线；家族用姓氏，不加 -family 后缀"),
}

# 正文顶层节。step1 与 INFO-KU 两套范式的并集；同名节取 step1 规则，新增节取 INFO-KU §3 原文。
BODY = [
    ("描述", True, "metadata", "描述／定义"),
    ("知识主体", True, "metadata", "核心内容"),
    ("来源语境", True, "metadata", ""),
    ("外部补足", False, "info", "外部补足"),
    ("历史意义", False, "info", "历史意义"),
    ("评价与争议", False, "metadata", ""),
    ("比较与研究问题", False, "info", "比较与研究问题"),
    ("在层级体系中的位置", False, "info", "在层级体系中的位置"),
    ("关系", True, "metadata", "相关知识元"),
    ("验证状态", True, "info", "验证状态"),
    ("验证历史", False, "info", "验证历史"),
    ("参考文献", True, "info", "参考文献"),
]


# ---------------------------------------------------------------- 基础工具

def load_json(p: Path) -> dict:
    if not p.exists():
        raise SystemExit(f"缺少输入：{p}")
    return json.loads(p.read_text(encoding="utf-8"))


def cell(v) -> str:
    return str(v).replace("|", "／").replace("\n", " ").strip()


def md_table(headers: list[str], rows: list[list]) -> str:
    out = ["| " + " | ".join(headers) + " |",
           "|" + "|".join(["---"] * len(headers)) + "|"]
    for r in rows:
        out.append("| " + " | ".join(cell(c) for c in r) + " |")
    return "\n".join(out)


def lcs_len(a: str, b: str) -> int:
    """最长公共子串长度，用于中文标签的自动归组。"""
    if not a or not b:
        return 0
    best = 0
    prev = [0] * (len(b) + 1)
    for i in range(1, len(a) + 1):
        cur = [0] * (len(b) + 1)
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:
                cur[j] = prev[j - 1] + 1
                if cur[j] > best:
                    best = cur[j]
        prev = cur
    return best


def norm(s: str) -> str:
    return re.sub(r"[\s`（）()、，,。；;：:／/·—-]", "", s or "")


def digest_of(*docs) -> str:
    payload = json.dumps(docs, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


# ---------------------------------------------------------------- 字段落位

def build_model(types_doc: dict, metadata: dict, src: dict, profile: dict) -> dict:
    volumes = {v["type"]: v for v in src["pnp_volumes"]}
    info_types = src["info_ku"]["type_fields"]
    tmpl_types = src["body_template"]["type_keys"]
    cards = src["pnp_cards"]
    active = [t["id"] for t in types_doc["types"] if t["id"] in profile["type_policy"]["active"]]

    model: dict = {}
    for t in types_doc["types"]:
        tid = t["id"]
        if tid not in active:
            continue
        vol_key, vol_note = TYPE_VOLUME.get(tid, (tid, ""))
        vol = volumes.get(vol_key, {})
        main_groups = [g for g in vol.get("write_groups", []) if g.get("scope") == "main"]
        sub_groups = [g for g in vol.get("write_groups", []) if g.get("scope") == "sub_type"]
        info_fields = {f["key"]: f for f in info_types.get(tid, {}).get("fields", [])}
        tmpl_keys = tmpl_types.get(tid, [])

        # 每组的关键词池：组名 + 该组条目
        pools = [(g["group"], norm(g["group"]), [norm(i) for i in g["items"]]) for g in main_groups]

        fields = []
        for f in t["fields"]:
            fz = norm(f["zh"])
            best, best_score, best_item = None, 0, ""
            for gname, gn, items in pools:
                score = max([lcs_len(fz, gn)] + [lcs_len(fz, it) for it in items] or [0])
                if score > best_score:
                    best, best_score = gname, score
                    best_item = max(items, key=lambda it: lcs_len(fz, it)) if items else ""
            corroboration = []
            if f["id"] in info_fields:
                corroboration.append(f"INFO-KU §6 `{f['id']}`")
            if f["id"] in tmpl_keys:
                corroboration.append("body-template")
            if best_score >= 2:
                corroboration.append(f"PNP「{best}」")
            fields.append({
                "id": f["id"], "zh": f["zh"], "level": f["level"], "value": f["value"],
                "rule": f["rule"], "section": "", "low_confidence": False,
                "pnp_item": best_item if best_score >= 2 else "",
                "corroboration": corroboration,
                "definition": info_fields[f["id"]]["desc"] if f["id"] in info_fields else f["rule"],
            })

        # 落位：优先用显式落位表（可审查），否则按字串重合自动归组
        explicit = SECTION_MAP.get("types", {}).get(tid)
        if explicit:
            by_id = {f["id"]: f for f in fields}
            declared = [fid for s in explicit["sections"] for fid in s["fields"]]
            actual = [f["id"] for f in t["fields"]]
            dup = sorted({i for i in declared if declared.count(i) > 1})
            missing = [i for i in actual if i not in declared]
            unknown = [i for i in declared if i not in by_id]
            if dup or missing or unknown:
                raise SystemExit(f"section-map.json 与 types.json 不一致：{tid}"
                                 f"｜重复 {dup}｜未落位 {missing}｜不存在 {unknown}")
            content_groups = [{"name": s["name"], "new": s.get("new", False),
                               "fields": [{**by_id[fid], "section": s["name"]} for fid in s["fields"]]}
                              for s in explicit["sections"]]
            assign_mode = "explicit"
        else:
            section_of = {}
            for f in fields:
                fz = norm(f["zh"])
                best, best_score = None, 0
                for gname, gn, items in pools:
                    score = max([lcs_len(fz, gn)] + [lcs_len(fz, it) for it in items] or [0])
                    if score > best_score:
                        best, best_score = gname, score
                section_of[f["id"]] = best if best_score >= 2 else (
                    main_groups[0]["group"] if main_groups else "基本信息")
                f["low_confidence"] = best_score < 2
            for f in fields:
                f["section"] = section_of[f["id"]]
            order = [g["group"] for g in main_groups]
            grouped: dict = {}
            for f in fields:
                grouped.setdefault(f["section"], []).append(f)
            content_groups = [{"name": g, "new": g not in order, "fields": grouped[g]}
                              for g in order if g in grouped]
            content_groups += [{"name": g, "new": True, "fields": fs}
                               for g, fs in grouped.items() if g not in order]
            assign_mode = "auto"

        # 未被任何字段命中的源分组
        used = {g["name"] for g in content_groups}
        empty_groups = [g["group"] for g in main_groups if g["group"] not in used]

        # 源侧条目未被字段吸收
        claimed = {norm(f["pnp_item"]) for f in fields if f["pnp_item"]}
        covered_names = {g["name"] for g in content_groups}
        orphan_items, aggregated_items = [], []
        for g in main_groups:
            for it in g["items"]:
                if norm(it) in claimed:
                    continue
                rec = {"group": g["group"], "item": it}
                (aggregated_items if g["group"] in covered_names else orphan_items).append(rec)

        card_set = [c for c in cards if c["type"] == tid]
        h3_freq: dict = {}
        for c in card_set:
            for h in c["h3"]:
                h3_freq[h] = h3_freq.get(h, 0) + 1

        model[tid] = {
            "id": tid, "zh": t["zh"], "layer": t["layer"], "question": t.get("question", ""),
            "test": t.get("test", ""), "boundary": t.get("boundary", ""),
            "design_note": t.get("design_note", ""),
            "sub_types": t.get("sub_types", []),
            "volume": {"type": vol.get("type", ""), "file": Path(vol.get("path", "")).name,
                       "registry": vol.get("registry", ""),
                       "catalog_dir": DIR_OVERRIDE.get(tid, vol.get("catalog_dir", "")),
                       "object_boundary": vol.get("object_boundary", ""),
                       "boundary_note": vol.get("boundary_note", ""), "note": vol_note},
            "content_groups": content_groups, "empty_groups": empty_groups,
            "orphan_items": orphan_items, "aggregated_items": aggregated_items, "fields": fields,
            "sub_groups": [{"name": g["group"], "context": g.get("context", ""),
                            "items": g["items"]} for g in sub_groups],
            "stats": {"cards": len(card_set), "h3": h3_freq,
                      "info_fields": len(info_fields), "tmpl_fields": len(tmpl_keys),
                      "fields": len(fields),
                      "corroborated": sum(1 for f in fields if f["corroboration"]),
                      "low_conf": sum(1 for f in fields if f["low_confidence"]),
                      "assign_mode": assign_mode,
                      "new_sections": sum(1 for g in content_groups if g.get("new")),
                      "sections": len(content_groups)},
        }
    return model


# ---------------------------------------------------------------- 文本生成

def header(title: str, subtitle: str, profile: dict, digest: str, step: str) -> str:
    return (f"# {title}\n\n> {subtitle}\n>\n"
            f"> 域画像：`profile/{profile['profile_id']}.json`｜类型目录：`catalog/types.json`"
            f"｜源抽取：`step2/extracted/sources.json`\n>\n"
            f"> 生成器：`step2/build_instances.py`｜{step}｜输入指纹：`{digest[:12]}`\n")


def section_rows(metadata: dict, info_parts: dict) -> list[dict]:
    meta_sections = {s["id"]: s for s in metadata["sections"]}
    rows = []
    for sid, required, srcbox, info_name in BODY:
        rule = ""
        anti = ""
        if srcbox == "metadata" and sid in meta_sections:
            rule = meta_sections[sid]["rule"]
        elif info_name and info_name in info_parts:
            rule = info_parts[info_name]["content"]
            anti = info_parts[info_name]["antipattern"]
        if not rule and info_name and info_name in info_parts:
            rule = info_parts[info_name]["content"]
        if not anti and info_name and info_name in info_parts:
            anti = info_parts[info_name]["antipattern"]
        if sid in meta_sections:
            required = meta_sections[sid]["required"] or required
        rows.append({"id": sid, "required": required, "rule": rule, "anti": anti,
                     "from": "step1 + INFO-KU" if (srcbox == "metadata" and info_name) else
                             ("step1" if srcbox == "metadata" else "INFO-KU")})
    return rows


def gen_instance_contract(profile: dict, metadata: dict, src: dict, model: dict, digest: str) -> str:
    info_parts = {p["part"]: p for p in src["info_ku"]["body_parts"]}
    sections = section_rows(metadata, info_parts)
    tax = src["taxonomy"]
    manual = src["manual"]
    rel_yml = src["relation_yml"]
    rel_md = src["relation_md"]
    gov = src["governance"]
    pnp = src["pnp_common"]

    parts = [header("知识元实例契约 · 一张卡的确切形态",
                    "第二步产物：把类型与字段契约落到可填、可校验的卡片结构上。只定义形态，不含任何史实。",
                    profile, digest, "第二步")]

    parts.append(f"""
## 一、一条知识元由四层构成

| 层 | 载体 | 装什么 | 判定标准 | 谁能改 |
|---|---|---|---|---|
| 元数据 | 卡顶部 YAML frontmatter | 身份、溯源、治理、检索 | 缺了就无法定位或无法校验 | 人工填身份类，派生类由流程写 |
| 内容 | 正文第一节至第八节 | 对象自身的属性与知识 | 描述这个对象「是什么、怎么样」 | 人工／Agent 写，逐值带证据 |
| 关系 | `## 关系` 一节（展示）＋关系记录表（机器层） | 指向另一个知识元 | 需要一个受控谓词和两个端点 | 只在关系审查中写 |
| 证据 | `evidence/<type>/<slug>.md` 九列侧车 | 每个值的来源与范围 | 一个值一行，可回访 | 证据流程写 |

**硬边界**：内容区不得出现需要指向另一个知识元的字段。亲缘、师承、任职、成员、创作、委托、赞助、收藏、所有权、影响、继承、代表作，一律进关系层（来源：`00-通用规则与元数据.md` 第 1 节三部分分工表）。
""")

    # 文件与命名
    parts.append("\n## 二、文件放在哪、叫什么\n")
    rows = []
    for tid, m in model.items():
        rule = next((r for r in tax["naming_rules"] if r["type"] == tid), None)
        if rule:
            pattern = f"`{rule['pattern']}`"
        elif tid in NAME_FALLBACK:
            pattern = f"`{NAME_FALLBACK[tid][0]}`（{NAME_FALLBACK[tid][1]}）"
        else:
            pattern = "`<english-dashed>.md`"
        rows.append([f"`{tid}`", m["zh"], f"`{m['volume']['catalog_dir'] or '—'}`", pattern])
    parts.append(md_table(["type", "中文", "固定目录", "文件名模式"], rows))
    parts.append(f"""
命名禁忌（源：`taxonomy.md` 命名禁忌，共 {len(tax['forbidden'])} 条）：

""" + "\n".join(f"{i+1}. {c['rule']}" for i, c in enumerate(tax["forbidden"])) + f"""

年份后缀（源：`taxonomy.md` 年份后缀规则）：作品与事件必须带年份后缀，无确切日期的抽象作品可省略。
""" + "\n".join(f"- {y.strip('- ').strip()}" for y in tax["year_rules"] if y.startswith("- ")) + f"""

证据侧车与卡片同 slug：`03-knowledge/evidence/<type>/<slug>.md`。
""")

    # frontmatter
    meta_rows = []
    for tier in metadata["tiers"]:
        for f in tier["fields"]:
            meta_rows.append([f"`{f['id']}`", tier["id"], META_LEVEL_ZH.get(f["level"], f["level"]),
                              f["value"], f["rule"]])
    n_meta = sum(len(t["fields"]) for t in metadata["tiers"])
    parts.append(f"\n## 三、frontmatter：{n_meta} 个字段，只放身份与治理\n")
    parts.append(md_table(["字段", "档", "级别", "形式", "规则"], meta_rows))
    src_rows = [[f"`{f['field']}`", f["form"], f["rule"]] for f in pnp["metadata_min"]]
    parts.append(f"""
### `sources[]` 的嵌套结构（源：`00-通用规则与元数据.md` 2.1，共 {len(src_rows)} 个路径）

""" + md_table(["路径", "形式", "要求"], src_rows) + """
> 原则：有原书直接出处才写 `original_quotes`；外部网页不虚构本地文件与行号。`source_count` 由 `sources` 长度派生，不得手填。
""")

    # body
    body_rows = [[f"`## {s['id']}`", "是" if s["required"] else "可选", s["rule"],
                  s["anti"] or "—"] for s in sections]
    parts.append("\n## 四、正文十二节：一节只干一件事\n")
    parts.append(md_table(["节", "必填", "应写什么", "不合格写法"], body_rows))
    parts.append(f"""
**知识主体内部的写法**（源：`00-通用规则与元数据.md` 第 3 节 + 18 张真实卡统计）：

- 每个类型分组一个 `###` 小节，小节内一张三列表：`| 字段 | 值 | 证据 |`。
- 一个字段一行；多条目（多次任职、多个版本、多件作品）逐条成行，不合并成一格。
- 证据列只写引用标记：`S1`、`S2`、`S1，p.227`；无来源写 `未核`，来源不载写 `未载`，不适用写 `不适用`。
- 单值属性用散文亦可，但散文句内的事实同样要能追到 `sources`。
- 真实卡中另见 `| 字段 | 内容 | 依据 |` 表头（{sum(1 for c in src['pnp_cards'] if '字段|内容|依据' in c['table_headers'])} 张卡使用）。本契约统一为 `字段 | 值 | 证据`，旧卡迁移时按列名映射，不改动事实。

**三套表头的来源分布**：`字段|值|证据` {sum(1 for c in src['pnp_cards'] if '字段|值|证据' in c['table_headers'])} 张、`字段|内容|依据` {sum(1 for c in src['pnp_cards'] if '字段|内容|依据' in c['table_headers'])} 张、关系表 `方向与关系|关联知识元|语境与证据` {sum(1 for c in src['pnp_cards'] if '方向与关系|关联知识元|语境与证据' in c['table_headers'])} 张。
""")

    # relations
    rel_rows = [[f"`{c['field']}`", c["meaning"]] for c in pnp["relation_columns"]]
    parts.append("\n## 五、关系层：展示一节，机器一张表\n")
    parts.append(f"""
`## 关系` 一节里只有一张三列表，供人读：

`| 方向与关系 | 关联知识元 | 语境与证据 |`

机器层是关系记录表，{len(rel_rows)} 列（源：`00-通用规则与元数据.md` 4.2）：

""" + md_table(["列", "含义"], rel_rows) + f"""
受控谓词共 {len(rel_yml['controlled']) + len(DOMAIN_PRED.get('predicates', []))} 个＝源侧 {len(rel_yml['controlled'])} 个 + 本域补充 {len(DOMAIN_PRED.get('predicates', []))} 个；历史泛型 {len(rel_yml['legacy'])} 个只读不可新增；inverse 映射 {len(rel_yml['inverse']) + len(DOMAIN_PRED.get('predicates', []))} 条。

源侧谓词：{'、'.join('`'+p+'`' for p in rel_yml['controlled'][:24])} 等。

本域补充谓词（全部来自 18 张真实卡的实际用法，见 `catalog/predicates-domain.json`）：{('、'.join('`'+d['id']+'`（'+d['zh']+'）' for d in DOMAIN_PRED.get('predicates', []))) or '—'}。

审查状态与来源（源：`relation-types.md`）：

- `relation_source`：{'；'.join('`'+x['value']+'`' for x in rel_md['relation_source'])}
- `review_status`：{'；'.join('`'+x['value']+'`' for x in rel_md['review_status'])}

**四道关系门禁**：共现、同章、同标签、正文链接，四种都不构成正式关系；缺端点保留待证，不造路径；反向投影由生成器写，不手工加事实；`supported_by` 只绑已有 KU，`supports` 只绑证据或断言。
""")

    # evidence
    ev_rows = [[f"`{c}`", next((r["rule"] for r in manual["evidence_rules"] if r["field"] == c), "—")]
               for c in manual["evidence_columns"]]
    parts.append("\n## 六、证据层：一个值一行，九列\n")
    parts.append(md_table(["列", "要求"], ev_rows))
    parts.append(f"""
`claim_scope` 五级（源：`知识蒸馏系统搭建手册` 6.2；是治理契约 13 值的真子集，卡内证据固定用这五级，余下 8 值属跨源流程态）：

""" + md_table(["级别", "能证明什么"],
              [[f"`{c['value']}`", c["desc"]] for c in manual["claim_scope"]]) + f"""

独立性分组（源：手册 6.3，共 {len(manual['independence'])} 组）：

""" + md_table(["分组", "成员"], [[f"`{c['value']}`", c["members"]] for c in manual["independence"]]) + f"""

**单源一律封顶 `source_backed`**，不能越级。`evidence_status` 另有兼容取值：
{'、'.join('`'+x+'`' for x in gov['evidence_status'])}（源：`claim-evidence-governance.md`）。
`verification_level` 只用 `L1`–`L7` 表示验证渠道级联，不是正确率评分。
""")

    # gates
    parts.append("\n## 七、放行门禁：十三条机械检查\n")
    gates = [
        ("G1", "frontmatter 必填字段齐全：" + " / ".join(
            f["id"] for t in metadata["tiers"] for f in t["fields"] if f["level"] == "required")),
        ("G2", f"`type` 属于本域启用的 {len(profile['type_policy']['active'])} 类，`sub_type` 属于该类的受控子类"),
        ("G3", "`sources` 每条都有 citation 与 location；`source_count` 等于 `sources` 条数"),
        ("G4", "正文十二节按序出现，必填节不缺"),
        ("G5", "知识主体每张表都是三列，且证据列非空（`S1`…`Sn` / `未核` / `未载` / `不适用`）"),
        ("G6", "描述节有中文与 English 两行，语义对应"),
        ("G7", "内容区没有关系型字段（亲缘、师承、任职、成员、创作、委托、收藏、所有权、影响）"),
        ("G8", "关系谓词全部取自受控表，历史泛型不新增"),
        ("G9", "每条关系带 evidence_ref 或 needs_evidence 标记，二选一必居其一"),
        ("G10", "没有 `<待填>`、`TODO`、`None`、`暂无` 等占位残留"),
        ("G11", "文件名符合命名规则：小写、短横线、无后缀冗余、作品与事件带年份"),
        ("G12", "`evidence_status`、`confidence`、`source_count` 不是手改值（与证据层一致）"),
        ("G13", "`role` 属于四个可建卡角色之一；出现 `mention_only` / `subject_matter` / `apparatus` 即退回——这三种角色不该有卡"),
    ]
    parts.append(md_table(["编号", "检查", "失败后果"], [[g[0], g[1], "退回重写"] for g in gates]))
    parts.append("""
语义门禁（脚本判不了，必须人判）：类型是否选对、字段值是否真被来源支持、关系方向是否成立、`claim_scope` 是否越级。
""")
    return "\n".join(parts)


def gen_type_contract(profile: dict, model: dict, src: dict, digest: str) -> str:
    parts = [header(f"知识元实例契约 · {len(model)} 类的分组与字段落位",
                    "每类给出：对象边界、固定目录、知识主体的小节骨架、每个字段落在哪一节、源侧支持情况。",
                    profile, digest, "第二步")]
    parts.append(f"""
## 一、总览

| type | 中文 | 层 | 源分册 | 登记数 | 知识主体分组 | 字段 | 有源侧支持 |
|---|---|---|---|---|---|---|---|
""" + "\n".join(
        f"| `{m['id']}` | {m['zh']} | {m['layer']} | {m['volume']['file'] or '—'} | "
        f"{m['volume']['registry'] or '—'} | {len(m['content_groups'])} | {m['stats']['fields']} | "
        f"{m['stats']['corroborated']} |" for m in model.values()) + """

「有源侧支持」= 字段能在 INFO-KU 字段字典、body-template 键表、或 PNP 分组条目中找到对应。未获支持的字段在第二节逐类列出，需要第三步语料检验。
""")
    for tid, m in model.items():
        parts.append(f"\n## {m['zh']} `{tid}`\n")
        parts.append(f"""
**对象边界**：{m['volume']['object_boundary'] or m['boundary']}

**准入判断**：{m['test']}

**稳定路径**：`{m['volume']['catalog_dir'] or '—'}`　**源分册**：{m['volume']['note'] or m['volume']['file']}

**域内说明**：{m['design_note']}
""")
        rows = []
        for g in m["content_groups"]:
            for f in g["fields"]:
                rows.append([f"`{g['name']}`", f"`{f['id']}`", f["zh"], LEVEL_ZH.get(f["level"], f["level"]),
                             f["value"], "；".join(f["corroboration"]) or "源侧无同名项"])
        parts.append("\n### 知识主体小节与字段\n")
        parts.append(md_table(["小节", "字段", "中文", "级别", "形式", "源侧支持"], rows))
        if m["empty_groups"]:
            parts.append(f"\n未落字段的源分组（第三步按需启用）：{'、'.join('「'+g+'」' for g in m['empty_groups'])}。\n")
        if m["aggregated_items"]:
            ex = "；".join(f"{o['item']}" for o in m["aggregated_items"][:6])
            parts.append(f"\n粒度差异：源侧把同一属性拆成多条（{len(m['aggregated_items'])} 条，如 {ex}），"
                         f"本契约按字段聚合书写，写到对应字段值里即可。\n")
        if m["orphan_items"]:
            preview = m["orphan_items"][:10]
            parts.append("\n所在分组整体未落字段（第三步按需启用，不是丢弃）：" +
                         "；".join(f"「{o['group']}」{o['item']}" for o in preview) +
                         (f" 等 {len(m['orphan_items'])} 条。" if len(m["orphan_items"]) > 10 else "。") + "\n")
        if m["sub_groups"]:
            parts.append("\n子类补充分组（仅 `sub_type` 命中时启用）：" +
                         "；".join(f"`{s['name']}`（{s['context']}）" for s in m["sub_groups"]) + "。\n")
        if m["stats"]["cards"]:
            top = sorted(m["stats"]["h3"].items(), key=lambda x: -x[1])
            parts.append("真实卡实际小节（" + f"{m['stats']['cards']} 张" + "）：" +
                         "、".join(f"{k}×{v}" for k, v in top) + "。\n")
        note = TYPE_NOTES.get(tid)
        if note:
            parts.append(f"\n**源与域的偏差**：{note}\n")
        parts.append(f"\n**边界说明（源）**：{m['volume']['boundary_note'][:400]}\n")
    return "\n".join(parts)


def gen_schema(profile: dict, metadata: dict, model: dict, src: dict, digest: str) -> dict:
    sections = section_rows(metadata, {p["part"]: p for p in src["info_ku"]["body_parts"]})
    rel_yml, manual = src["relation_yml"], src["manual"]
    dom = DOMAIN_PRED.get("predicates", [])
    all_pred = rel_yml["controlled"] + [d["id"] for d in dom]
    inv = dict(rel_yml["inverse"])
    inv.update({d["id"]: d["inverse"] for d in dom})
    return {
        "schema": "my-agent-kds/instance/1.0",
        "domain": profile["domain"]["name_zh"],
        "fingerprint": digest,
        "card": {
            "path": "03-knowledge/units/<dir>/<slug>.md",
            "evidence_sidecar": "03-knowledge/evidence/<type>/<slug>.md",
            "filename": {"charset": "a-z0-9-", "forbidden_suffix": ["-work", "-publication", "-procedure", "-place"],
                         "year_suffix_required": ["work", "event"]},
        },
        "frontmatter": [
            {"id": f["id"], "tier": t["id"], "level": f["level"], "value": f["value"], "rule": f["rule"]}
            for t in metadata["tiers"] for f in t["fields"]
        ],
        "sections": [{"id": s["id"], "required": s["required"], "rule": s["rule"],
                      "antipattern": s["anti"]} for s in sections],
        "types": {
            m["id"]: {
                "zh": m["zh"], "layer": m["layer"], "dir": m["volume"]["catalog_dir"],
                "volume": m["volume"]["file"], "sub_types": [s["id"] for s in m["sub_types"]],
                "content_groups": [
                    {"name": g["name"],
                     "table": ["字段", "值", "证据"],
                     "fields": [{"id": f["id"], "zh": f["zh"], "level": f["level"],
                                 "value": f["value"], "rule": f["rule"]} for f in g["fields"]]}
                    for g in m["content_groups"]
                ],
            } for m in model.values()
        },
        "relations": {
            "display_table": ["方向与关系", "关联知识元", "语境与证据"],
            "columns": [c["field"] for c in src["pnp_common"]["relation_columns"]],
            "predicates": all_pred,
            "predicates_base": rel_yml["controlled"],
            "predicates_domain": [{"id": d["id"], "zh": d["zh"], "inverse": d["inverse"]} for d in dom],
            "legacy": rel_yml["legacy"],
            "inverse": inv,
            "relation_source": [x["value"] for x in src["relation_md"]["relation_source"]],
            "review_status": [x["value"] for x in src["relation_md"]["review_status"]],
        },
        "evidence": {
            "columns": manual["evidence_columns"],
            "claim_scope": [x["value"] for x in manual["claim_scope"]],
            "independence_group": [x["value"] for x in manual["independence"]],
            "unknown_tokens": ["未核", "未载", "不适用"],
        },
        "roles": {
            "cardable": [r["id"] for r in ROLES.get("roles", []) if r.get("cardable")],
            "blocked": [r["id"] for r in ROLES.get("roles", []) if not r.get("cardable")],
            "all": [{"id": r["id"], "zh": r["zh"], "question": r["question"],
                     "typical_types": r.get("typical_types", [])} for r in ROLES.get("roles", [])],
        },
        "admission": {
            "questions": [{"id": q["id"], "zh": q["zh"], "ask": q["ask"]} for q in ADMISSION.get("questions", [])],
            "verdicts": [v["id"] for v in ADMISSION.get("verdicts", [])],
            "rules": [{"id": r["id"], "when": r["when"], "verdict": r["verdict"]} for r in ADMISSION.get("rules", [])],
        },
        "gates": ["G1 必填齐全", "G2 类型受控", "G3 来源完整", "G4 十二节按序", "G5 三列且证据非空",
                  "G6 双语描述", "G7 内容区无关系字段", "G8 谓词受控", "G9 关系带证据",
                  "G10 无占位残留", "G11 命名合规", "G12 派生值不手改", "G13 角色可建卡"],
    }


def skeleton(tid: str, m: dict, metadata: dict, src: dict, profile: dict) -> str:
    sections = section_rows(metadata, {p["part"]: p for p in src["info_ku"]["body_parts"]})
    role_hint = [r["id"] for r in ROLES.get("roles", [])
                 if r.get("cardable") and tid in r.get("typical_types", [])] or ["subject", "actor"]
    lines = ["---",
             'title: "<中文名>（<English Name>）"',
             'name_en: "<English Name>"',
             f"type: {tid}",
             f'sub_type: "<{" / ".join(s["id"] for s in m["sub_types"][:3])} …>"',
             f'role: "<{" / ".join(role_hint)}>"',
             "evidence_status: unverified",
             "sources:",
             '  - citation: "<Chicago 17 书目信息>"',
             '    location: "<章／印刷页／行段，或网页小节 + 访问日期>"',
             '    sentence_summary: "<支持哪几个字段，一句话>"',
             '    evidence_ref:',
             '      doc_id: "<来源标识>"',
             '      source_file: "<实际来源文件路径>"',
             '      source_span: "<行段；印刷页>"',
             'created: "<建卡当天，如 2026-12-02>"',
             'updated: "<建卡当天，如 2026-12-02>"',
             "---",
             "",
             f"<!-- {m['zh']}｜{m['volume']['catalog_dir'] or '目录待定'}｜骨架由 build_instances.py 生成，只含字段名，不含任何事实 -->",
             ""]
    for s in sections:
        lines.append(f"## {s['id']}")
        lines.append("")
        if s["id"] == "描述":
            lines += ["**中文：** ", "", "**English:** ", ""]
        elif s["id"] == "知识主体":
            for g in m["content_groups"]:
                lines.append(f"### {g['name']}")
                lines.append("")
                lines.append("| 字段 | 值 | 证据 |")
                lines.append("|---|---|---|")
                for f in g["fields"]:
                    lines.append(f"| {f['zh']}（`{f['id']}`） |  | 未核 |")
                lines.append("")
        elif s["id"] == "关系":
            lines += ["| 方向与关系 | 关联知识元 | 语境与证据 |", "|---|---|---|",
                      "| （暂无） |  |  |", ""]
        elif s["id"] == "验证状态":
            lines += ["- evidence_status: unverified",
                      "- claim_scope: ",
                      "- 核对范围与限制: ", ""]
        elif s["id"] == "参考文献":
            lines += ["1. ", ""]
        else:
            lines += [f"<!-- {s['rule'][:60]} -->", ""]
    return "\n".join(lines)


def gen_prompt_full(profile: dict, metadata: dict, model: dict, src: dict, digest: str) -> str:
    sections = section_rows(metadata, {p["part"]: p for p in src["info_ku"]["body_parts"]})
    rel_yml, manual, tax = src["relation_yml"], src["manual"], src["taxonomy"]
    L = []
    L.append(f"# 知识元写作系统提示词 · {profile['domain']['name_zh']}（第二步版）\n")
    L.append("""你是知识蒸馏系统里的知识元写作 Agent。你的唯一任务：把来源文本写成符合下方契约的知识元卡。

三条不可违背：
1. 没有来源支持的事实不写。写不了就写「未核」，不用常识补齐。
2. 关系不写进内容区。需要指向另一个对象时，只写关系层的谓词。
3. 不自封核实等级。单源支持一律 `source_backed`。

## 一、先判类型，再建卡

按顺序判定，命中即停：
""")
    for i, m in enumerate(model.values(), 1):
        L.append(f"{i}. `{m['id']}`（{m['zh']}）：{m['test']}")
    n_meta = sum(len(t["fields"]) for t in metadata["tiers"])
    L.append(f"""
判定不下时：能指认到单个对象、且来源对它有一句以上的实质陈述，才建卡；否则不建。

## 二、卡片形态

frontmatter 只放身份与治理，共 {n_meta} 个字段；类型专有属性一律进正文。

- **必填**：{'、'.join('`'+f['id']+'`' for t in metadata['tiers'] for f in t['fields'] if f['level']=='required')}
- **可选**：{'、'.join('`'+f['id']+'`' for t in metadata['tiers'] for f in t['fields'] if f['level']=='optional')}
- **改写**：`evidence_status`、`confidence`、`source_count` 由证据流程写，初建一律 `unverified`／`low`／按条数。

`role` 四选一：`subject`（研究对象）／`actor`（行动者）／`context`（背景）／`source_document`（证据文献）。
来源里只是名字、是作品题材、是致谢或书目条目的，**不建卡**——这三种角色（`mention_only`／`subject_matter`／
`apparatus`）不该出现在卡上。

建卡前过四问：**断言**（有超出名字的陈述吗）／**端点**（是关系里不可替代的一端吗）／**区分**（与既有卡能分开吗）／
**角色**（可建卡吗）。任一问答「否」，就写待决或进 mention 表，不要硬建。

正文十二节按序：

""")
    for s in sections:
        L.append(f"- `## {s['id']}`{'（必填）' if s['required'] else '（可选）'}：{s['rule']}")
    L.append("""
知识主体的每张表固定三列：`| 字段 | 值 | 证据 |`。证据列写 `S1`、`S2`、`S1，p.227`，无来源写 `未核`。
""")

    L.append("\n## 三、各类型的字段与小节\n")
    for m in model.values():
        L.append(f"\n### {m['zh']} `{m['id']}`\n")
        L.append(f"边界：{m['volume']['object_boundary'] or m['boundary']}\n")
        for g in m["content_groups"]:
            ids = "、".join(f"`{f['id']}`（{f['zh']}，{LEVEL_ZH.get(f['level'], f['level'])}）" for f in g["fields"])
            L.append(f"- **{g['name']}**：{ids}")
    L.append("""
## 四、关系层

受控谓词只有一个来源，不得自造。共 %d 个：

""" % len(rel_yml["controlled"]))
    L.append("、".join(f"`{p}`" for p in rel_yml["controlled"]))
    dom = DOMAIN_PRED.get("predicates", [])
    if dom:
        L.append("\n本域补充谓词（源侧受控表未覆盖，来自 18 张真实卡的实际用法）：")
        L.append("、".join(f"`{d['id']}`（{d['zh']}）" for d in dom))
    L.append("""

关系记录至少含：`relation_type`（受控）、`target`（已有卡的固定路径）、`evidence_ref` 或 `needs_evidence`、`relation_source`、`review_status`。
`relation_source` 取值：""" + "、".join(f"`{x['value']}`" for x in src["relation_md"]["relation_source"]) + "。")
    L.append("`review_status` 取值：" + "、".join(f"`{x['value']}`" for x in src["relation_md"]["review_status"]) + "。\n")

    L.append("""
## 五、证据

每个值一行，九列：""" + " | ".join(manual["evidence_columns"]) + "\n")
    L.append("`claim_scope` 五级：" + "、".join(f"`{x['value']}`" for x in manual["claim_scope"]) + "。")
    L.append("独立性分组：" + "、".join(f"`{x['value']}`" for x in manual["independence"]) + "。")
    L.append("""
单源封顶 `source_backed`；`externally_verified` 必须有两个不同独立性组，且由人裁决。

## 六、不合格写法（逐条禁止）

""")
    for s in sections:
        if s["anti"]:
            L.append(f"- `## {s['id']}` 不得写成：{s['anti']}")
    L.append("""
- 不得把共现、同章、同标签、正文链接升级为正式关系。
- 不得把 claim、topic、theme 写成知识元卡。
- 不得用「具有重要意义」「影响深远」代替具体内容。
- 不得用范围声明（「本来源限于……」）替代对象描述。
- 不得给没有来源的字段留空占位或编造值。

## 七、命名

文件名只用小写字母、数字、短横线。作品与事件必须带年份后缀。
""")
    for r in tax["naming_rules"][:8]:
        L.append(f"- `{r['type']}`：`{r['pattern']}`" + (f"（例：{r['examples'][0]}）" if r["examples"] else ""))
    L.append("""
## 八、输出格式

只输出一个 Markdown 文件：先 frontmatter，再十二节正文，不要额外解释、不要代码围栏包裹。

## 九、交稿前自检

1. 每个值都能在 `sources` 里找到落点吗？
2. 内容区有没有偷偷写关系？
3. 有没有把「未核」写成看起来像结论的话？
4. 关系谓词都在受控表里吗？
5. 文件名合规吗？
""")
    return "\n".join(L)


def gen_prompt_compact(profile: dict, model: dict, src: dict) -> str:
    L = [f"# 知识元写作 · 紧凑契约（{profile['domain']['name_zh']}）\n",
         "只列骨架，规则见完整版。三条铁律：无来源写「未核」；关系不进内容；不自封核实等级。\n",
         "## 类型与字段\n"]
    for m in model.values():
        L.append(f"\n**`{m['id']}` {m['zh']}**")
        for g in m["content_groups"]:
            L.append(f"- {g['name']}：{', '.join(f['id'] for f in g['fields'])}")
    L.append("\n## 正文十二节\n")
    L.append("描述 / 知识主体 / 来源语境 / 外部补足 / 历史意义 / 评价与争议 / 比较与研究问题 / 在层级体系中的位置 / 关系 / 验证状态 / 验证历史 / 参考文献")
    L.append("\n## 表格式\n`| 字段 | 值 | 证据 |`；证据写 S1/S2 或 未核。")
    L.append("\n## frontmatter\n" + ", ".join([
        "title", "name_en", "type", "sub_type", "sources", "created", "updated",
        "aliases", "status", "evidence_status", "confidence", "consensus",
        "source_count", "last_verified", "review_due", "disambiguation",
        "links", "location", "tags", "conflicts", "change_log"]))
    L.append("\n## 谓词\n" + "、".join(src["relation_yml"]["controlled"]))
    return "\n".join(L)


def gen_report(profile: dict, model: dict, src: dict, digest: str) -> str:
    ledger = src["ledger"] if "ledger" in src else {}
    parts = [header("第二步抽取与适配报告",
                    "记录每个数字从哪来、哪些源互相冲突、我裁决了什么、哪些还悬着。",
                    profile, digest, "第二步")]
    parts.append("\n## 一、读了什么\n")
    rows = []
    for k, v in src.get("ledger", {}).items():
        rows.append([f"`{k}`", v.get("path", ""), str(v.get("lines", "")),
                     (v.get("sha256", "") or "")[:12], "目录" if v.get("files") else "文件"])
    parts.append(md_table(["键", "路径", "行数", "指纹", "类型"], rows))

    parts.append(f"""
## 二、抽到了什么

| 对象 | 数量 | 来源 |
|---|---|---|
| PNP 类型分册 | {len(src['pnp_volumes'])} | 按类型 01–09 |
| 写作字段分组 | {sum(len(v['write_groups']) for v in src['pnp_volumes'])} | 各分册「写作字段」表 |
| 分组内条目 | {sum(len(g['items']) for v in src['pnp_volumes'] for g in v['write_groups'])} | 同上，按「；」拆分 |
| 真实知识元卡 | {len(src['pnp_cards'])} | PNP 知识元目录 |
| INFO-KU 展开示范 | {len(src['info_examples'])} | INFO-KU/examples |
| INFO-KU 类型字段 | {sum(len(v['fields']) for v in src['info_ku']['type_fields'].values())} | 详细说明 §6.1–6.8 |
| 公共必填字段 | {len(src['info_ku'].get('common_required', []))} | §4.1 |
| 公共条件字段 | {len(src['info_ku'].get('common_conditional', []))} | §4.2 |
| 正文部分 | {len(src['info_ku'].get('body_parts', []))} | §3 |
| 受控谓词 | {len(src['relation_yml']['controlled'])} | relation-types.yml |
| inverse 映射 | {len(src['relation_yml']['inverse'])} | 同上 |
| 证据 9 列 | {len(src['manual']['evidence_columns'])} | 手册 6.1 |
| claim_scope | {len(src['manual']['claim_scope'])} | 手册 6.2 |
| 独立性分组 | {len(src['manual']['independence'])} | 手册 6.3 |
| 命名规则 | {len(src['taxonomy']['naming_rules'])} | taxonomy.md |
| 命名禁忌 | {len(src['taxonomy']['forbidden'])} | 同上 |
""")

    parts.append("\n## 三、字段适配覆盖\n")
    rows = []
    for m in model.values():
        rows.append([f"`{m['id']}`", m["zh"], m["volume"]["file"] or "—", str(m["stats"]["fields"]),
                     str(m["stats"]["sections"]), str(m["stats"]["new_sections"]),
                     str(m["stats"]["info_fields"]), str(m["stats"]["tmpl_fields"]),
                     str(m["stats"]["corroborated"]),
                     "显式落位表" if m["stats"]["assign_mode"] == "explicit" else "自动归组"])
    parts.append(md_table(["type", "中文", "源分册", "字段", "小节", "本域新增小节",
                           "INFO 键", "模板键", "有支持", "落位方式"], rows))
    low = [(m["zh"], f["id"], f["zh"]) for m in model.values() for f in m["fields"] if f["low_confidence"]]
    if low:
        parts.append("\n**低置信落位**（字段与源分组无共同字串，归入默认小节，第三步需人工确认）：\n")
        parts.append("；".join(f"{z}·`{i}`" for z, i, _ in low) + f"。共 {len(low)} 个。\n")

    parts.append("""
## 四、源体系冲突与裁决

| 冲突 | 源 A | 源 B | 裁决 | 理由 |
|---|---|---|---|---|
| 类型数量 | 手册 15 类 | PNP 9 类 / 工作流 8 类 | 第一步定为 12 类（核心 6 / 域层 4 / 扩展 2），第四步语料核定为 14 类（核心 6 / 域层 7 / 扩展 1） | 按域裁剪，停用类给出替代建卡路径 |
| 正文范式 | PNP 真实卡：`## 内容` + 自由小节 | INFO-KU：描述/核心内容/外部补足/历史意义/比较与研究问题/层级位置/相关知识元/验证状态/参考文献 | 取并集，定为十二节 | 两者互有缺项，合并后不丢知识 |
| 正文表头 | `字段|值|证据` | `字段|内容|依据` | 统一为 `字段|值|证据`，迁移时按列名映射 | 三列语义一致，只是命名不同 |
| 关系位置 | PNP：frontmatter `relations` 数组 | 手册：独立关系记录表 | 机器层用关系记录表，卡内 `## 关系` 只作展示 | 避免两套事实源 |
| claim_scope 取值 | 手册 5 级 | 治理契约 13 值（旧文档误记 14） | 卡内证据固定用 5 级；5 级是 13 值的真子集 | 两套枚举是包含关系而非冲突：5 级足够卡片粒度，治理契约其余 8 值（term_existence／event_identity_only／bibliographic_hint／domain_relevance／historiographic_claim／synthetic_claim／evaluative_claim／contested_claim）是跨源流程态，不进卡内证据 |
| 验证历史 | INFO-KU 单列 | PNP 无 | 设为可选节 | 有历史才写，不为格式造节 |
| 建筑 | PNP：place 的 building 子类 | 手册：独立类；第一步：work 的 building 子类 | 归 work 子类，所在城市／地段另建 place | 建筑要与产品、室内、展览同框比较；PNP 的 place 分组因此不启用 |
""")

    used = {}
    for c in src["pnp_cards"]:
        for pr in c["relation_types"]:
            used[pr] = used.get(pr, 0) + 1
    base = set(src["relation_yml"]["controlled"])
    dom_ids = {d["id"] for d in DOMAIN_PRED.get("predicates", [])}
    missing = [(p, n) for p, n in sorted(used.items(), key=lambda x: -x[1]) if p not in base]
    parts.append(f"""
## 五、谓词缺口（这一处最容易出错）

18 张真实卡共用到 {len(used)} 个不同谓词，其中 {len(missing)} 个不在工作流受控表里：

""" + md_table(["谓词", "出现次数", "处理"], [[f"`{p}`", str(n), "补入本域扩展表" if p in dom_ids else "待裁决"]
                                          for p, n in missing]) + f"""
本域扩展表 `catalog/predicates-domain.json` 补了 {len(dom_ids)} 个（含反向），全部有端点限制与禁用条件说明。基底仍是工作流 67 个，手册另称 44 个但只给禁令不给清单，无法逐条合并——这是源侧信息缺口，不是选择。

## 六、18 张真实卡的统计（用于确认形态不是我想的）
""")
    hd: dict = {}
    fk: dict = {}
    rk: dict = {}
    for c in src["pnp_cards"]:
        for h in c["table_headers"]:
            hd[h] = hd.get(h, 0) + 1
        for k in c["fm_keys"]:
            fk[k] = fk.get(k, 0) + 1
        for k in c["relation_keys"]:
            rk[k] = rk.get(k, 0) + 1
    parts.append("**frontmatter 键出现次数**：" + "、".join(f"`{k}`×{v}" for k, v in
                                                     sorted(fk.items(), key=lambda x: -x[1])) + "\n")
    parts.append("**关系块键出现次数**：" + "、".join(f"`{k}`×{v}" for k, v in
                                                sorted(rk.items(), key=lambda x: -x[1])) + "\n")
    parts.append("**表头分布**：" + "、".join(f"`{k}`×{v}" for k, v in
                                          sorted(hd.items(), key=lambda x: -x[1])[:6]) + "\n")
    parts.append(f"""
有 frontmatter 的 {sum(1 for c in src['pnp_cards'] if c['fm_keys'])} 张卡，全部是 `title / name_en / type / evidence_status / sources / created / updated` 七项起步；`relations` 只有 {fk.get('relations', 0)} 张出现——印证第一步「关系不靠 frontmatter 数组承担」的判断。另有 {sum(1 for c in src['pnp_cards'] if not c['fm_keys'])} 张卡没有 frontmatter，属源侧缺陷，迁移时必须补元数据。
""")

    parts.append("""
## 七、还悬着的事

1. `publication`、`archive` 共用 PNP 06 文献分册：分册里「通信对象」「成文」两组只适用于档案。出版物的语义字段（contents、core_arguments、methodology、key_concepts、reception）在源侧没有对应分组，第三步需要用真实出版物检验。
2. `concept` / `movement` / `material` 三类没有独立分册，暂借术语卷。按第一步规则，第三步语料出现 ≥5 个可区分实例就必须单列，否则降级为 `term`。
3. 字段落位表 `step2/section-map.json` 是人工适配件，不是从源文件抽出来的：源文件给的是分组名与条目，字段归属哪一节由本域裁决。改字段或改小节，只改这个文件，重建即同步。
4. `claim_scope` 已裁定（以 `step2/extracted/sources.json` 实提取为准）：手册 5 级是治理契约 13 值（旧文档误记 14）的真子集，卡内证据固定用 5 级；余下 8 值是跨源流程态，不进卡内证据。两套枚举不再并存冲突。
""")
    return "\n".join(parts)


# ---------------------------------------------------------------- 主流程

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    extracted = load_json(SRC_JSON)
    src = dict(extracted["sources"])
    global SECTION_MAP, DOMAIN_PRED, ROLES, ADMISSION
    SECTION_MAP = load_json(SECTION_MAP_FILE)
    if ROLES_FILE.exists():
        ROLES = load_json(ROLES_FILE)
    if ADMISSION_FILE.exists():
        ADMISSION = load_json(ADMISSION_FILE)
    if DOMAIN_PRED_FILE.exists():
        DOMAIN_PRED = load_json(DOMAIN_PRED_FILE)
    src["fingerprint"] = extracted["fingerprint"]
    src["ledger"] = extracted.get("ledger", {})
    src["missing"] = extracted.get("missing", [])
    types_doc = load_json(PKG / "catalog" / "types.json")
    metadata = load_json(PKG / "catalog" / "metadata.json")
    profiles = sorted((PKG / "profile").glob("*.json"))
    if not profiles:
        raise SystemExit("缺少域画像")
    profile = load_json(profiles[0])

    model = build_model(types_doc, metadata, src, profile)
    digest = digest_of(types_doc, metadata, profile, src["fingerprint"], SECTION_MAP, DOMAIN_PRED, ROLES, ADMISSION)

    outputs: dict[str, str] = {}
    outputs["20-instance-contract.md"] = gen_instance_contract(profile, metadata, src, model, digest)
    outputs["21-type-instance-contract.md"] = gen_type_contract(profile, model, src, digest)
    outputs["22-instance.schema.json"] = json.dumps(gen_schema(profile, metadata, model, src, digest),
                                                    ensure_ascii=False, indent=2) + "\n"
    for tid, m in model.items():
        outputs[f"skeletons/{tid}.md"] = skeleton(tid, m, metadata, src, profile)
    outputs["24-portable-prompt-v2.md"] = gen_prompt_full(profile, metadata, model, src, digest)
    outputs["24b-portable-prompt-v2.compact.md"] = gen_prompt_compact(profile, model, src)
    outputs["25-extraction-report.md"] = gen_report(profile, model, src, digest)

    if args.check:
        drifted = [n for n, c in outputs.items()
                   if not (BUILD / n).exists() or (BUILD / n).read_text(encoding="utf-8") != c]
        if drifted:
            print("检测到漂移：")
            for n in drifted:
                print(f"  - build/{n}")
            return 1
        print(f"一致性检查通过：{len(outputs)} 个生成物与输入一致。")
        return 0

    BUILD.mkdir(parents=True, exist_ok=True)
    SKEL.mkdir(parents=True, exist_ok=True)
    for name, content in outputs.items():
        path = BUILD / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8", newline="\n")

    total_fields = sum(m["stats"]["fields"] for m in model.values())
    corr = sum(m["stats"]["corroborated"] for m in model.values())
    print(f"已生成 {len(outputs)} 个文件 → {BUILD}")
    print(f"类型 {len(model)}｜分组 {sum(len(m['content_groups']) for m in model.values())}"
          f"｜字段 {total_fields}｜有源侧支持 {corr}"
          f"｜骨架 {len(model)} 份")
    return 0


if __name__ == "__main__":
    sys.exit(main())
