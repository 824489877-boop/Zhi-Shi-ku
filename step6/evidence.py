#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""证据层生成器：证据表 9 列 + 判读三件套。

输入（都可手改，且是唯一可手改的地方）：
    step6/inputs/evidence.json   证据行：卡、字段、定位、逐字引文、claim_scope
    step6/inputs/reviews.json    判读：证据级 stance、陈述级 outcome、组合支持
                                 每条判读必须带 `claim`（被审那一刻的字段值原文）；
                                 快照不对就失效——判读钉在句子上，不钉在字段上

输出（生成物，不手改）：
    step6/build/evidence/<类型>/<slug>.md    每卡一份 9 列证据表
    step6/build/evidence/_review.yml         证据行级判读
    step6/build/evidence/_claim_reviews.jsonl 陈述句级判读
    step6/build/evidence/_support_bundles.yml 组合支持
    step6/build/evidence/_claim_history.jsonl 失效判读归档
    step6/build/60-evidence-contract.md      可复制：第 13 章
    step6/build/61-evidence-report.md        本批证据与判读的账

用法：
    python step6/evidence.py --emit      # 首次：按卡片自动选句，生成 evidence.json 候选
    python step6/evidence.py             # 生成全部产物
    python step6/evidence.py --check     # 与磁盘比对，有漂移返回 1
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PKG = ROOT.parent
sys.path.insert(0, str(ROOT))

from span import Source, norm                      # noqa: E402
import yamlite                                     # noqa: E402
from derive import claim_id, OUTCOMES, STANCES, SUPPORT_REVIEWS   # noqa: E402

SRC = PKG / "step3" / "source" / "chapter-01.md"
SOURCES = PKG / "step3" / "source"
INPUT_EV = ROOT / "inputs" / "evidence.json"
INPUT_RV = ROOT / "inputs" / "reviews.json"
OUT = ROOT / "build"
OUT_EV = OUT / "evidence"

def strip_ref(marker: str) -> str:
    """去掉证据标记前的来源序号（S1／S2），留下定位部分。"""
    return re.sub(r"^\s*S\d+\s*", "", marker or "")


_SRC_CACHE: dict[str, Source] = {}


def source_for(doc_id: str) -> Source:
    """按卡片 doc_id 选来源章节；ch01 仍走 chapter-01.md，行为与旧版一致。

    证据的逐字校验必须与卡片所引的那一章比对：拿第一章的正文去验第三章的引文，
    要么全报「不是子串」，要么碰巧撞上一句相同的字——两种都是错的。
    """
    if doc_id not in _SRC_CACHE:
        # ch01 / chapter-01 → chapter-01.md，取末尾两位数字。
        m = re.search(r"(\d+)$", doc_id)
        if not m:
            raise FileNotFoundError(f"doc_id 里没有章号：{doc_id}")
        num = m.group(1).zfill(2)
        path = SOURCES / f"chapter-{num}.md"
        if not path.exists():
            raise FileNotFoundError(f"找不到第 {doc_id} 章的来源文件：{path}")
        _SRC_CACHE[doc_id] = Source(path)
    return _SRC_CACHE[doc_id]

RE_ROW = re.compile(r"^\|\s*`([^`]+)`\s*\|(.*)\|\s*([^|]*?)\s*\|\s*$")
RE_ANY_ROW = re.compile(r"^\|(.*)\|\s*$")


# ---------------------------------------------------------------- 输入 ------
def load_json(p: Path) -> dict:
    return json.loads(p.read_text(encoding="utf-8"))


def card_claims(card: dict, src: Source) -> list[dict]:
    """从卡片解析陈述：知识主体三列表的每一行。

    只认「## 知识主体」之下的三列表。描述、来源语境、验证状态都不是陈述：
    它们是摘要、语境与状态汇报，不承担「有值必有证据」的义务。
    """
    text = Path(card["path"]).read_text(encoding="utf-8")
    lines = text.splitlines()
    claims: list[dict] = []
    inside = False
    for ln in lines:
        if ln.startswith("## "):
            inside = ln.strip() == "## 知识主体"
            continue
        if not inside:
            continue
        m = RE_ROW.match(ln)
        if not m:
            continue
        field, value, marker = m.group(1).strip(), m.group(2).strip(), m.group(3).strip()
        if field in ("字段",) or set(field) <= {"-"}:
            continue
        value = value.strip()
        kind = "fact"
        if field in card["non_factual_fields"]:
            kind = "non_factual"
        elif field in card["bibliographic_fields"]:
            kind = "bibliographic"
        claims.append({
            "slug": card["slug"],
            "ku_id": card["ku_id"],
            "type": card["type"],
            "field": field,
            "value": value,
            "marker": marker,
            "kind": kind,
            "claim_id": claim_id(card["ku_id"], field, value),
            "has_evidence": bool(marker) and marker not in ("未核", "未载", "不适用", "—"),
        })
    return claims


