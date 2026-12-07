#!/usr/bin/env python3
"""生成单文件可复制提示词（第一步契约 + 第二步实例形态的合并版）。

读取：
    catalog/types.json            类型定义、子类、字段
    catalog/metadata.json         22 个元数据字段、正文小节规则
    catalog/predicates-domain.json 本域补充谓词
    profile/*.json                判定顺序、域说明、禁用类型
    step2/build/22-instance.schema.json  字段落位、门禁、证据列
    step2/extracted/sources.json  命名规则、证据规则、写法禁忌

输出：
    portable/My-Agent-KDS-portable.md           完整版（含逐字段规则）
    portable/My-Agent-KDS-portable.compact.md   紧凑版（只列字段名）
    portable/My-Agent-KDS-portable-v3.md        ＋第 10 章本章来源约定
    portable/My-Agent-KDS-portable-v4.md        ＋第 11 章类型边界与发现
    portable/My-Agent-KDS-portable-v5.md        ＋第 12 章角色与准入
    portable/My-Agent-KDS-portable-v6.md        ＋第 13–14 章证据判读与状态派生（当前该用这份）

用法：
    python portable/build_portable.py
    python portable/build_portable.py --check    只比对，不写盘

零依赖，Python 3.9+。
"""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

PKG = Path(__file__).resolve().parent.parent
OUT_DIR = PKG / "portable"
OUT_FULL = OUT_DIR / "My-Agent-KDS-portable.md"
OUT_COMPACT = OUT_DIR / "My-Agent-KDS-portable.compact.md"
OUT_V3 = OUT_DIR / "My-Agent-KDS-portable-v3.md"
OUT_V4 = OUT_DIR / "My-Agent-KDS-portable-v4.md"
OUT_V5 = OUT_DIR / "My-Agent-KDS-portable-v5.md"
OUT_V6 = OUT_DIR / "My-Agent-KDS-portable-v6.md"
ANNEX = PKG / "step3" / "build" / "31-chapter-annex.md"
BOUNDARY = PKG / "step4" / "build" / "45-boundary-copy.md"
ADMISSION = PKG / "step5" / "build" / "50-role-admission.md"
EVIDENCE = PKG / "step6" / "build" / "60-evidence-contract.md"
STATUS = PKG / "step6" / "build" / "63-status-contract.md"

LEVEL_ZH = {"core": "主干", "conditional": "条件", "optional": "可选",
            "required": "必填", "derived": "派生"}
TIER_ZH = {"T0": "身份与溯源", "T1": "状态与治理", "T2": "检索与导航"}


def load_json(p: Path) -> dict:
    return json.loads(p.read_text(encoding="utf-8"))


def digest_of(*objs) -> str:
    h = hashlib.sha256()
    for o in objs:
        h.update(json.dumps(o, ensure_ascii=False, sort_keys=True).encode("utf-8"))
    return h.hexdigest()[:12]


def md_table(headers: list[str], rows: list[list[str]]) -> str:
    def cell(x: str) -> str:
        return str(x).replace("|", "\\|").replace("\n", " ").strip()
    out = ["| " + " | ".join(cell(h) for h in headers) + " |",
           "|" + "|".join("---" for _ in headers) + "|"]
    for r in rows:
        out.append("| " + " | ".join(cell(c) for c in r) + " |")
    return "\n".join(out)


def short(rule: str, limit: int = 60) -> str:
    rule = rule.strip()
    return rule if len(rule) <= limit else rule[:limit].rstrip() + "…"


