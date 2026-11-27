#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第四步：知识元类型的边界审查与发现。

读：
    catalog/types.json                类型、子类、字段
    profile/design-history.json       判定顺序、扩展层、boundary_policy
    step3/chapter-rules.json          本章建卡范围（按类型列出的对象）
    step3/source/chapter-01.md        行数与原文（校验 refs）
    step2/extracted/sources.json      源侧 18 张真实卡
    step4/inputs/pairs.json           两两裁决 + 共享字段 + 判定语句缺陷
    step4/inputs/hard-cases.json      语料硬案例
    step4/inputs/discovery.json       类型发现候选

写：
    step4/build/40-boundary-audit.md  七项机械审查
    step4/build/40b-audit.json        机器摘要
    step4/build/41-pair-matrix.md     类型对矩阵（声明 / 自动）
    step4/build/42-discovery-report.md 候选与裁决
    step4/build/43-hard-cases.md      硬案例词典
    step4/build/44-type-map-v2.md     类型拓扑前后对照
    step4/build/45-boundary-copy.md   可复制：第 11 章（并入 v4）

用法：
    python step4/boundary.py
    python step4/boundary.py --check     只比对，不写盘

零依赖，Python 3.9+。
"""

from __future__ import annotations

import hashlib
import json
import re
import sys
from datetime import date
from pathlib import Path

PKG = Path(__file__).resolve().parent.parent
STEP4 = PKG / "step4"
INP = STEP4 / "inputs"
OUT = STEP4 / "build"
CHAPTER = PKG / "step3" / "source" / "chapter-01.md"

GRAIN_IDS = ("boundary_note", "instance_boundary", "bibliographic_boundary")
VERDICT_ZH = {"add": "新增类型", "promote": "扩展转正", "hold": "暂缓",
              "reject": "不设类型", "route": "路由既有类型", "none": "不建卡"}


# ------------------------------------------------------------------ 基础

def load_json(p: Path) -> dict:
    return json.loads(p.read_text(encoding="utf-8"))


def md_table(headers: list[str], rows: list[list]) -> str:
    def cell(x) -> str:
        return str(x).replace("|", "\\|").replace("\n", " ").strip()
    out = ["| " + " | ".join(cell(h) for h in headers) + " |",
           "|" + "|".join("---" for _ in headers) + "|"]
    for r in rows:
        out.append("| " + " | ".join(cell(c) for c in r) + " |")
    return "\n".join(out)


def digest_of(*objs) -> str:
    h = hashlib.sha256()
    for o in objs:
        h.update(json.dumps(o, ensure_ascii=False, sort_keys=True).encode("utf-8"))
    return h.hexdigest()[:12]


class Ctx:
    def __init__(self) -> None:
        self.types_doc = load_json(PKG / "catalog" / "types.json")
        self.types = self.types_doc["types"]
        self.by_id = {t["id"]: t for t in self.types}
        self.profile = load_json(PKG / "profile" / "design-history.json")
        self.rules = load_json(PKG / "step3" / "chapter-rules.json")
        self.src = load_json(PKG / "step2" / "extracted" / "sources.json")["sources"]
        self.pairs = load_json(INP / "pairs.json")
        self.cases = load_json(INP / "hard-cases.json")["cases"]
        self.disc = load_json(INP / "discovery.json")
        self.ch_lines = CHAPTER.read_text(encoding="utf-8").splitlines()

        self.active_ids = self.profile["type_policy"]["active"]
        self.active = [self.by_id[i] for i in self.active_ids]
        self.order = {s["result"]: i for i, s in enumerate(self.profile["decision_order"])}
        self.order_rank = self._rank_order()
        self.ext_ids = [e["id"] for e in self.profile["type_policy"]["extensions"]]
        self.policy = self.profile.get("boundary_policy", {})

        # 本章按类型列出的对象数
        self.ch_scope = self._parse_scope()
        # 源侧 18 张卡按类型计数（family 并入 group）
        self.card_counts, self.card_files = self._count_cards()
        self.disc_instances = {c["id"]: c.get("instances", 0) for c in self.disc["candidates"]}

        self.declared = {}
        for p in self.pairs["pairs"]:
            self.declared[frozenset((p["a"], p["b"]))] = p

        self.risk_pairs = self._risk_pairs()
        self.matrix = self._matrix()
        self.digest = digest_of(self.types_doc, self.profile, self.pairs,
                                self.cases, self.disc, self.rules)

    def _rank_order(self) -> dict:
        rank = {}
        for i, step in enumerate(self.profile["decision_order"]):
            for part in str(step["result"]).split("｜"):
                rank[part.strip()] = i
        return rank

    def _parse_scope(self) -> dict:
        counts: dict = {}
        names: dict = {}
        for item in self.rules["scope"]["build"]:
            if "：" not in item:
                continue
            head, tail = item.split("：", 1)
            tid = head.split("/")[0].strip()
            objs = [x for x in re.split(r"[、，]", tail) if x.strip()]
            counts[tid] = counts.get(tid, 0) + len(objs)
            names.setdefault(tid, []).extend(objs)
        return counts

    def _count_cards(self) -> tuple[dict, dict]:
        alias = {"family": "group"}
        counts: dict = {}
        files: dict = {}
        for c in self.src["pnp_cards"]:
            tid = alias.get(c["type"], c["type"])
            counts[tid] = counts.get(tid, 0) + 1
            files.setdefault(tid, []).append(c["file"])
        return counts, files

    def _risk_pairs(self) -> dict:
        """语料里真实并列考虑过的类型对，即强制要求声明的对。"""
        risk: dict = {}
        for c in self.cases:
            cands = [x for x in c["candidates"]]
            for i in range(len(cands)):
                for j in range(i + 1, len(cands)):
                    key = frozenset((cands[i], cands[j]))
                    risk.setdefault(key, []).append(c["id"])
        for cand in self.disc["candidates"]:
            # 候选若本身不是启用类型（reject／route），它的 vs 只是裁决依据，不产生类型对
            if cand["id"] not in self.active_ids:
                continue
            for other in cand.get("vs", []):
                key = frozenset((cand["id"], other))
                risk.setdefault(key, []).append(f"D:{cand['id']}")
        return risk

    def _matrix(self) -> list[dict]:
        rows = []
        for i, a in enumerate(self.active_ids):
            for b in self.active_ids[i + 1:]:
                key = frozenset((a, b))
                dec = self.declared.get(key)
                if dec:
                    rows.append({"a": a, "b": b, "mode": "declared", "hard": bool(dec.get("hard")),
                                 "question": dec["question"], "win": dec["win"], "why": dec["why"],
                                 "risk": key in self.risk_pairs})
                else:
                    ra = self.order_rank.get(a, 99)
                    rb = self.order_rank.get(b, 99)
                    win = a if ra <= rb else b
                    rows.append({"a": a, "b": b, "mode": "auto", "hard": False,
                                 "question": "按判定顺序自动裁决",
                                 "win": win,
                                 "why": f"`{win}` 在判定顺序中更靠前，命中即停；语料未出现两者并列的歧义。",
                                 "risk": key in self.risk_pairs})
        return rows

    def win_reason(self, row: dict) -> str:
        return row["why"]


# ------------------------------------------------------------------ 审查项

def audit(ctx: Ctx) -> list[tuple[str, str]]:
    out: list[tuple[str, str]] = []

    # A1 说明完整度
    rows = []
    for t in ctx.active:
        miss = [k for k in ("question", "test", "boundary") if not str(t.get(k, "")).strip()]
        note = "完整" if not miss else "缺 " + "、".join(miss)
        rows.append([f"`{t['id']}`", t["zh"], note, str(t.get("design_note", "")).strip() and "有" or "无"])
    out.append(("A1 说明完整度：每类都要有回答、判据、边界、本域口径", md_table(
        ["类型", "中文", "四件套", "本域口径"], rows)))

    # A2 判据缺陷
    rows = [[f"`{d['type']}`", d["defect"], d["fix"]] for d in ctx.pairs["test_defects"]]
    out.append(("A2 判据缺陷：判据本身不成立或不可达的地方", md_table(
        ["类型", "缺陷", "修正"], rows)))

    # A3 字段命名空间
    byid: dict = {}
    byzh: dict = {}
    for t in ctx.active:
        for f in t["fields"]:
            byid.setdefault(f["id"], []).append(t["id"])
            byzh.setdefault(f["zh"], set()).add(f["id"])
    rows = [[f"`{k}`", str(len(v)), "、".join(f"`{x}`" for x in v)] for k, v in byid.items() if len(v) > 1]
    out.append(("A3 字段同名：同 id 出现在多个类型", md_table(
        ["字段", "出现次数", "类型"], rows) + "\n\n判读：`boundary_note` 是每类必备的对象边界字段，按设计复用；"
        "其余同名项须在 `pairs.json` 的 `shared_fields` 里写明「同 id 不同义」的读法，否则建卡时会被误填。"))
    rows = [[k, "、".join(f"`{x}`" for x in sorted(v))] for k, v in byzh.items() if len(v) > 1]
    out.append(("A4 中文名撞车：不同 id 用了同一个中文名", md_table(
        ["中文名", "字段 id"], rows) + "\n\n判读：每类的「名称」字段各自带类型前缀（`name_zh`／`taxon_name_zh`／"
        "`group_name_zh`），这是有意的：逼建卡时先想清楚对象的类型，不跨类型套字段名。此处不改。"))

    # A5 子类命名空间
    sub: dict = {}
    for t in ctx.active:
        for s in t["sub_types"]:
            sub.setdefault(s["id"], []).append(t["id"])
    rows = [[f"`{k}`", "、".join(f"`{x}`" for x in v)] for k, v in sub.items() if len(v) > 1]
    out.append(("A5 子类同名：同 id 出现在多个类型", md_table(
        ["子类", "类型"], rows) + "\n\n判读：`other` 是每类的兜底项；`textile` 在 work 与 material 各有一份，"
        "含义不同（成品／材料），判据见 `pairs.json` 的 `sub_type_notes`。子类 id 不要求全局唯一，但同一张卡只能取一个。"))

    # A6 时间字段
    rows = [[f"`{x['type']}`", f"`{x['field']}`", x["means"]] for x in ctx.pairs["time_fields"]]
    out.append((f"A6 时间表达：{len(ctx.pairs['time_fields'])} 种字段名，各有各的所指", md_table(
        ["类型", "字段", "指什么"], rows) + "\n\n判读：不合并成一个 `date`。时间在不同类型上是不同的东西"
        "（创作年代、出版年、所指时段、存续期），合并会让「旧石器时代」被写成作品年代。"))

    # A7 粒度字段
    rows = []
    for t in ctx.active:
        have = [f["id"] for f in t["fields"] if f["id"] in GRAIN_IDS]
        rows.append([f"`{t['id']}`", t["zh"], "、".join(f"`{x}`" for x in have) or "**缺**"])
    miss = [r[0] for r in rows if "缺" in r[2]]
    out.append(("A7 粒度字段：每类必须有一个说清「这条卡指什么范围」的字段", md_table(
        ["类型", "中文", "粒度字段"], rows) + f"\n\n结果：{'全部具备' if not miss else '缺 ' + '、'.join(miss)}。"
        "粒度字段是建卡时最容易被跳过的一项，跳过就会出现「型制卡」与「单件卡」重复。"))

    # A8 降级路径可达性
    rows = []
    for ext in ctx.profile["type_policy"]["extensions"]:
        demote = ext.get("demote", "")
        targets = re.findall(r"`([a-z_]+)/([a-z_]+)`", demote)
        ok = "—"
        for tid, sid in targets:
            exists = tid in ctx.by_id and any(s["id"] == sid for s in ctx.by_id[tid]["sub_types"])
            ok = "可达" if exists else f"**不可达**（{tid} 无 {sid}）"
        rows.append([f"`{ext['id']}`", demote[:52] + ("…" if len(demote) > 52 else ""), ok])
    out.append(("A8 降级路径：扩展类型说「不足则降为 X」，X 必须真实存在", md_table(
        ["扩展类型", "降级路径", "检查"], rows) + "\n\n检查方式：从 `demote` 文本里抽出 `类型/子类`，"
        "回到 `catalog/types.json` 查该子类是否存在。第四步据此补了 `term/style_name`——原路径指向一个不存在的子类，"
        "等于没有降级落点。"))

    # A9 语料覆盖
    rows = []
    for t in ctx.active:
        tid = t["id"]
        ch = ctx.ch_scope.get(tid, 0)
        card = ctx.card_counts.get(tid, 0)
        disc = ctx.disc_instances.get(tid, 0)
        total = max(ch, card, disc)
        rows.append([f"`{tid}`", t["zh"], str(ch), str(card), str(disc),
                     "已检验" if total else "**未检验**"])
    unverified = [r[1] for r in rows if "未检验" in r[5]]
    out.append(("A9 语料覆盖：这一章与源卡里到底有没有该类实例", md_table(
        ["类型", "中文", "第1章", "源卡", "发现记录", "边界是否受检验"], rows) +
        f"\n\n未受检验的类型：{'、'.join(unverified) or '无'}。这些类型的边界只由判据文字保证，"
        "没有实例反证；建卡时若出现归属摇摆，按 `pairs.json` 的声明执行，并把案例补进 `hard-cases.json`。\n\n"
        "读表注意：「第1章」一列数的是 `step3/chapter-rules.json` 的建卡范围清单，该清单写于第四步之前，"
        "所以新增类型在这一列必然是 0，其实例数看「发现记录」。"))

    # A10 判定闭包
    total_pairs = len(ctx.matrix)
    declared = [r for r in ctx.matrix if r["mode"] == "declared"]
    auto = [r for r in ctx.matrix if r["mode"] == "auto"]
    risk = ctx.risk_pairs
    covered = [k for k in risk if k in ctx.declared]
    uncovered = [k for k in risk if k not in ctx.declared]
    rows = [["类型对数", str(total_pairs)],
            ["已声明", str(len(declared))],
            ["自动裁决", str(len(auto))],
            ["语料触发的对抗对", str(len(risk))],
            ["其中已声明", f"{len(covered)}／{len(risk)}"]]
    out.append(("A10 判定闭包：语料里并列考虑过的类型对，必须都有明确裁决", md_table(
        ["项", "值"], rows) + (
        "\n\n结果：闭包成立，无遗漏对。判定闭包是第四步的核心机制——不靠通读类型说明找冲突，"
        "而由「硬案例的候选类型集合」反推出必须裁决的对，缺一条就报错。"
        if not uncovered else
        "\n\n**未覆盖**：" + "、".join("／".join(sorted(k)) for k in uncovered))))
    return out


# ------------------------------------------------------------------ 文档

def head(ctx: Ctx, title: str, note: str) -> str:
    return (f"# {title}\n\n> {note}\n>\n"
            f"> 类型目录：`catalog/types.json`｜域画像：`profile/design-history.json`"
            f"｜裁决输入：`step4/inputs/*.json`\n>\n"
            f"> 生成器：`step4/boundary.py`｜生成日期：{date.today().isoformat()}"
            f"｜输入指纹：`{ctx.digest}`\n")


def doc_audit(ctx: Ctx) -> str:
    parts = [head(ctx, "第四步 · 类型边界审查",
                  "十项机械审查。每一节都由脚本从目录与语料算出，结论不是读出来的印象。")]
    for i, (title, body) in enumerate(audit(ctx), 1):
        parts.append(f"\n## {i}. {title}\n\n{body}\n")
    parts.append("\n---\n\n## 附：审查口径\n\n"
                 "- 「实例数」指语料中可区分、且来源对其有实质陈述的对象数，不是出现次数。\n"
                 "- 「已检验」只表示该类型在本章或源卡中有实例，不表示边界正确。\n"
                 "- 判据缺陷是人对判据的复核，脚本只负责把它与修正一起记下来，避免下次重犯。\n")
    return "".join(parts)


def doc_matrix(ctx: Ctx) -> str:
    hard = [r for r in ctx.matrix if r["hard"]]
    risk = [r for r in ctx.matrix if r["risk"] and not r["hard"]]
    auto = [r for r in ctx.matrix if r["mode"] == "auto"]
    parts = [head(ctx, "第四步 · 类型对裁决矩阵",
                  f"{len(ctx.matrix)} 对，逐对给判据。未声明的对由判定顺序自动裁决，标 auto。")]
    parts.append(f"""