def type_fields(type_id: str) -> list[str]:
    types = load_json(PKG / "catalog" / "types.json")["types"]
    t = next((x for x in types if x["id"] == type_id), None)
    return [f["id"] for f in t["fields"]] if t else []


# ---------------------------------------------------------------- 证据 ------
def build_evidence(ev_cfg: dict, cards: dict, src: Source,
                   claims_by_slug: dict | None = None) -> tuple[list[dict], list[str]]:
    """把 evidence.json 的行变成 9 列记录。定位与引文都当场校验。"""
    rows, problems = [], []
    counters: dict[str, int] = {}
    # 同字段多行时，按出现次序把陈述逐条配给证据行，供判读精确对位。
    field_use: dict[tuple[str, str], int] = {}
    for r in ev_cfg["rows"]:
        slug = r["card"]
        if slug not in cards:
            problems.append(f"未知卡片 {slug}")
            continue
        card = cards[slug]
        counters[slug] = counters.get(slug, 0) + 1
        eid = f"evd-{slug}-{counters[slug]:03d}"
        src = source_for(card["doc_id"])
        try:
            blocks = src.resolve(strip_ref(r["span"]))
        except ValueError as exc:
            problems.append(f"{slug}/{r['field']}：{exc}")
            continue
        quote = (r.get("quote") or "").strip()
        if not quote:
            problems.append(f"{slug}/{r['field']}：缺逐字引文")
            continue
        if not src.has_verbatim(quote):
            problems.append(f"{slug}/{r['field']}：引文不是来源原文的子串——{quote[:24]}…")
            continue
        fk = (slug, r["field"])
        nth = field_use.get(fk, 0)
        field_use[fk] = nth + 1
        cands = ((claims_by_slug or {}).get(slug) or [])
        same = [c for c in cands if c["field"] == r["field"]]
        claim_val = same[nth]["value"] if nth < len(same) else ""
        rows.append({
            "evidence_id": eid,
            "ku_id": card["ku_id"],
            "slug": slug,
            "field": r["field"],
            # 同字段多行（并列成员）时用于把判读钉到对应的那一条，不写进产物。
            "claim_value": claim_val,
            "source_id": card["doc_id"],
            "source_span": r["span"],
            "original_quote": quote,
            "claim_scope": r.get("scope") or "source_claim",
            "independence_group": f"book_{card['doc_id']}",
            "accessed_date": "—",
            "lines": [b.line for b in blocks],
        })
    return rows, problems


def auto_rows(ev_cfg: dict, cards: dict, src: Source) -> list[dict]:
    """首次生成候选：按 span 定位，挑与字段值重叠最高的整句。"""
    out = []
    scopes = ev_cfg.get("scopes", {})
    default = ev_cfg.get("default_scope", "source_claim")
    for card in ev_cfg["cards"]:
        src = source_for(card["doc_id"])
        for c in card_claims(card, src):
            if not c["has_evidence"]:
                continue
            blocks = src.resolve(strip_ref(c["marker"]))
            quote = src.quote_of(blocks, c["value"])
            out.append({"card": card["slug"], "field": c["field"], "span": c["marker"],
                        "quote": quote, "scope": scopes.get(c["field"], default)})
    return out