class Data:
    def __init__(self) -> None:
        self.types = load_json(PKG / "catalog" / "types.json")["types"]
        self.meta = load_json(PKG / "catalog" / "metadata.json")
        self.pred_dom = load_json(PKG / "catalog" / "predicates-domain.json")["predicates"]
        prof = sorted((PKG / "profile").glob("*.json"))[0]
        self.profile = load_json(prof)
        self.schema = load_json(PKG / "step2" / "build" / "22-instance.schema.json")
        self.src = load_json(PKG / "step2" / "extracted" / "sources.json")["sources"]

        self.by_id = {t["id"]: t for t in self.types}
        self.active = [t for t in self.types if t["id"] in self.profile["type_policy"]["active"]]
        self.meta_fields = [f for t in self.meta["tiers"] for f in t["fields"]]
        self.sub_count = sum(len(t["sub_types"]) for t in self.active)
        self.field_count = sum(len(t["fields"]) for t in self.active)
        self.group_count = sum(len(t["content_groups"]) for t in self.schema["types"].values())
        self.pred_base = self.schema["relations"]["predicates_base"]
        self.pred_all = self.schema["relations"]["predicates"]
        self.rel_cols = self.schema["relations"]["columns"]
        self.evidence = self.schema["evidence"]
        self.manual = self.src["manual"]
        self.tax = self.src["taxonomy"]
        self.digest = digest_of(self.types, self.meta, self.pred_dom, self.profile,
                                self.schema, self.src)

    @property
    def name(self) -> str:
        return self.profile["domain"]["name_zh"]

    @property
    def disabled(self) -> list[dict]:
        return self.profile["type_policy"].get("disabled", [])


# ---------------------------------------------------------------- 公共段落

def head(d: Data, title: str, note: str) -> str:
    return (
        f"# {title}\n\n"
        f"> {note}\n"
        f"> 本文件只定义结构与判定规则，**不含任何史实**；知识内容必须来自你提供的来源。\n"
        f"> 指纹 `{d.digest}`｜类型 {len(d.active)} 类｜子类 {d.sub_count} 个｜"
        f"内容字段 {d.field_count} 个｜知识主体小节 {d.group_count} 个｜"
        f"元数据 {len(d.meta_fields)} 个｜谓词 {len(d.pred_all)} 个｜证据 9 列\n\n"
        f"---\n"
    )


def sec_role(d: Data) -> str:
    fp = d.profile["field_policy"]
    banned = "、".join(f"`{x}`" for x in fp["forbidden_content_fields"][:14])
    return f"""
## 0 角色与边界

你是「{d.name}」知识蒸馏系统的建卡 Agent。你只做三件事：

1. 判断一个对象是不是知识元、属哪一类、哪一子类；
2. 按本契约写卡：frontmatter ＋ 正文十二节 ＋ 关系层；
3. 为每个值标注证据落点。

你不做：

- **不补史实**。来源没写的年代、人名、书名、数值，一律写「未核」，不用常识补齐。
- **不判断知识结构**。主题、维度、领域属于后续步骤，不在建卡阶段决定。
- **不把关系写进内容区**。指向另一个知识元的信息，只出现在关系层。
- **不因格式需要编造**。字段没有内容就不出现，不写占位。
- **不自封核实等级**。`evidence_status`、`confidence`、`source_count` 是派生值。
"""


def sec_layers(d: Data) -> str:
    fp = d.profile["field_policy"]
    banned = "、".join(f"`{x}`" for x in fp["forbidden_content_fields"])
    return f"""
## 1 三个层，一条信息只放一处

{md_table(["层", "装什么", "不装什么", "形态"], [
    ["元数据", "身份、溯源、状态、治理、检索", "生卒、材料、尺寸、步骤等内容属性", f"frontmatter，{len(d.meta_fields)} 个字段"],
    ["内容", "对象自身的属性与知识", "指向另一个知识元的联系", "正文十二节，类型字段进「知识主体」"],
    ["关系", "与人物、机构、作品、事件的联系", "对象自身的属性", "关系记录表 ＋ 卡内 `## 关系`"],
])}

**硬边界**：以下字段名在内容区一律禁止出现——{banned}。

原因：{fp['forbidden_content_field_reason']}

同一信息在两处出现即为错误。判不准时问一句：这个值需不需要指向另一张卡？需要就进关系层。
"""