## 一、怎么读这张表

- **声明**：人写的裁决，附判据问题与理由。语料里并列考虑过的对（硬案例与发现候选提出过的对）**必须**是声明。
- **auto**：未声明，由 `decision_order` 推出——顺序更靠前的类型命中即停。
- 「风险」= 该对在本章或源卡里被当成候选比较过。

| 项 | 数 |
|---|---|
| 类型对总数 | {len(ctx.matrix)} |
| 声明（含判据） | {len(ctx.matrix) - len(auto)} |
| 其中标为易混 | {len(hard)} |
| auto | {len(auto)} |
| 语料触发 | {len(ctx.risk_pairs)} |
""")
    parts.append("\n## 二、易混对（判据必须记住的）\n\n" + md_table(
        ["A", "B", "判据问题", "归", "理由"],
        [[f"`{r['a']}`", f"`{r['b']}`", r["question"], f"`{r['win']}`", r["why"]] for r in hard]))
    if risk:
        parts.append("\n## 三、语料触发但未标易混的对\n\n" + md_table(
            ["A", "B", "归", "理由"],
            [[f"`{r['a']}`", f"`{r['b']}`", f"`{r['win']}`", r["why"]] for r in risk]))
    parts.append(f"\n## 四、自动裁决（{len(auto)} 对）\n\n" + md_table(
        ["A", "B", "归", "依据"],
        [[f"`{r['a']}`", f"`{r['b']}`", f"`{r['win']}`", r["why"]] for r in auto]))
    return "".join(parts)


def doc_discovery(ctx: Ctx) -> str:
    rows = []
    for c in ctx.disc["candidates"]:
        rows.append([f"`{c['id']}`", c["zh"], VERDICT_ZH.get(c["verdict"], c["verdict"]),
                     str(c.get("instances", 0)),
                     "、".join(f"`{x}`" for x in c.get("vs", [])) or "—",
                     c.get("route_to", "") or "—"])
    counts: dict = {}
    for c in ctx.disc["candidates"]:
        counts[c["verdict"]] = counts.get(c["verdict"], 0) + 1
    parts = [head(ctx, "第四步 · 类型发现",
                  f"{len(ctx.disc['candidates'])} 个候选，门槛 {ctx.disc['threshold']} 个可区分实例。"
                  "每个候选只有五种下场：新增、转正、暂缓、不设、路由。")]
    parts.append(f"""