# ---------------------------------------------------------------- 判读 ------
def resolve_reviews(rv: dict, claims_by_slug: dict, ev_rows: list[dict]
                    ) -> tuple[dict, dict, dict, list[str], list[dict]]:
    """把「卡 + 字段 + 定位」的判读落到 evidence_id 与 claim_id 上。

    落之前先验快照：判读条目里的 `claim` 必须逐字等于该字段**当前**的值。
    这一步是反测②的补丁——此前判读按 (卡, 字段) 挂接、claim_id 在挂接时现算，
    改了值指纹跟着变，判读被无声搬到新陈述上，于是「改值」永远抓不住。
    现在判读钉在被审的那句话上：值一改，快照对不上，判读作废并进归档。
    """
    problems: list[str] = []
    stale: list[dict] = []
    # 同字段同 span 的多条证据（并列成员）靠 claim 快照区分；第一章无快照时
    # 退回首条命中，行为与旧版一致。
    ev_index: dict[tuple, dict] = {}
    for e in ev_rows:
        ev_index.setdefault((e["slug"], e["field"], e["source_span"]), e)
        if e.get("claim_value"):
            ev_index.setdefault((e["slug"], e["field"], e["source_span"],
                                 norm(e["claim_value"])), e)

    def find_claim(card: str, field: str, snap) -> dict | None:
        """同字段多行（如 includes_unit 的并列成员）时，按值快照认领对应那条。

        第一章每字段只有一行，退回首条即可，行为与旧版完全一致。
        第三章有 5 张卡的一字段多行，必须靠快照对位，否则后几行的判读
        会被挂到第一行、指纹当场失效。
        """
        cands = [c for c in claims_by_slug.get(card, []) if c["field"] == field]
        if not cands:
            return None
        if isinstance(snap, str) and snap.strip():
            for c in cands:
                if norm(snap) == norm(c["value"]):
                    return c
        return cands[0]

    def pin(entry: dict, claim: dict, where: str) -> bool:
        """快照校验。缺快照＝无法证明审的是哪句话；快照不符＝判读已失效。"""
        snap = entry.get("claim")
        if not isinstance(snap, str) or not snap.strip():
            problems.append(f"{where}：判读缺值快照 `claim`——无法证明审的是哪句话")
            return False
        if norm(snap) != norm(claim["value"]):
            stale.append({
                "claim_id": claim["claim_id"],
                "reviewed_claim_id": claim_id(claim["ku_id"], claim["field"], snap),
                "ku_id": claim["ku_id"],
                "field": claim["field"],
                "reviewed_claim": snap,
                "current_claim": claim["value"],
                "reason": "字段值在判读之后被改过，原判读指向的陈述已不存在",
            })
            return False
        return True

    review_by_ev: dict[str, dict] = {}
    for r in rv.get("evidence", []):
        key = (r["card"], r["field"], r["span"])
        snap = r.get("claim")
        e = ev_index.get(key + (norm(snap),)) if isinstance(snap, str) and snap.strip() else None
        if e is None:
            e = ev_index.get(key)
        if e is None:
            problems.append(f"判读指向不存在的证据：{r['card']}/{r['field']} @ {r['span']}")
            continue
        if r.get("stance") not in STANCES:
            problems.append(f"{e['evidence_id']}：stance 不是受控值 {r.get('stance')}")
            continue
        if r.get("support_review") not in SUPPORT_REVIEWS:
            problems.append(f"{e['evidence_id']}：support_review 不是受控值 {r.get('support_review')}")
            continue
        if r.get("support_review") == "confirmed" and r.get("stance") == "rejects":
            problems.append(f"{e['evidence_id']}：判读自相矛盾——stance=rejects 却 support_review=confirmed")
            continue
        claim = find_claim(r["card"], r["field"], r.get("claim"))
        if claim is None:
            problems.append(f"证据判读指向不存在的字段：{r['card']}/{r['field']}")
            continue
        if not pin(r, claim, f"{e['evidence_id']}（{r['card']}/{r['field']}）"):
            continue
        review_by_ev[e["evidence_id"]] = {
            "ku_id": e["ku_id"],
            "field": r["field"],
            "claim_ids": [claim["claim_id"]],
            "stance": r["stance"],
            "support_review": r["support_review"],
            "reviewed": bool(r.get("reviewed", True)),
            "review_method": r.get("method") or "quote_verbatim+semantic_reading",
            "note": r.get("note") or "",
        }

    claim_reviews: dict[str, dict] = {}
    for r in rv.get("claims", []):
        claim = find_claim(r["card"], r["field"], r.get("claim"))
        if claim is None:
            problems.append(f"陈述判读指向不存在的字段：{r['card']}/{r['field']}")
            continue
        if not pin(r, claim, f"陈述判读 {r['card']}/{r['field']}"):
            continue
        if r.get("outcome") not in OUTCOMES:
            problems.append(f"{claim['claim_id']}：outcome 不是受控值 {r.get('outcome')}")
            continue
        claim_reviews[claim["claim_id"]] = {
            "claim_id": claim["claim_id"],
            "ku_id": claim["ku_id"],
            "field": claim["field"],
            "claim": claim["value"],
            "outcome": r["outcome"],
            "source_reviews": r.get("source_reviews", []),
            "reason": r.get("reason") or "",
        }

    bundles: dict[str, dict] = {}
    for b in rv.get("bundles", []):
        claim = find_claim(b["card"], b["field"], b.get("claim"))
        if claim is None:
            problems.append(f"组合判读指向不存在的字段：{b['card']}/{b['field']}")
            continue
        if not pin(b, claim, f"组合判读 {b['card']}/{b['field']}"):
            continue
        members = []
        for m in b.get("members", []):
            e = ev_index.get((b["card"], b["field"], m["span"]))
            if e is None:
                problems.append(f"组合成员指向不存在的证据：{b['card']}/{b['field']} @ {m['span']}")
                continue
            members.append({"evidence": e["evidence_id"], "role": m.get("role") or ""})
        bundles[claim["claim_id"]] = {
            "ku_id": claim["ku_id"],
            "field": claim["field"],
            "members": members,
            "joint": b.get("joint"),
            "reviewed": bool(b.get("reviewed", True)),
            "review_method": b.get("method") or "multi_span_joint_reading",
            "reason": b.get("reason") or "",
        }
    return review_by_ev, claim_reviews, bundles, problems, dedup_stale(stale)