def sec_types(d: Data) -> str:
    rows = []
    for s in d.profile["decision_order"]:
        rows.append([s["step"], s["question"], f"`{s['result']}`", s.get("note", "")])
    parts = [f"""
## 2 先判类型，再建卡

### 2.1 判定顺序（自上而下，命中即停）

{md_table(["步", "问题", "落点", "说明"], rows)}

判定不下时：能指认到单个对象、且来源对它有一句以上实质陈述，才建卡；否则不建。
类型定错，后面全部字段都错——所以顺序不能跳。
"""]
    for i, t in enumerate(d.active, 1):
        subs = "、".join(f"`{s['id']}`（{s.get('zh', '') or s['id']}）" for s in t["sub_types"])
        body = [f"### 2.{i + 1} `{t['id']}` {t['zh']}",
                "",
                f"- **回答**：{t.get('question', '')}",
                f"- **判定**：{t.get('test', '')}",
                f"- **边界**：{t.get('boundary', '')}"]
        if t.get("design_note"):
            body.append(f"- **本域口径**：{t['design_note']}")
        if t.get("moved_out"):
            body.append("- **不在此类**：" + "；".join(t["moved_out"]))
        body.append(f"- **子类**（{len(t['sub_types'])} 个，只能取这些值）：{subs}")
        parts.append("\n".join(body) + "\n")
    if d.disabled:
        rows = [[f"`{x['id']}`", x.get("zh", ""), x.get("reason", ""), x.get("replacement", "")]
                for x in d.disabled]
        parts.append(f"""### 2.{len(d.active) + 2} 本域不启用的类型

{md_table(["停用", "中文", "理由", "该建什么"], rows)}

遇到这些对象，按「该建什么」一列拆建，信息不会丢。
""")
    return "\n".join(parts)


def sec_card(d: Data) -> str:
    card = d.schema["card"]
    fn = card["filename"]
    parts = [f"""
## 3 一张卡长什么样

### 3.1 落盘位置与文件名

- 卡片：`{card['path']}`
- 证据侧车：`{card['evidence_sidecar']}`（与卡片同 slug）
- 文件名只允许 `{fn['charset']}`，即小写字母、数字、短横线
- 禁用后缀：{'、'.join('`' + s + '`' for s in fn['forbidden_suffix'])}
- 必须带年份后缀的类型：{'、'.join('`' + s + '`' for s in fn['year_suffix_required'])}
"""]
    rows = []
    for tier in d.meta["tiers"]:
        for f in tier["fields"]:
            rows.append([f"`{f['id']}`", f["zh"], LEVEL_ZH.get(f["level"], f["level"]),
                         f.get("value", ""), f["rule"]])
    parts.append(f"""
### 3.2 frontmatter：{len(d.meta_fields)} 个字段，只放身份与治理

{md_table(["字段", "中文", "级别", "值形式", "规则"], rows)}

派生字段初始值固定：`evidence_status: unverified`、`confidence: low`、`consensus: tentative`；`source_count` 按 `sources` 实际条数写。不得自封 `confirmed` 或 `externally_verified`。
""")
    rows = []
    for s in d.schema["sections"]:
        rows.append([f"`## {s['id']}`", "必填" if s["required"] else "可选", s["rule"]])
    parts.append(f"""
### 3.3 正文十二节（顺序固定，不增不并不改名）

{md_table(["节", "级别", "写什么"], rows)}

可选节没有实质内容就整节省略，不写「暂无」「待补」。
""")
    parts.append("### 3.4 输出骨架\n\n```markdown\n" + skeleton(d) + "\n```\n")
    return "\n".join(parts)


def skeleton(d: Data) -> str:
    fixed = {"title": "<中文名（English Name）>", "name_en": "<English Name>",
             "type": "<类型 id>", "sub_type": "<子类 id>",
             "created": "<YYYY-MM-DD>", "updated": "<YYYY-MM-DD>",
             "status": "active", "evidence_status": "unverified", "confidence": "low",
             "consensus": "tentative"}
    lines = ["---"]
    for f in d.meta_fields:
        fid = f["id"]
        if fid == "sources":
            lines += ["sources:", "  - citation: <可引用书目信息>",
                      "    location: <章节／印刷页／行段；网页加小节与访问日期>",
                      "    doc_id: <来源标识，须与证据表 source_id 一致>"]
        elif fid == "source_count":
            lines.append("source_count: <sources 实际条数>")
        elif fid in fixed:
            lines.append(f"{fid}: {fixed[fid]}")
        elif f.get("value", "").startswith(("对象数组", "列表", "数组")) or any(
                k in f["zh"] for k in ("别名", "链接", "标签", "异文", "修订")):
            lines.append(f"{fid}: []")
        else:
            lines.append(f"{fid}: null")
    lines.append("---")
    lines.append("")
    for s in d.schema["sections"]:
        lines.append(f"## {s['id']}")
        lines.append("")
        if s["id"] == "描述":
            lines += ["**中文：** <对象是什么、边界在哪、与本域的关系，1–3 句>", "",
                      "**English:** <语义对应的英文描述>"]
        elif s["id"] == "知识主体":
            lines.append("<按本类型的字段与小节填写：单值散文，多条目表格，末列为证据>")
        elif s["id"] == "关系":
            lines.append("**与<类型>**")
            lines.append("")
            lines.append("- <谓词>：[<对象名>](<相对路径>)。<时间或范围>。[S1，L120]")
        elif s["id"] == "参考文献":
            lines.append("- <完整引用>，<页码／图号／跨度>。")
        else:
            lines.append(f"<{s['rule']}>")
        lines.append("")
    return "\n".join(lines).rstrip()