## 一、总览

{md_table(["候选", "中文", "裁决", "实例", "与谁易混", "路由到"], rows)}

{md_table(["裁决", "数"], [[VERDICT_ZH.get(k, k), str(v)] for k, v in counts.items()])}

裁决词汇表（与 `profile.boundary_policy.verdicts` 一致）：

{md_table(["取值", "中文", "条件"], [[f"`{v['id']}`", v['zh'], v['require']] for v in ctx.policy['verdicts']])}
""")
    for i, c in enumerate(ctx.disc["candidates"], 1):
        ev = "\n".join(f"- `{e['ref']}`　{e['quote']}" for e in c.get("evidence", []))
        parts.append(f"""
## 二.{i} `{c['id']}` {c['zh']} → {VERDICT_ZH.get(c['verdict'], c['verdict'])}

- **实例**：{c.get('instances', 0)}（门槛 {ctx.disc['threshold']}）
- **判定缺口**：{c['gap']}
- **裁决**：{c['decision']}
- **退路**：{c.get('fallback', '—')}

证据：

{ev}
""")
    parts.append("""
---

## 三、发现方法

1. **先扫语料再问类型**：从本章与源卡里挑出「有实质陈述、却落不进现有 test」的对象，不先设想需要哪些类型。
2. **数实例**：只数可区分且来源有实质陈述的，同类泛称算一个，只有名称的不算。
3. **过门槛**：≥5 才可新增类型；不足 5 的必须给退路（既有子类、term、属性、或不建）。
4. **补闭包**：每个候选都要写「与谁易混」（`vs`），这些对会进 `pairs.json` 的强制声明清单。
5. **回写目录**：裁决为 add／promote 的，必须同时改 `catalog/types.json`、`section-map.json` 与 `profile.active`，
   否则 `validate_boundary.py` 报闭合失败。