def dedup_stale(stale: list[dict]) -> list[dict]:
    """同一句话的三条判读（陈述级／证据级／组合级）一起失效，只记一笔。"""
    seen: dict[tuple, dict] = {}
    for s in stale:
        seen.setdefault((s["ku_id"], s["field"], s["reviewed_claim_id"]), s)
    return [seen[k] for k in sorted(seen)]


# ---------------------------------------------------------------- 渲染 ------
def md_cell(s: str) -> str:
    return (s or "").replace("|", "\\|").replace("\n", " ")


def render_table(card: dict, rows: list[dict]) -> str:
    head = ["evidence_id", "ku_id", "field", "source_id", "source_span",
            "original_quote", "claim_scope", "independence_group", "accessed_date"]
    parts = [f"# 证据表 · {card['title']}", "",
             f"卡片：`{card['path']}`　｜　{len(rows)} 条　｜　"
             f"定位方式：`§节名 ¶段序`（本章 OCR 无页码）", "",
             "| " + " | ".join(head) + " |",
             "|" + "|".join(["---"] * len(head)) + "|"]
    for e in rows:
        parts.append("| " + " | ".join(md_cell(str(e[h])) for h in head) + " |")
    parts.append("")
    return "\n".join(parts)


def render_contract(stats: dict) -> str:
    return f"""## 13 证据与判读（第六步，建卡之后、放行之前）

> 本章接第 3 章的卡片形态。卡片里每写一条带证据的字段，就必须有一条证据记录、一条证据判读、
> 一条陈述判读；三者齐了，`evidence_status` 才算得出来。三件套是**生成物**，不手改；
> 要改判读，改输入重跑。本章不给新类型，也不改卡片形态。

### 13.1 什么算一条陈述

| 位置 | 算不算陈述 | 理由 |
|---|---|---|
| `## 知识主体` 三列表的每一行 | **算**，一行一条 | 有字段名、有值、有证据标记，可逐条判读 |
| `## 描述` | 不算 | 是摘要，由陈述合成；它的错误从陈述里查 |
| `## 来源语境` | 不算 | 讲来源怎么说的，属于来源画像 |
| `## 关系` 表 | 不算 | 关系有自己的门禁（第 5 章），不混进陈述层 |
| `## 验证状态` | 不算 | 状态是派生的结果，写在卡片里是为了人读 |

陈述的身份是**内容指纹**，不是行号：

```
claim_id = "claim-" + sha1(ku_id + "|" + 字段 + "|" + 值去空白)[:16]
```

改一个字，`claim_id` 就变，旧判读随即对不上——「判读引用失效陈述」因此能被机械发现，
不靠人记得。这就是指纹的用处，不是装饰。

但指纹只算「值」是不够的：如果判读输入只写「卡 + 字段」，挂接时再按当前值现算指纹，
那指纹永远是拿现值跟现值比，恒真——改了值也照样通过。所以**每条判读都必须带
`claim` 字段，抄下被审那一刻的值原文**：

```json
{{"card":"neolithic","field":"time_range","claim":"约公元前 2300 年","outcome":"supported","reason":"…"}}
```

挂接时先比快照（去空白后逐字比），再算指纹。快照不符 = 判读已被改动甩开，
该条目作废、进 `_claim_history.jsonl`、`evidence.py` 非零退出。这不是防手滑，
是防「改了卡片还留着旧结论」这种最像合规的作弊。

### 13.2 证据表：每卡一份，9 列

```markdown
| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |
|---|---|---|---|---|---|---|---|---|
| evd-oldowan-001 | units/terms/oldowan | term_original | ch01 | §最早的工具 ¶2 | 与“能人”以及亚种东非直立人… | entity_identity_only | book_ch01 | — |
```

四条硬规则：

1. **`original_quote` 逐字**。校验方式是「去空白后是否为来源原文的子串」。OCR 会在汉字间插空格，
   比较时忽略空白，但**不改字**：错字仍算错。写不出逐字引文，就说明手上只有印象，这条证据不成立。
2. **`source_span` 必须能解析回行**。本章无页码，用 `§节名 ¶段序`；图注写 `图1.02 图注`；
   跨段写 `¶4–5`。解析不了就是定位失效。
3. **`source_id` 等于卡片的 `sources[].doc_id`**，`independence_group` 由来源决定（`book_<doc_id>`），
   同一本书的不同章节同组，不因分章而独立。
4. **`claim_scope` 不越级**。单源一律封顶 `source_backed`；`interpretive_claim` 不能当 `basic_fact` 用。

### 13.3 三件套

| 文件 | 粒度 | 键 | 存什么 | 谁能写 |
|---|---|---|---|---|
| `_review.yml` | 证据行级 | `evidence_id` | `claim_ids` / `stance` / `support_review` / `reviewed` / 方法 / 备注 | 生成器（源自判读输入） |
| `_claim_reviews.jsonl` | 陈述句级 | `claim_id` | `outcome` / `source_reviews` / 理由 | 生成器 |
| `_support_bundles.yml` | 组合级 | `claim_id` | 成员证据 + 各自角色 + 联合结论 | 生成器 |
| `_claim_history.jsonl` | 归档 | `claim_id` | 快照与现值不符的失效判读（生成器自动记账） | 生成器 |

`_review.yml` 的一条：

```yaml
evd-oldowan-001:
  ku_id: units/terms/oldowan
  field: term_original
  claim_ids: [claim-0123456789abcdef]
  stance: supports
  support_review: confirmed
  reviewed: true
  review_method: quote_verbatim+semantic_reading
  note: 句子含括注 Oldowan，逐字可回查。
```

`_claim_reviews.jsonl` 的一条：

```json
{{"claim_id":"claim-0123456789abcdef","ku_id":"units/terms/oldowan","field":"term_original","claim":"Oldowan","outcome":"supported","source_reviews":[{{"source_id":"ch01","verdict":"supported","reason":"§最早的工具 ¶2 括注原文"}}],"reason":"单源直接陈述"}}
```

**审阅完成 ≠ 支持成立。** `reviewed: true` 只说明有人看过；`support_review` 才说明看完的结论。
一条证据可以 `reviewed: true` 而 `support_review: pending`——那在派生里等同于「没有支持」，不是「差一道手续」。

`outcome` 五个值：`supported` / `partial` / `unsupported` / `unverifiable` / `not_a_factual_claim`。
`partial` 必须写明支持了哪一部分、缺哪一部分；只写 `partial` 不写缺口的，等于没判。

### 13.4 组合支持：一条陈述由多段原文合起来才成立

用 `_support_bundles.yml`。判据是「把成员拆开，任何单独一条都不足以支撑整句」。

| 约束 | 为什么 |
|---|---|
| 成员各自只确认自己的局部（`role` 写清是哪一部分） | 局部支持不冒签整句 |
| `joint` 单独判，不由成员自动合成 | 三段都对，合起来仍可能说过头 |
| 缺一个成员或该成员未确认，组合不生效 | 组合不是投票，是合证 |
| 组合数量不证明来源独立 | 同一本书拆成三段，仍是一个来源 |

### 13.5 状态派生的规则（算法与回写见第 14 章）

| 条件 | 陈述状态 |
|---|---|
| 无证据行（字段标 `未核`／`未载`，或未登记证据） | `unverified` |
| 有证据但支持关系未确认（`pending` / `rejected`） | `unverified` |
| 判读为 `unsupported` / `unverifiable` | `unverified` |
| 判读为 `partial`，缺口未补 | `unverified` |
| 判读为 `supported`，证据已确认，同一独立性分组 | `source_backed` |
| 判读为 `supported`，≥2 个独立分组支持，无未决冲突 | `partially_verified` |
| 人工完整核实 | `externally_verified`（**脚本永不赋值，也不自动降级**） |

- **字段状态** = 该字段各陈述取最低；**整卡状态** = 各字段取最低。
- **非事实陈述不参与**：边界判定（`boundary_note`／`instance_boundary`）、译名说明、书目字段，
  判为 `not_a_factual_claim`，不进最低值计算。它们不是关于世界的断言，算进来会把整卡永远压到 `unverified`。
- **`confidence` 走另一条线**：有缺口（空字段、`未核` 值、未决判读）→ `low`；
  全部有支持但仍单源 → `medium`；全部独立印证且无冲突 → `high`。
  状态管「有没有证据」，`confidence` 管「有没有缺口」，两件事不合并。
- 派生结果先报告，`--fix` 才回写。差异不为 0 时不许说「状态已同步」。

### 13.6 机械门禁

| 门 | 查什么 |
|---|---|
| E1 | `evidence_id` 唯一且形如 `evd-<slug>-NNN` |
| E2 | `source_id` 等于卡片 `sources[].doc_id` |
| E3 | `source_span` 能解析到具体行（节名、段序、图号存在） |
| E4 | `original_quote` 是来源原文子串（去空白比较） |
| E5 | `claim_scope` / `independence_group` 属于受控表 |
| E6 | 每条证据都有判读条目；每条判读都指向存在的证据 |
| E7 | 每条事实陈述都有 `outcome`；`outcome` 受控 |
| E8 | `claim_id` 与卡内文本一致（改字即失效） |
| E9 | 组合成员存在、各自 `confirmed`、`joint` 与成员不矛盾 |
| E10 | 标 `未核` 的字段没有证据行；有证据行的字段不写 `未核` |
| E11 | `stance` 与 `support_review` 不自相矛盾（`rejects` 不能 `confirmed`） |
| E12 | `_claim_reviews` 里没有孤儿判读（每条判读都能在卡内找到对应陈述） |
| E13 | 每条判读都带 `claim` 值快照，且快照与卡内现值一致（去空白比较）；不符即判读失效 |

### 13.7 出错时

| 现象 | 原因 | 处理 |
|---|---|---|
| 判读引用失效陈述 | 改了卡片正文或值，`claim_id` 变了 | 重审该陈述，更新判读输入的 `claim` 快照与结论；旧条目进 `_claim_history.jsonl` |
| 判读缺 `claim` 快照 | 按旧格式写的判读输入 | 补快照：`python step6/backfill_claim_snapshot.py --write`，再逐条确认没有借机「洗白」 |
| 判读引用不存在的证据 | `evidence_id` 变了或证据行被删 | 更新判读；先确认是删对了还是删错了 |
| 引文与来源不符 | 引文被改写，或来源快照换过 | 以来源为准重摘；不许「润色」引文 |
| 组合成员未确认 | 成员证据的 `support_review` 还是 `pending` | 先判成员，再判组合；不要直接给 `joint` |
| 状态差异不为 0 | 卡片上的值是手填的，与派生不一致 | 看报告里的理由列，先判是卡片错还是判读错，再 `--fix` |
| `未核` 却有证据行 | 补了证据忘了改值 | 改值，或删掉那条证据 |

### 13.8 交稿前四问

1. 这条陈述的引文，是逐字抄的，还是照着印象写的？
2. 这条证据的 `support_review`，是判出来的 `confirmed`，还是「看过了」就算？
3. 这条组合，拆开任何一个成员还成立吗？成立就说明它不该是组合。
4. 卡片上的 `evidence_status`，是算出来写上去的，还是手填的？

四问有一问答不上，就不要交。

> 本批语料：{stats['cards']} 张卡、{stats['claims']} 条陈述、{stats['evidence']} 条证据、
> {stats['bundles']} 组组合。逐卡账见 `61-evidence-report.md`；状态怎么算、差异怎么判，见第 14 章。
"""