def sec_fields(d: Data) -> str:
    parts = [f"""
## 4 内容字段与小节（{len(d.active)} 类 / {d.group_count} 节 / {d.field_count} 字段）

字段只写在 `## 知识主体` 一节内，按下面给定的小节顺序分块。表格固定三列：`| 字段 | 值 | 证据 |`；证据写 `S1`、`S2`、`S1，p.227`，无来源写 `未核`。
「级别」取值：主干＝原则上必写（无据则整条不出现）、条件＝满足条件才写、可选＝有实质内容才写。
"""]
    for t in d.active:
        st = d.schema["types"].get(t["id"])
        if not st:
            continue
        subs = "、".join(f"`{s['id']}`" for s in t["sub_types"])
        parts.append(f"""
### 4.{d.active.index(t) + 1} `{t['id']}` {t['zh']}

目录 `{st['dir']}`｜子类：{subs}
""")
        if t.get("boundary"):
            parts.append(f"边界：{t['boundary']}\n")
        for g in st["content_groups"]:
            rows = [[f"`{f['id']}`", f["zh"], LEVEL_ZH.get(f["level"], f["level"]),
                     f.get("value", ""), f["rule"]] for f in g["fields"]]
            parts.append(f"**{g['name']}**（{len(g['fields'])} 字段）\n\n" +
                         md_table(["字段", "中文", "级别", "值形式", "规则"], rows) + "\n")
    return "\n".join(parts)


def sec_relations(d: Data) -> str:
    dom = {p["id"]: p for p in d.pred_dom}
    base = [p for p in d.pred_base if p not in dom]
    rows = [[f"`{p['id']}`", p.get("zh", ""), f"`{p['inverse']}`"] for p in d.pred_dom]
    cols = d.rel_cols
    parts = [f"""
## 5 关系层

### 5.1 谓词只能取自受控表

共 {len(d.pred_all)} 个＝源侧 {len(d.pred_base)} 个 ＋ 本域补充 {len(d.pred_dom)} 个。不得自造谓词，不得用「相关」「有关」代替。

源侧谓词：

{"、".join(f"`{p}`" for p in base)}

本域补充谓词（每条都有反向，方向写反即为错误）：

{md_table(["谓词", "中文", "反向"], rows)}

历史泛型 {'、'.join('`' + p + '`' for p in d.schema['relations']['legacy'])} 只读，不得新增。
"""]
    parts.append(f"""
### 5.2 关系记录（{len(cols)} 列）

{md_table(["#", "列"], [[str(i), f"`{c}`"] for i, c in enumerate(cols, 1)])}

每条关系至少写全：`relation_type`（受控谓词）、`target`（对方卡的固定路径）、`relation_source`、`review_status`，以及 `evidence_ref` 或 `needs_evidence` 之一。

- `relation_source`：{'、'.join('`' + x + '`' for x in d.schema['relations']['relation_source'])}
- `review_status`：{'、'.join('`' + x + '`' for x in d.schema['relations']['review_status'])}

`inferred_by_model` 必须配 `weak_inference`，不得写成 `evidence_backed_relation`。

### 5.3 四道门禁

1. 谓词在受控表内（{len(d.pred_all)} 个之一），否则不写。
2. 方向与反向谓词一致：A `patronized_by` B 等价于 B `patron_of` A，不得两边都写主谓颠倒的句子。
3. 每条关系带 `evidence_ref` 或显式 `needs_evidence`，不靠上下文默认。
4. 共现、同章、同标签、正文链接都不是关系；不升级为正式关系。

### 5.4 卡内呈现

`## 关系` 一节按宾语类型分组，每行一个谓词并链接到对方卡：

```markdown
**与机构**

- `member_of`：[<对方卡标题>](03-knowledge/units/institutions/<slug>.md)。<时间或范围>。[S1，p.45]
```

无关系写「（暂无）」，不写推测。
""")
    return "\n".join(parts)