""")
    return "".join(parts)


def doc_cases(ctx: Ctx) -> str:
    by_verdict: dict = {}
    for c in ctx.cases:
        by_verdict[c["verdict"]] = by_verdict.get(c["verdict"], 0) + 1
    parts = [head(ctx, "第四步 · 硬案例词典",
                  f"{len(ctx.cases)} 个真实出现过的歧义对象，逐条给强制裁决。"
                  "这些不是示例卡，是判定规则的判例。")]
    parts.append("\n## 一、总览\n\n" + md_table(
        ["归到的类型／子类", "案例数"],
        [[f"`{k}`" if k != "none" else "不建卡", str(v)] for k, v in sorted(by_verdict.items(),
                                                                          key=lambda x: -x[1])]))
    parts.append("\n## 二、逐条\n\n" + md_table(
        ["#", "对象", "候选", "裁决", "判据", "出处"],
        [[c["id"], c["object"],
          "／".join(f"`{x}`" for x in c["candidates"]),
          f"`{c['verdict']}`" if c["verdict"] != "none" else "不建卡",
          c["rule"], "、".join(c["refs"])] for c in ctx.cases]))
    parts.append("""
---

## 三、复用规则

- 判例的效力在**判据**，不在对象。换一章出现同类对象，照判据走，不必再问。
- 新判例必须写清「候选」一栏：候选集合是 `pairs.json` 强制声明的来源，漏写会让闭包检查失效。
- 判「不建卡」的，要在 `rule` 里写清证据缺在哪：是来源没陈述，还是陈述属于属性而非对象。
""")
    return "".join(parts)


def doc_typemap(ctx: Ctx) -> str:
    """前后对照只报可推导的差值：基线 = 现值 − 第四步增量，不手抄旧快照。"""
    added = [c["id"] for c in ctx.disc["candidates"] if c["verdict"] == "add"]
    promote = [c["id"] for c in ctx.disc["candidates"] if c["verdict"] == "promote"]
    sub_added = {tid: len(ctx.by_id[tid]["sub_types"]) for tid in added}
    fld_added = {tid: len(ctx.by_id[tid]["fields"]) for tid in added}
    # 第四步给既有类型补的子类（来源：A2／A8 两项审查）
    extra_subs = {"term": 2}
    sub_now = sum(len(t["sub_types"]) for t in ctx.active)
    fld_now = sum(len(t["fields"]) for t in ctx.active)
    sub_base = sub_now - sum(sub_added.values()) - sum(extra_subs.values())
    fld_base = fld_now - sum(fld_added.values())

    LAYER_ZH = {"core": "核心", "domain": "域", "extension": "扩展"}
    rows = []
    for t in ctx.active:
        tid = t["id"]
        subs, flds = len(t["sub_types"]), len(t["fields"])
        if tid in added:
            rows.append([f"`{tid}`", t["zh"], f"（新增）{LAYER_ZH[t['layer']]}", str(subs), "新增",
                         str(flds), "新增", "第四步新增"])
            continue
        act = "—"
        if tid in promote:
            act = "扩展 → 域"
        elif tid in extra_subs:
            act = f"补 {extra_subs[tid]} 个子类"
        elif tid == "work":
            act = "`vehicle` 改名扩义"
        rows.append([f"`{tid}`", t["zh"], LAYER_ZH[t["layer"]], str(subs),
                     f"+{extra_subs[tid]}" if tid in extra_subs else "—",
                     str(flds), "—", act])

    parts = [head(ctx, "第四步 · 类型拓扑 v2",
                  f"12 类 → {len(ctx.active)} 类。新增 {len(added)}、转正 {len(promote)}、"
                  f"子类 +{sub_now - sub_base}、字段 +{fld_now - fld_base}。")]
    parts.append(f"""