def render_report(cards: list[dict], claims_by_slug: dict, ev_rows: list[dict],
                  review_by_ev: dict, claim_reviews: dict, bundles: dict,
                  stale: list[dict]) -> str:
    parts = ["# 证据与判读的账（第六步）", "",
             "每张卡：陈述数、证据数、判读覆盖、组合数。判读缺口在这里先暴露，",
             "不必等到 `status.py` 报 `unverified` 再回头找。", ""]
    parts.append("| 卡 | 类型 | 陈述 | 有证据 | 无证据 | 已判读 | 组合 | 证据未确认 |")
    parts.append("|---|---|---|---|---|---|---|---|")
    for card in cards:
        cl = claims_by_slug[card["slug"]]
        ev = [e for e in ev_rows if e["slug"] == card["slug"]]
        with_ev = [c for c in cl if any(e["field"] == c["field"] for e in ev)]
        judged = [c for c in cl if c["claim_id"] in claim_reviews]
        nb = [b for k, b in bundles.items() if b["ku_id"] == card["ku_id"]]
        unconfirmed = [e for e in ev if review_by_ev.get(e["evidence_id"], {}).get("support_review") != "confirmed"]
        parts.append(f"| `{card['slug']}` | {card['type']} | {len(cl)} | {len(with_ev)} | "
                     f"{len(cl) - len(with_ev)} | {len(judged)} | {len(nb)} | {len(unconfirmed)} |")
    parts.append("")

    parts.append("## 判读结论分布")
    parts.append("")
    dist: dict[str, int] = {}
    for r in claim_reviews.values():
        dist[r["outcome"]] = dist.get(r["outcome"], 0) + 1
    parts.append("| outcome | 条数 |")
    parts.append("|---|---|")
    for k in ["supported", "partial", "unsupported", "unverifiable", "not_a_factual_claim"]:
        if dist.get(k):
            parts.append(f"| `{k}` | {dist[k]} |")
    parts.append("")

    parts.append("## 组合支持")
    parts.append("")
    if bundles:
        parts.append("| 陈述 | 字段 | 成员 | joint | 理由 |")
        parts.append("|---|---|---|---|---|")
        for cid, b in bundles.items():
            parts.append(f"| `{cid}` | {b['field']} | {len(b['members'])} | {b['joint']} | {md_cell(b['reason'])} |")
    else:
        parts.append("本批无组合判读。")
    parts.append("")

    parts.append("## 失效判读")
    parts.append("")
    if stale:
        parts.append("下列判读的值快照与卡内现值不符，已作废并归档到 "
                     "`_claim_history.jsonl`。**先重审这些陈述，再重跑**；"
                     "不要为了让门禁变绿而把快照改成新值——那是把审查记录改写成背书。")
        parts.append("")
        parts.append("| 卡 | 字段 | 判读时的值 | 现在的值 | 旧指纹 | 现指纹 |")
        parts.append("|---|---|---|---|---|---|")
        for s in stale:
            parts.append(f"| `{s['ku_id']}` | `{s['field']}` | {md_cell(s['reviewed_claim'][:40])} | "
                         f"{md_cell(s['current_claim'][:40])} | `{s['reviewed_claim_id']}` | "
                         f"`{s['claim_id']}` |")
    else:
        parts.append(f"无。{len(claim_reviews)} 条陈述判读、{len(review_by_ev)} 条证据判读的值快照"
                     f"与卡内现值逐条一致。")
    parts.append("")
    return "\n".join(parts)