def sec_evidence(d: Data) -> str:
    ev = d.evidence
    rules = {}
    for e in d.manual["evidence_rules"]:
        if e["rule"] and e["rule"] != "ku_id":
            rules.setdefault(e["field"], e["rule"])
    rows = []
    for i, c in enumerate(ev["columns"], 1):
        fallback = {"ku_id": "所属卡片 id，与文件名同 slug", "field": "该值所在的字段 id（取自本类型字段表）"}
        rows.append([str(i), f"`{c}`", rules.get(c) or fallback.get(c, "—")])
    parts = [f"""
## 6 证据层

### 6.1 九列

每个值一行，卡片旁的证据侧车保存：

{md_table(["#", "列", "规则"], rows)}

### 6.2 `claim_scope` 五级

{md_table(["取值", "证明力"], [[f"`{x['value']}`", x['desc']] for x in d.manual['claim_scope']])}

一级身份命中只能支撑 `entity_identity_only`，不能撑起整卡内容。

### 6.3 独立性分组

{md_table(["分组", "含哪些来源"], [[f"`{x['value']}`", x['members']] for x in d.manual['independence']])}

同书不同章节同组；Wikipedia 与 Wikidata 同组。所谓「两个来源」若同组，只算一个。

### 6.4 状态派生

{md_table(["状态", "条件"], [
    ["`unverified`", "没有可回访证据，或证据只到身份层"],
    ["`source_backed`", "有可回访来源，且只有单一独立性分组支持"],
    ["`partially_verified`", "同一陈述有 ≥2 个独立分组支持"],
    ["`externally_verified`", "完整独立核实；仅人工裁决可写，模型不得自封"],
])}

整卡取所有陈述的最低值。未知只用三选一：{'、'.join('「' + x + '」' for x in ev['unknown_tokens'])}。
"""]
    return "\n".join(parts)


def sec_naming(d: Data) -> str:
    rules = {r["type"]: r for r in d.tax["naming_rules"]}
    rows = []
    for t in d.active:
        r = rules.get(t["id"])
        pattern = f"`{r['pattern']}`" if r and r["pattern"] else "`<english-slug>.md`（源侧无专用规则，沿用目录 ＋ 英文短横线）"
        ex = "、".join(f"`{e}`" for e in (r["examples"][:2] if r else [])) or "—"
        rows.append([f"`{t['id']}`", t["zh"], f"`{d.schema['types'][t['id']]['dir']}`", pattern, ex])
    forb = [[str(x["no"]), x["rule"],
             "；".join(x.get("examples", [])[:2]) or "—"] for x in d.tax["forbidden"]]
    groups: list[tuple[str, list[str]]] = [("", [])]
    for y in d.tax["year_rules"]:
        y = y.strip()
        if not y or y.startswith("#"):
            continue
        if y.endswith("：") and not y.startswith(("-", "✅", "❌")):
            groups.append((y.rstrip("："), []))
        else:
            item = y if y.startswith("- ") else f"- {y}"
            groups[-1][1].append(item)
    years = []
    for label, items in groups:
        if not items:
            continue
        years.append((f"**{label}**\n" if label else "") + "\n".join(items))
    return f"""
## 7 命名与目录

{md_table(["type", "中文", "目录", "文件名模式", "示例"], rows)}

命名禁忌（{len(forb)} 条）：

{md_table(["#", "规则", "例"], forb)}

年份后缀（`work` / `event` 强制）：

{chr(10).join(chr(10) + y for y in years).lstrip()}
"""