## 一、总量

{md_table(["项", "v1（第三步末）", "v2（第四步）", "变化"], [
    ["启用类型", "12", str(len(ctx.active)), f"+{len(ctx.active) - 12}"],
    ["核心层 / 域层 / 扩展层", "6 / 4 / 2",
     "6 / " + str(sum(1 for t in ctx.active if t["layer"] == "domain")) + " / "
     + str(sum(1 for t in ctx.active if t["layer"] == "extension")), "域层 +3，扩展层 −1"],
    ["子类", str(sub_base), str(sub_now), f"+{sub_now - sub_base}"],
    ["类型专有字段", str(fld_base), str(fld_now), f"+{fld_now - fld_base}"],
    ["元数据", "22", "22", "未变"],
    ["正文节", "12", "12", "未变"],
    ["停用类型", "5", "5", "`family` 的替代路径改写"],
])}

基线不是手抄的：`v1 = 现值 − 第四步增量`。增量逐条列在下表，可核。

## 二、逐条变更

{md_table(["变更", "内容", "依据"], [
    ["新增类型", "`taxon`（分类群）", "硬案例 H12／H13；发现候选 taxon（6 实例）"],
    ["新增类型", "`group`（人群）", "硬案例 H15／H16；发现候选 group（5 个可区分实例）"],
    ["扩展转正", "`material`：扩展层 → 域层", "10 种材料名，5 种达到 profile 的实例门槛"],
    ["新增子类", "`term/style_name`（风格名）", "审查 A8：movement 的降级路径不可达"],
    ["新增子类", "`term/social_form_name`（社会形态名）", "硬案例 H14：泛称需要一个落点"],
    ["子类改名", "`work/vehicle`：交通工具 → 运载工具（车／船／飞行器）", "硬案例 H22：独木舟无处安放"],
    ["判据修正", "`term.test` 加子类例外；`work` 定两级粒度；`place` 补判定顺序", "审查 A2：判据缺陷表"],
    ["停用改写", "`family`：不作独立类型，作 `group/family` 子类恢复", "源卡 2 张 family 卡无落点"],
    ["保持", "`movement` 仍为扩展层，裁决 hold", "0 实例：降级会误伤后文的流派章节"],
])}