def render_history(stale: list[dict]) -> str:
    """失效判读归档：生成物，按 (卡, 字段, 旧指纹) 排序，逐条一行。

    归档不是垃圾桶，是证据：它记着「这句话曾经被这样判过」。
    重审后快照更新，这里就空了——空才是常态。
    """
    lines = ["// 失效判读归档（生成物：判读快照与卡内现值不符时自动记账）"]
    for s in stale:
        lines.append(json.dumps(s, ensure_ascii=False))
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------- 主流程 ----
def compute(strict: bool = True) -> dict:
    """一次算清，供 build() 与 status.py 共用。

    两处共用同一份结构，避免「报告按一套算、回写按另一套算」。
    """
    ev_cfg = load_json(INPUT_EV)
    rv = load_json(INPUT_RV)
    src = Source(SRC)

    cards = {c["slug"]: c for c in ev_cfg["cards"]}
    claims_by_slug = {slug: card_claims(c, source_for(c["doc_id"]))
                      for slug, c in cards.items()}
    ev_rows, problems = build_evidence(ev_cfg, cards, src, claims_by_slug)
    review_by_ev, claim_reviews, bundles, rproblems, stale = resolve_reviews(
        rv, claims_by_slug, ev_rows)
    problems += rproblems
    for s in stale:
        problems.append(
            f"判读失效：{s['ku_id']}/{s['field']} 的值已由「{s['reviewed_claim']}」"
            f"改为「{s['current_claim']}」，原判读（{s['reviewed_claim_id']}）不适用；"
            f"重审后改 step6/inputs/reviews.json 的 claim 快照与结论")
    if problems and strict:
        for p in problems:
            print(f"  ! {p}")
        raise SystemExit("输入有问题，未生成任何产物。")
    return {"cards": cards, "claims_by_slug": claims_by_slug, "ev_rows": ev_rows,
            "review_by_ev": review_by_ev, "claim_reviews": claim_reviews, "bundles": bundles,
            "stale": stale, "problems": problems}


