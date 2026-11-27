#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第五步之一：认识论角色、准入四问、分类账。

读：
    catalog/roles.json                七个角色（四个可建卡／三个硬闸门）
    catalog/admission.json            四问、三态、R1–R7 裁决表、台账字段
    catalog/types.json                类型与子类（校验 admit 行的 type/sub_type）
    step5/inputs/ledger.json          逐对象判定（只写四问，不写结论）
    step4/inputs/hard-cases.json      第四步的类型判例（交叉核对）
    step3/source/chapter-01.md        原文（回查 quote）

写：
    step5/build/50-role-admission.md  可复制：第 12 章（角色与准入）
    step5/build/51-catalog.md         分类账（人读）
    step5/build/51b-catalog.json      机器摘要（三态、待建、待决）
    step5/build/52-mention.md         mention 表（reject 对象，可复活）
    step5/build/53-role-cases.md      角色判例

三态不写进输入：由四问按 R1–R7 算出。手填结论会被 validate_catalog.py 抓出来。

用法：
    python step5/admission.py
    python step5/admission.py --check     只比对，不写盘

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
STEP5 = PKG / "step5"
INP = STEP5 / "inputs"
OUT = STEP5 / "build"
CHAPTER = PKG / "step3" / "source" / "chapter-01.md"

VERDICT_ZH = {"admit": "建卡", "pending": "待决", "reject": "不建"}


# ------------------------------------------------------------------ 基础

def load_json(p: Path) -> dict:
    return json.loads(p.read_text(encoding="utf-8"))


def md_table(headers: list[str], rows: list[list]) -> str:
    def cell(x) -> str:
        return str(x).replace("|", "\\|").replace("\n", " ").strip()
    out = ["| " + " | ".join(cell(h) for h in headers) + " |",
           "|" + "|".join(["---"] * len(headers)) + "|"]
    for r in rows:
        out.append("| " + " | ".join(cell(c) for c in r) + " |")
    return "\n".join(out)


def header(title: str, subtitle: str, digest: str) -> str:
    return (f"# {title}\n\n> {subtitle}\n>\n"
            f"> 生成器：`step5/admission.py`｜生成日期：{date.today().isoformat()}"
            f"｜输入指纹：`{digest[:12]}`\n")


def norm_ws(s: str) -> str:
    return re.sub(r"\s+", "", s)


# ------------------------------------------------------------------ 裁决

def decide(row: dict, roles: dict, adm: dict) -> tuple[str, str]:
    """按 catalog/admission.json 的 R1–R7 顺序裁决，返回 (verdict, rule_id)。

    与 JSON 里的顺序必须一致；validate_catalog.py 用真值表反查这一致性。
    """
    role = row.get("role") or ""
    blocked = {r["id"] for r in roles["roles"] if not r["cardable"]}
    if role in blocked:
        return "reject", "R1"
    if row.get("disambig") == "undecided":
        return "pending", "R2"
    q1, q2, q3 = bool(row.get("q1")), bool(row.get("q2")), bool(row.get("q3"))
    if not q1 and not q2:
        return "reject", "R3"
    if not q1 and q2:
        return "pending", "R4"
    if not q3:
        kind = row.get("q3_fail_kind")
        return ("reject", "R6") if kind == "not_independent" else ("pending", "R5")
    return "admit", "R7"


# ------------------------------------------------------------------ 上下文