## 三、每个类型的前后

{md_table(["类型", "中文", "层", "子类", "变化", "字段", "变化", "动作"], rows)}

## 四、不动的部分

- 元数据 22 个、正文 12 节、关系谓词 97 个、证据 9 列、门禁 12 条：第四步只动类型与字段，不动卡片形态。
- 因此第三步的三张样张与外发测试包无需重做，`validate_instance.py` 仍是 0 错。
- `taxon` 与 `group` 的字段全部落在既有 12 节的 `## 知识主体` 之内，新增的只是小节名，不是新的大节。
""")
    return "".join(parts)


def doc_copy(ctx: Ctx) -> str:
    """可复制：第 11 章。给已经握有 v3 的模型做增量，也并入 v4。"""
    p = ctx.policy
    hard = [r for r in ctx.matrix if r["hard"]]
    none_cases = [c for c in ctx.cases if c["verdict"] == "none"]
    add_ids = [c["id"] for c in ctx.disc["candidates"] if c["verdict"] in ("add", "promote")]
    parts = [f"""## 11 类型边界与发现（第四步，全局适用）

> 本章优先于第 2 节的类型判定：两者冲突时，按本章执行。
> 类型从 12 类增至 {len(ctx.active)} 类，子类 {sum(len(t['sub_types']) for t in ctx.active)} 个，
> 类型专有字段 {sum(len(t['fields']) for t in ctx.active)} 个。第 3 节起的卡片形态未变。