def build(ctx: dict | None = None) -> dict[Path, str]:
    ctx = ctx or compute()
    cards = ctx["cards"]
    claims_by_slug = ctx["claims_by_slug"]
    ev_rows = ctx["ev_rows"]
    review_by_ev = ctx["review_by_ev"]
    claim_reviews = ctx["claim_reviews"]
    bundles = ctx["bundles"]

    out: dict[Path, str] = {}
    for slug, card in cards.items():
        rows = [e for e in ev_rows if e["slug"] == slug]
        rel = card["ku_id"].replace("units/", "evidence/") + ".md"
        out[OUT / rel] = render_table(card, rows)

    out[OUT_EV / "_review.yml"] = ("# 证据行级判读（生成物：改 step6/inputs/reviews.json 后重跑）\n"
                                   + yamlite.dumps(review_by_ev))
    out[OUT_EV / "_support_bundles.yml"] = ("# 组合支持（生成物：改 step6/inputs/reviews.json 后重跑）\n"
                                            + yamlite.dumps(bundles))
    lines = ["// 陈述句级判读（JSONL，一行一条；生成物）"]
    for cid in sorted(claim_reviews):
        lines.append(json.dumps(claim_reviews[cid], ensure_ascii=False))
    out[OUT_EV / "_claim_reviews.jsonl"] = "\n".join(lines) + "\n"
    out[OUT_EV / "_claim_history.jsonl"] = render_history(ctx["stale"])
    stats = {"cards": len(cards), "claims": sum(len(v) for v in claims_by_slug.values()),
             "evidence": len(ev_rows), "bundles": len(bundles)}
    out[OUT / "60-evidence-contract.md"] = render_contract(stats)
    out[OUT / "61-evidence-report.md"] = render_report(
        [cards[s] for s in cards], claims_by_slug, ev_rows, review_by_ev, claim_reviews,
        bundles, ctx["stale"])
    return out