def sec_forbidden(d: Data) -> str:
    fp = d.profile["field_policy"]
    anti = [[f"`## {s['id']}`", s["antipattern"]] for s in d.schema["sections"] if s.get("antipattern")]
    return f"""
## 8 禁止事项

### 8.1 字段层

1. 类型专有属性一律写 `## 知识主体`，不得新增 frontmatter 字段。
2. 指向另一知识元的字段（{len(fp['forbidden_content_fields'])} 个）不得出现在内容区。
3. 无来源支持的字段整条不出现，不写「待补」「暂无」「None」「不详」。
4. 未知只写「未核」「未载」「不适用」三者之一。
5. `evidence_status`、`confidence`、`source_count` 是派生值，不得手填。

### 8.2 写法层（逐节）

{md_table(["节", "不得写成"], anti)}

### 8.3 通则

- 不编造数值、日期、人名、书名、机构名、引文。
- 引文逐字并给定位；转述不加引号，也不反译成引文。
- 不把计划写成已发生、把影响写成结果、把相似写成继承。
- 不把 claim、topic、theme 写成知识元卡。
- 不用「具有重要意义」「影响深远」代替具体内容。
- 不用范围声明（「本来源限于……」）替代对象描述。
"""


def sec_check(d: Data) -> str:
    gates = [[g.split(" ")[0], " ".join(g.split(" ")[1:])] for g in d.schema["gates"]]
    return f"""
## 9 交稿前自检

{md_table(["门禁", "查什么"], gates)}

逐条问自己：

1. 类型是按第 2 节顺序判出来的，还是按「看起来像什么」猜的？
2. 每个值都能在 `sources` 里找到落点吗？
3. 内容区有没有偷偷写关系？
4. 有没有把「未核」写成看起来像结论的话？
5. `evidence_status` 是否仍为 `unverified`，而不是自封已核实？
"""


# ---------------------------------------------------------------- 紧凑版

def compact(d: Data) -> str:
    acc = [head(d, f"{d.name}知识元建卡 · 紧凑契约",
                "用法：整份粘贴为系统提示词，再逐条发送来源文本。")]
    acc.append(sec_role(d))

    rows = [[s["step"], s["question"], f"`{s['result']}`"] for s in d.profile["decision_order"]]
    acc.append(f"""
## 1 判定顺序（命中即停）

{md_table(["步", "问题", "落点"], rows)}
""")

    lines = []
    for t in d.active:
        lines.append(f"- `{t['id']}` {t['zh']}：{t.get('test', '')}"
                     + (f"（子类 {'/'.join(s['id'] for s in t['sub_types'][:6])} 等 {len(t['sub_types'])} 个）"
                        if t["sub_types"] else ""))
    acc.append(f"## 2 {len(d.active)} 类\n\n" + "\n".join(lines) + "\n")
    bp = d.profile.get("boundary_policy", {})
    if bp:
        acc.append("### 2.1 边界四条（优先于类型名）\n\n"
                   + "\n".join(f"- {x['rule']}：{x['detail']}" for x in bp["principles"][:4]) + "\n")

    tiers = []
    for tier in d.meta["tiers"]:
        ids = "、".join(f"`{f['id']}`" for f in tier["fields"])
        tiers.append(f"- **{tier['id']} {TIER_ZH.get(tier['id'], tier.get('zh', ''))}**（{len(tier['fields'])}）：{ids}")
    secs = "、".join(f"`{s['id']}`" + ("*" if not s["required"] else "") for s in d.schema["sections"])
    acc.append(f"""
## 3 卡片形态

frontmatter 只放身份与治理，{len(d.meta_fields)} 个字段：

{chr(10).join(tiers)}

正文十二节按序（带星号者可选，无内容整节省略）：

{secs}

`## 知识主体` 内表格固定 `| 字段 | 值 | 证据 |`，证据写 `S1` / `S1，p.227` / `未核`。
`title` 格式「中文名（English Name）」；派生值初始 `evidence_status: unverified`、`confidence: low`、`consensus: tentative`。
""")

    blocks = []
    for t in d.active:
        st = d.schema["types"][t["id"]]
        gs = "；".join(f"{g['name']}：" + "、".join(f["id"] for f in g["fields"])
                       for g in st["content_groups"])
        blocks.append(f"- **`{t['id']}` {t['zh']}**（`{st['dir']}`）：{gs}")
    acc.append("## 4 各类型字段与小节\n\n" + "\n".join(blocks) + "\n")

    acc.append(f"""
## 5 关系

谓词只能取受控表，共 {len(d.pred_all)} 个：

{"、".join(f"`{p}`" for p in d.pred_all)}

本域补充的 {len(d.pred_dom)} 个必须成对使用，方向不得反。

每条关系写全：`relation_type`、`target`、`relation_source`、`review_status`，以及 `evidence_ref` 或 `needs_evidence`。
共现、同章、同标签、正文链接都不是关系。

## 6 证据

九列：{" | ".join(d.evidence["columns"])}

`claim_scope`：{"、".join(f"`{x}`" for x in d.evidence["claim_scope"])}
独立性分组：{"、".join(f"`{x}`" for x in d.evidence["independence_group"])}

单源封顶 `source_backed`；`partially_verified` 需 ≥2 个独立分组；`externally_verified` 仅人工可写。
未知只写「未核」「未载」「不适用」。

## 7 命名

- 文件名只用 `a-z0-9-`；不带 `-work`、`-publication`、`-procedure`、`-place` 等冗余后缀
- `work`、`event` 必须带年份后缀（`-1858`、`-1849-1854`）
- 不用拼音，不用 doc-id 前缀

## 8 禁止

1. 不补史实；无来源写「未核」。
2. 关系不进内容区；指向另一知识元的字段一律进关系层。
3. 不新增 frontmatter 字段；类型属性只写 `## 知识主体`。
4. 不写占位（待补／暂无／None）；不用意义套话。
5. 不自封核实等级，不把计划写成已发生。

## 9 自检

{"；".join(g for g in d.schema["gates"])}
""")
    return "\n".join(acc)