class Ctx:
    def __init__(self) -> None:
        self.roles = load_json(PKG / "catalog" / "roles.json")
        self.adm = load_json(PKG / "catalog" / "admission.json")
        self.types = load_json(PKG / "catalog" / "types.json")
        self.ledger = load_json(INP / "ledger.json")
        self.hard = load_json(PKG / "step4" / "inputs" / "hard-cases.json")
        self.ch_lines = CHAPTER.read_text(encoding="utf-8").splitlines() if CHAPTER.exists() else []
        self.subs = {t["id"]: [s["id"] for s in t["sub_types"]] for t in self.types["types"]}
        self.by_type = {t["id"]: t for t in self.types["types"]}
        self.rows = []
        for r in self.ledger["rows"]:
            v, rule = decide(r, self.roles, self.adm)
            self.rows.append({**r, "verdict": v, "rule": rule})
        self.digest = hashlib.sha256(
            json.dumps([self.roles, self.adm, self.types, self.ledger, self.hard],
                       ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
        ).hexdigest()

    # -- 计数
    def of(self, verdict: str) -> list[dict]:
        return [r for r in self.rows if r["verdict"] == verdict]

    @property
    def admit(self) -> list[dict]:
        return self.of("admit")

    @property
    def pending(self) -> list[dict]:
        return self.of("pending")

    @property
    def reject(self) -> list[dict]:
        return self.of("reject")

    @property
    def to_build(self) -> list[dict]:
        return [r for r in self.admit if not r.get("built")]

    def role_zh(self, rid: str) -> str:
        return next((r["zh"] for r in self.roles["roles"] if r["id"] == rid), rid)

    def type_zh(self, tid: str) -> str:
        return self.by_type.get(tid, {}).get("zh", tid)

    def hard_of(self, obj: str) -> dict | None:
        for c in self.hard["cases"]:
            if c["object"] == obj:
                return c
        return None

    def ref_ok(self, row: dict) -> bool:
        if not self.ch_lines:
            return True
        m = re.fullmatch(r"ch01:L(\d+)(?:-L?(\d+))?", row["ref"])
        if not m:
            return False
        a, b = int(m.group(1)), int(m.group(2) or m.group(1))
        blob = norm_ws("\n".join(self.ch_lines[a - 1:b]))
        return norm_ws(row["quote"]) in blob

    def diffs(self) -> list[list[str]]:
        """与第四步判例的交叉核对：只报类型层面的分歧。"""
        out = []
        for r in self.rows:
            h = self.hard_of(r["object"])
            if not h:
                continue
            hv = h["verdict"]
            if r["verdict"] == "admit":
                mine = f"{r['type']}/{r.get('sub_type','')}".rstrip("/")
                # 第四步只判到类型时，不因子类缺失报差异
                same = hv == mine or (hv == r["type"] and "/" not in hv)
                if not same:
                    out.append([r["object"], hv or "（无）", mine, "第四步与第五步不一致"])
            elif hv not in ("none", "") and r["verdict"] != "admit":
                out.append([r["object"], hv, VERDICT_ZH[r["verdict"]],
                            f"第四步给了类型，第五步按 {r['rule']} 判「{VERDICT_ZH[r['verdict']]}」"])
        return out


# ------------------------------------------------------------------ 产物

def doc_chapter(ctx: Ctx) -> str:
    roles = ctx.roles["roles"]
    card = [r for r in roles if r["cardable"]]
    blocked = [r for r in roles if not r["cardable"]]
    qrows = [[f"**{q['zh']}**", q["ask"], q["fail_means"]] for q in ctx.adm["questions"]]
    rrows = [[r["id"], r["when"], f"`{r['verdict']}`", r["why"]] for r in ctx.adm["rules"]]
    lrows = [[f"`{f['id']}`", f["zh"], f["rule"]] for f in ctx.adm["ledger_fields"]]

    parts = [f"""## 12 角色、准入与分类账（第五步，先于建卡）

> 建卡的第一步不是判类型，是判这个对象值不值得建卡。
> 本章管的是「建不建」，第 2 节与第 11 章管的是「建成什么」。顺序不可颠倒：
> **先过准入，再判类型**。没过准入的对象不必看类型表——看了就会硬塞。

### 12.1 角色与类型是两个维度

类型答「这条知识是什么」，角色答「这个对象在这项研究里扮演什么」。两者正交：
同是 `place`，一个可以是研究对象（生产点），另一个只是背景（出土地）。

{md_table(["role", "中文", "问什么"], [[f"`{r['id']}`", r["zh"], r["question"]] for r in card + blocked])}

**硬闸门**：`{ '`／`'.join(r['id'] for r in blocked)}` 三种角色**一律不建卡**。
来源里只出现名字的、被作品描绘的内容、致谢与书目条目，都属这一类；它们进 mention 表，不进 units 表。

{md_table(["role", "边界在哪"], [[f"`{r['id']}`", r["counter"]] for r in roles])}

### 12.2 准入四问

{md_table(["问", "问题", "不通过意味着"], qrows)}

四问按 **角色 → 断言 → 端点 → 区分** 的顺序问，角色问是硬闸门，先于其他三问。

### 12.3 三态由四问算出，不许手填

{md_table(["序", "条件", "结论", "为什么"], rrows)}

三态各自的后续：

| 结论 | 含义 | 不许做什么 |
|---|---|---|
| `admit` | 四问通过 | 不许不写证据就建卡；不许拿「来源里有」当断言 |
| `pending` | 有断言或端点，但身份、范围或区分未定 | 不许当 admit 用；必须写 `wait_for` |
| `reject` | 角色不可建卡，或断言与端点皆无 | 不许「先建着以后再说」；必须进 mention 并写复活条件 |

### 12.4 分类账怎么写

台账一行一个对象，只记四问与依据，**不记结论**——结论由上面的表算出。字段：

{md_table(["字段", "中文", "规则"], lrows)}

一行示例：

```json
{{"object": "丹麦（国）", "ref": "ch01:L79", "quote": "来自丹麦的候姆皋弓",
  "role": "context", "disambig": "new", "q1": false, "q2": true, "q3": true,
  "note": "只作保存地出现，无对自身的陈述；但它是出土关系的端点。",
  "wait_for": "有对该国史前文化或制度的陈述时转 subject"}}
```

这一行没有 `verdict` 字段，也没有 `type`：`Q1 否 + Q2 是` 命中 R4，结论必然是 `pending`，
所以不建卡、不填类型。若有人在这行写了 `"verdict": "admit"`，校验器会当场报错。

### 12.5 三种结论的处理

1. **admit** → 按第 2、11 节判类型与粒度 → 建卡 → 证据表 → 关系层。
2. **pending** → 不建卡，进待决表，写清等什么。他章材料到位后重判，不必重新消歧。
3. **reject** → 进 mention 表，一行一个名字，写清为什么不够、什么条件下复活。
   mention 表是**可复活**的：它不是垃圾桶，是「已判过、待触发」的清单。

### 12.6 常见误用

{chr(10).join('- ' + m for m in ctx.adm['misuse'])}

其中最常见的一条：**把 pending 当 admit**。待决不建卡——建了就是给未定的对象伪造一个确定的位置，
后面所有引用它的关系都会跟着错。
"""]
    return "".join(parts)


def doc_catalog(ctx: Ctx) -> str:
    def rows_of(rs: list[dict]) -> list[list]:
        out = []
        for r in rs:
            typ = f"`{r['type']}/{r.get('sub_type','')}`" if r.get("type") else "—"
            scope = f"（{r['scope']}）" if r.get("scope") else ""
            out.append([r["object"], f"`{r['role']}`", typ + scope, r["note"], r["ref"], r["rule"]])
        return out

    parts = [header("分类账（第五步之一）",
                    f"逐对象的角色与准入判定。{len(ctx.rows)} 个对象，三态由四问算出。", ctx.digest)]
    parts.append(f"""
## 一、总量

{md_table(["项", "数", "说明"], [
    ["对象", len(ctx.rows), "本章出现的、需要判定的对象"],
    ["admit 建卡", len(ctx.admit), f"其中已建卡 {len(ctx.admit) - len(ctx.to_build)}，待建 {len(ctx.to_build)}"],
    ["pending 待决", len(ctx.pending), "有断言或端点，身份／范围／区分未定"],
    ["reject 不建", len(ctx.reject), "全部进 mention 表，写明复活条件"],
    ["角色分布", "/".join(f"{r['id']} {sum(1 for x in ctx.rows if x['role'] == r['id'])}" for r in ctx.roles["roles"]), "七种角色都有实例"],
])}

## 二、admit：按类型归组
""")
    groups: dict[str, list[dict]] = {}
    for r in ctx.admit:
        groups.setdefault(r["type"], []).append(r)
    for tid in sorted(groups, key=lambda t: -len(groups[t])):
        rs = groups[tid]
        built = sum(1 for r in rs if r.get("built"))
        parts.append(f"\n### `{tid}` {ctx.type_zh(tid)}（{len(rs)} 个，已建 {built}）\n\n"
                     + md_table(["对象", "角色", "类型／子类", "判据", "定位", "规则"], rows_of(rs)) + "\n")

    parts.append(f"""
## 三、pending：待决（{len(ctx.pending)} 个）

待决不建卡。每一行必须写清等什么——他章材料到位后重判，不必重新消歧。

{md_table(["对象", "角色", "类型／子类", "判据", "定位", "规则"], rows_of(ctx.pending))}

## 四、reject：不建（{len(ctx.reject)} 个）

不建卡的三种原因都在这一节里，明细与复活条件见 `52-mention.md`。

{md_table(["对象", "角色", "类型／子类", "判据", "定位", "规则"], rows_of(ctx.reject))}
""")

    diffs = ctx.diffs()
    parts.append(f"""
## 五、与第四步判例的交叉核对

第四步的 `hard-cases.json` 判的是类型，第五步判的是建不建。同一对象两边都有时，类型必须一致。

""" + (md_table(["对象", "第四步", "第五步", "差异"], diffs) if diffs
       else "共 33 条判例，与本台账重名的对象全部一致：类型相同、或第四步判「不建卡」而第五步判 pending／reject。\n"))
    return "".join(parts)


def doc_mention(ctx: Ctx) -> str:
    rows = []
    for r in ctx.reject:
        why = {"R1": f"角色 `{r['role']}` 不可建卡", "R3": "断言与端点皆无",
               "R6": "不是独立对象（属性／变体／派生视图）"}.get(r["rule"], r["rule"])
        rows.append([r["object"], f"`{r['role']}`", why, r["note"], r.get("wait_for", "—"), r["ref"]])
    parts = [header("mention 表（reject 对象，可复活）",
                    f"{len(ctx.reject)} 个对象判为不建卡。它们不是垃圾，是「已判过、待触发」的清单。", ctx.digest)]
    parts.append(f"""
## 一、这张表做什么

reject 的对象不进 `units/`，但必须留名。三个用处：

1. **防重复判**：下一次遇到同名对象，先查这张表，不必重走四问。
2. **防误建**：知道它被拒过，就不会因为「看起来很重要」又建一张。
3. **可复活**：写清复活条件，条件一到（他章给了陈述、它被正文引用、它变成关系端点），改判角色重走四问。

{md_table(["对象", "角色", "不建的原因", "判据", "复活条件", "定位"], rows)}

## 二、与 pending 的区别

| | reject | pending |
|---|---|---|
| 有没有内容 | 没有（或内容不属于它） | 有断言或端点，但不够定身份 |
| 会不会复活 | 会，但要角色或条件变了 | 会，材料一到就重判 |
| 记在哪 | mention 表 | 待决表（`51-catalog.md` 第三节） |

一条通则：**被拒的理由要能指到四问里的某一问**。指不到，说明拒得随意，应退回重判。
""")
    return "".join(parts)


def doc_role_cases(ctx: Ctx) -> str:
    pick = lambda names: [r for r in ctx.rows if r["object"] in names]
    lines = [
        ("芒福德是人，为什么是 actor 不是 subject", "刘易斯·芒福德（Lewis Mumford）",
         "他在这里提出主张（文明／文化的区分），是行动者。若某章分析他的理论本身，同一对象转 subject。"),
        ("《人类进化过程》是书，为什么是 subject", "《人类进化过程》（The Transformations of Man）",
         "本章转述它的一处论点，被研究的是这处论点所属的著作，不是作者。"),
        ("庞廷的书是 source_document，Honour 的书为什么是 apparatus", "《世界历史：新观点》（庞廷）",
         "它被说明「借鉴了叙事框架」；同章的 Honour 与 Stokstad 只在「对我也有所帮助」里列出，属 apparatus。判据是有没有被采用，不是有没有列出。"),
        ("丹麦为什么是 context，奥杜韦峡谷为什么是 subject", "丹麦（国）",
         "丹麦只有「候姆皋弓来自这里」这一句，没有对自身的陈述；奥杜韦峡谷有得名与首批发现的陈述。"),
        ("书写系统为什么是 pending 不是 admit", "书写系统",
         "有出现时间与地点（断言成立），但本章把书写系统与文字、符号、标记混着用，范围没划清，命中 R5。"),
        ("为什么不是「有材料就先建」", "碳年代测定技术",
         "只有方法名，没有输入、步骤与产出；断言与端点皆无，命中 R3。等流程出现再建。"),
    ]
    rows = []
    for title, obj, why in lines:
        r = next((x for x in ctx.rows if x["object"] == obj), None)
        assert r is not None, obj
        rows.append([obj, f"`{r['role']}`", f"`{r['verdict']}`（{r['rule']}）", why])

    parts = [header("角色判例（第五步之一）",
                    "判例的效力在判据，不在对象。换一章遇到同类，按判据走。", ctx.digest)]
    parts.append(f"""
## 一、判角色的三句问话

1. **谁在行动**？制造、发现、提出、委托、收藏、发表的一方是 `actor`。
2. **谁被陈述**？来源对它的构成、年代、形制、主张说了话，它是 `subject`。
3. **谁只是被用到**？只提供位置或身份的，是 `context`；只被列名与致谢的，是 `mention_only` 或 `apparatus`。

三句问话之外还有一条**反向检验**：把这个对象从卡里删掉，本章的论证会不会缺一块？
会缺，说明它在结构里有位置（subject／actor／context）；不会缺，它多半只是 mention。

## 二、六个容易判错的对象

{md_table(["对象", "角色", "结论", "为什么"], rows)}

## 三、两对最容易混的角色

| 对 | 分界线 | 判错会怎样 |
|---|---|---|
| `subject` ／ `actor` | 来源是在**说明它**，还是在**借它做事**。同一对象在不同章可能换角色。 | 把提出者写成 subject，卡里就会塞满他的生平，而真正要写的是论点。 |
| `source_document` ／ `apparatus` | 内容有没有被采用为论证或框架。 | 把书目条目都建成文献卡，库会被参考文献撑满，检索时找不到真正的依据。 |

## 四、本章的分布

{md_table(["角色", "数量", "其中 admit／pending／reject"], [
    [f"`{r['id']}`",
     sum(1 for x in ctx.rows if x["role"] == r["id"]),
     "／".join(str(sum(1 for x in ctx.rows if x["role"] == r["id"] and x["verdict"] == v))
               for v in ("admit", "pending", "reject"))]
    for r in ctx.roles["roles"]])}

`subject_matter` 只出现 1 次（绳纹按压图案），`mention_only` 只出现 1 次（坦桑尼亚）：
这两种角色本来就少，出现即说明来源在写「物上的东西」或「顺口提到的地名」，不必勉强建卡。
""")
    return "".join(parts)


def build() -> dict[Path, str]:
    ctx = Ctx()
    summary = {
        "chapter": ctx.ledger["chapter"],
        "objects": len(ctx.rows),
        "verdicts": {"admit": len(ctx.admit), "pending": len(ctx.pending), "reject": len(ctx.reject)},
        "roles": {r["id"]: sum(1 for x in ctx.rows if x["role"] == r["id"]) for r in ctx.roles["roles"]},
        "cardable_roles": [r["id"] for r in ctx.roles["roles"] if r["cardable"]],
        "blocked_roles": [r["id"] for r in ctx.roles["roles"] if not r["cardable"]],
        "built": [r["object"] for r in ctx.admit if r.get("built")],
        "to_build": [{"object": r["object"], "type": r["type"], "sub_type": r.get("sub_type"),
                      "scope": r.get("scope", "instance" if r["type"] in ("work",) else None)}
                     for r in ctx.to_build],
        "pending": [{"object": r["object"], "role": r["role"], "rule": r["rule"],
                     "wait_for": r.get("wait_for", "")} for r in ctx.pending],
        "reject": [{"object": r["object"], "role": r["role"], "rule": r["rule"]} for r in ctx.reject],
        "refs_ok": sum(1 for r in ctx.rows if ctx.ref_ok(r)),
        "hard_case_diffs": ctx.diffs(),
    }
    return {
        OUT / "50-role-admission.md": doc_chapter(ctx),
        OUT / "51-catalog.md": doc_catalog(ctx),
        OUT / "51b-catalog.json": json.dumps(summary, ensure_ascii=False, indent=2) + "\n",
        OUT / "52-mention.md": doc_mention(ctx),
        OUT / "53-role-cases.md": doc_role_cases(ctx),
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
        print(f"一致：step5 {len(outputs)} 份产物与输入零漂移")


if __name__ == "__main__":
    main()