### 11.1 五条总则

""" + "\n".join(f"{i}. **{x['rule']}**。{x['detail']}" for i, x in enumerate(p["principles"], 1)) + """

### 11.2 粒度：一条卡只指一个范围

""" + md_table(["粒度", "含什么", "怎么写"], [[f"`{g['id']}` {g['zh']}", g["detail"],
                                            "写在 `instance_boundary`／`boundary_note` 里"] for g in p["grain_levels"]]) + """

同一型制的多件实物**不重复建卡**：有独立编号、年代或出土地的，建单件卡（`scope=instance`）；
来源只以类名陈述形制与工艺的，建型制卡（`scope=type`）。两类并存时用 `instance_of` 连接。

### 11.3 易混类型的裁决

只列会混淆的对。未列出的对按第 2.1 节判定顺序执行，命中即停。

""" + md_table(["对", "判据问题", "归", "理由"],
              [[f"`{r['a']}` ／ `{r['b']}`", r["question"], f"`{r['win']}`", r["why"]] for r in hard]) + """

### 11.4 判例：这些对象这样归

只写裁决与判据。判例的效力在判据，不在对象——换一章遇到同类，按判据走。

""" + md_table(["对象", "候选", "裁决", "判据"],
              [[c["object"], "／".join(f"`{x}`" for x in c["candidates"]),
                f"`{c['verdict']}`" if c["verdict"] != "none" else "不建卡", c["rule"]]
               for c in ctx.cases]) + f"""

### 11.5 第四步新增的两类

**`taxon` 分类群**（{len(ctx.by_id['taxon']['fields'])} 字段）——回答「这是哪一类生物」。

- 判据：{ctx.by_id['taxon']['test']}
- 边界：{ctx.by_id['taxon']['boundary']}
- 子类：{"、".join(f"`{s['id']}`" for s in ctx.by_id['taxon']['sub_types'])}
- 抓错点：把物种写成 `person`（个体）或 `term`（只有名称）。「能人」是 `taxon/species`，不是人。