def write(out: dict[Path, str]) -> None:
    for p, text in out.items():
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8", newline="\n")
    print(f"已生成 {len(out)} 个文件")


def check(out: dict[Path, str]) -> int:
    drift = []
    for p, text in out.items():
        if not p.exists():
            drift.append(f"缺文件：{p.relative_to(PKG)}")
        elif p.read_text(encoding="utf-8") != text:
            drift.append(f"内容不符：{p.relative_to(PKG)}")
    if drift:
        for d in drift:
            print(f"  ! {d}")
        print(f"共 {len(drift)} 处漂移；重跑 python step6/evidence.py")
        return 1
    print(f"{len(out)} 个文件与输入一致")
    return 0


def emit() -> None:
    ev_cfg = load_json(INPUT_EV)
    src = Source(SRC)
    cards = {c["slug"]: c for c in ev_cfg["cards"]}
    ev_cfg["rows"] = auto_rows(ev_cfg, cards, src)
    INPUT_EV.write_text(json.dumps(ev_cfg, ensure_ascii=False, indent=2) + "\n",
                        encoding="utf-8", newline="\n")
    print(f"已写入候选证据行 {len(ev_cfg['rows'])} 条 → {INPUT_EV.relative_to(PKG)}")
    print("候选引文是机械选句，须逐条复核后再当判据用。")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--emit", action="store_true")
    a = ap.parse_args()
    if a.emit:
        emit()
        return 0

    ctx = compute(strict=False)          # 先不崩：失效条目要落盘归档，不能一报了之
    if ctx["stale"]:
        OUT_EV.mkdir(parents=True, exist_ok=True)
        (OUT_EV / "_claim_history.jsonl").write_text(render_history(ctx["stale"]),
                                                     encoding="utf-8", newline="\n")
        print(f"  已归档 {len(ctx['stale'])} 条失效判读 → "
              f"{(OUT_EV / '_claim_history.jsonl').relative_to(PKG)}")
    if ctx["problems"]:
        for p in ctx["problems"]:
            print(f"  ! {p}")
        print("输入有问题，未生成任何产物。改完 step6/inputs/ 再重跑。")
        return 1

    out = build(ctx)
    if a.check:
        return check(out)
    write(out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