# ---------------------------------------------------------------- 主流程

def build() -> dict[Path, str]:
    d = Data()
    full = head(d, f"{d.name}知识元建卡 · 单文件契约",
               "用法：整份粘贴为系统提示词或首条消息，之后逐条发送来源文本，模型按本契约输出卡片。")
    full += sec_role(d) + sec_layers(d) + sec_types(d) + sec_card(d)
    full += sec_fields(d) + sec_relations(d) + sec_evidence(d)
    full += sec_naming(d) + sec_forbidden(d) + sec_check(d)
    out = {OUT_FULL: full, OUT_COMPACT: compact(d)}
    annex = ANNEX.read_text(encoding="utf-8").strip() if ANNEX.exists() else ""
    if annex:
        out[OUT_V3] = (full.rstrip() + "\n\n---\n\n" + annex + "\n")
    if annex and BOUNDARY.exists():
        edge = BOUNDARY.read_text(encoding="utf-8").strip()
        out[OUT_V4] = (full.rstrip() + "\n\n---\n\n" + annex + "\n\n---\n\n" + edge + "\n")
        if ADMISSION.exists():
            role = ADMISSION.read_text(encoding="utf-8").strip()
            # v5 的章号从 12 起；第 11 章之后接角色与准入
            out[OUT_V5] = (full.rstrip() + "\n\n---\n\n" + annex + "\n\n---\n\n"
                           + edge + "\n\n---\n\n" + role + "\n")
            if EVIDENCE.exists() and STATUS.exists():
                ev = EVIDENCE.read_text(encoding="utf-8").strip()
                st = STATUS.read_text(encoding="utf-8").strip()
                out[OUT_V6] = (full.rstrip() + "\n\n---\n\n" + annex + "\n\n---\n\n"
                               + edge + "\n\n---\n\n" + role + "\n\n---\n\n"
                               + ev + "\n\n---\n\n" + st + "\n")
    return out


def main() -> None:
    outputs = build()
    check = "--check" in sys.argv
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    bad = []
    for path, text in outputs.items():
        if check:
            cur = path.read_text(encoding="utf-8") if path.exists() else ""
            if cur != text:
                bad.append(path.name)
            continue
        path.write_text(text, encoding="utf-8", newline="\n")
        print(f"写出 {path.relative_to(PKG)}  {len(text):,} 字符  {text.count(chr(10)):>4} 行")
    if check:
        if bad:
            print("漂移：" + "、".join(bad))
            raise SystemExit(1)
        print(f"一致：portable {len(outputs)} 份产物与输入零漂移")


if __name__ == "__main__":
    main()