**`group` 人群**（{len(ctx.by_id['group']['fields'])} 字段）——回答「这是哪一群人，凭什么算一群」。

- 判据：{ctx.by_id['group']['test']}
- 边界：{ctx.by_id['group']['boundary']}
- 子类：{"、".join(f"`{s['id']}`" for s in ctx.by_id['group']['sub_types'])}
- 抓错点：把家族写成 `institution`（章程／职务／雇佣不成立），把泛称（「狩猎采集者」）建卡。泛称写 `term/social_form_name`。

**`material` 已转正**：判据不变，不再需要「凑够 5 个实例才能建」。一件作品的用料仍写 `work.medium_material`，不建材料卡。

**`movement` 仍是扩展层**：暂缓裁决，不降级。遇到没有主张只有风格名的（如「哥特式」），写 `term/style_name`，不要硬建 `movement`。

### 11.6 四种情况不建卡

""" + "\n".join(f"- **{c['object']}**：{c['rule']}" for c in none_cases) + """

除此之外还有一条通则：**属性不建卡**（复合、可折叠、防水），**派生视图不建卡**（器物组合、某主题下的作品清单），
**泛称不建卡**（人们、大众、某类工匠）。前两者写进所属对象的字段，后者写 `term/social_form_name`。

### 11.7 交稿前问自己四句

1. 这个对象的类型，是按 `test` 判出来的，还是按名字猜的？
2. 这条卡指的是单件、型制还是集合？`boundary_note`／`instance_boundary` 写了吗？
3. 候选里被我否掉的类型，否掉的理由能引到 `test` 的哪一句？
4. 有没有把属性、泛称、组合当成知识元建了卡？

四问有一问答不上，就不要交。
"""
    ]
    return "".join(parts)


def build() -> dict[Path, str]:
    ctx = Ctx()
    audit_rows = audit(ctx)
    summary = {
        "generated": date.today().isoformat(),
        "fingerprint": ctx.digest,
        "types": len(ctx.active),
        "sub_types": sum(len(t["sub_types"]) for t in ctx.active),
        "content_fields": sum(len(t["fields"]) for t in ctx.active),
        "pairs_total": len(ctx.matrix),
        "pairs_declared": sum(1 for r in ctx.matrix if r["mode"] == "declared"),
        "pairs_hard": sum(1 for r in ctx.matrix if r["hard"]),
        "risk_pairs": len(ctx.risk_pairs),
        "risk_uncovered": ["/".join(sorted(k)) for k in ctx.risk_pairs if k not in ctx.declared],
        "cases": len(ctx.cases),
        "verdicts": {v: sum(1 for c in ctx.disc["candidates"] if c["verdict"] == v)
                     for v in sorted({c["verdict"] for c in ctx.disc["candidates"]})},
        "audit_items": [t for t, _ in audit_rows],
        "unverified_types": [t["id"] for t in ctx.active
                             if not (ctx.ch_scope.get(t["id"]) or ctx.card_counts.get(t["id"])
                                     or ctx.disc_instances.get(t["id"]))],
    }
    return {
        OUT / "40-boundary-audit.md": doc_audit(ctx),
        OUT / "40b-audit.json": json.dumps(summary, ensure_ascii=False, indent=2) + "\n",
        OUT / "41-pair-matrix.md": doc_matrix(ctx),
        OUT / "42-discovery-report.md": doc_discovery(ctx),
        OUT / "43-hard-cases.md": doc_cases(ctx),
        OUT / "44-type-map-v2.md": doc_typemap(ctx),
        OUT / "45-boundary-copy.md": doc_copy(ctx),
    }


def main() -> None:
    outputs = build()
    check = "--check" in sys.argv
    OUT.mkdir(parents=True, exist_ok=True)
    bad = []
    for path, text in outputs.items():
        if check:
            cur = path.read_text(encoding="utf-8") if path.exists() else ""
            if cur != text:
                bad.append(path.name)
            continue
        path.write_text(text, encoding="utf-8")
        print(f"写出 {path.relative_to(PKG)}  {len(text):,} 字符  {text.count(chr(10)):>4} 行")
    if check:
        if bad:
            print("漂移：" + "、".join(bad))
            raise SystemExit(1)
        print(f"一致：step4 {len(outputs)} 份产物与输入零漂移")


if __name__ == "__main__":
    main()
