#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""状态派生与回写。

读卡片 + 三件套，算出每张卡应有的 evidence_status／confidence／source_count，
与卡上现值比对，先出报告；`--fix` 才回写 frontmatter。

    python step6/status.py            # 出报告（不写卡片）
    python step6/status.py --fix      # 回写 frontmatter 的三个派生字段
    python step6/status.py --check    # 报告与磁盘一致？

回写的边界：只改 frontmatter 的 `evidence_status`／`confidence`／`source_count`，
不动正文一个字符。正文「## 验证状态」里若写着旧状态，列为「需人工同步」，
因为那句话是人写的摘要，脚本改它就是替人下结论。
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

import evidence as EV                      # noqa: E402
from derive import card_derive, MANUAL, RANK, min_status   # noqa: E402

OUT = ROOT / "build"
OUT_REPORT = OUT / "62-status-report.md"
OUT_CONTRACT = OUT / "63-status-contract.md"
OUT_JSON = OUT / "62b-status.json"

RE_FM = re.compile(r"^---\n(.*?)\n---\n", re.S)


# ---------------------------------------------------------------- 卡片 ------
def split_card(path: Path) -> tuple[str, str]:
    text = path.read_text(encoding="utf-8")
    m = RE_FM.match(text)
    if not m:
        raise SystemExit(f"{path} 缺 frontmatter")
    return m.group(1), text[m.end():]


def fm_get(fm: str, key: str) -> str:
    m = re.search(rf"^{re.escape(key)}:\s*(.*)$", fm, re.M)
    return (m.group(1).strip().strip('"').strip("'") if m else "")


def fm_source_count(fm: str) -> int:
    """frontmatter 里 sources 的条数。

    只数缩进列表项，不引完整 YAML 解析：这里要的是「这张卡声明了几个来源」，
    不是 sources 的语义。空列表 `sources: []` 记 0。
    """
    m = re.search(r"^sources:\s*$", fm, re.M)
    if not m:
        return 0
    n = 0
    for line in fm[m.end():].splitlines():
        if not line.strip():
            continue
        if re.match(r"^\s+-\s", line):
            n += 1
        elif not line.startswith((" ", "\t")):
            break
    return n


def fm_set(fm: str, key: str, value: str) -> str:
    """改一行；不存在则插在 confidence 之后（派生块内）。"""
    line = f"{key}: {value}"
    if re.search(rf"^{re.escape(key)}:", fm, re.M):
        return re.sub(rf"^{re.escape(key)}:.*$", line, fm, count=1, flags=re.M)
    if re.search(r"^confidence:", fm, re.M):
        return re.sub(r"^(confidence:.*)$", r"\1\n" + line, fm, count=1, flags=re.M)
    return fm.rstrip("\n") + "\n" + line


def type_fields(type_id: str) -> list[dict]:
    types = json.loads((PKG / "catalog" / "types.json").read_text(encoding="utf-8"))["types"]
    t = next((x for x in types if x["id"] == type_id), None)
    return t["fields"] if t else []


# ---------------------------------------------------------------- 派生 ------
def derive_all(ctx: dict) -> list[dict]:
    rows = []
    for slug, card in ctx["cards"].items():
        claims = ctx["claims_by_slug"][slug]
        evs = [e for e in ctx["ev_rows"] if e["slug"] == slug]
        present = {c["field"] for c in claims}
        # 只有 core 字段缺失才算缺口；conditional 缺失是「本章没有这一项」，不是漏填。
        missing = [f["id"] for f in type_fields(card["type"])
                   if f["id"] not in present and f.get("level") == "core"]
        optional = [f["id"] for f in type_fields(card["type"])
                    if f["id"] not in present and f.get("level") != "core"]
        soft = [f"必填字段 `{f}` 未出现在知识主体表" for f in missing]

        d = card_derive(claims, evs, ctx["review_by_ev"], ctx["claim_reviews"],
                        ctx["bundles"], soft)
        fm, body = split_card(Path(card["path"]))
        # 没有证据行的卡（刚建、还没进第六步），evs 为空会让 source_count 派生为 0，
        # 但这张卡明明声明了来源——0 是「没查过」，不是「没来源」。取声明的条数。
        if not evs:
            d["source_count"] = fm_source_count(fm)
        cur = {"evidence_status": fm_get(fm, "evidence_status"),
               "confidence": fm_get(fm, "confidence"),
               "source_count": fm_get(fm, "source_count")}
        manual = cur["evidence_status"] == MANUAL

        diffs = []
        for k in ("evidence_status", "confidence", "source_count"):
            want = str(d["status"] if k == "evidence_status" else d[k])
            if manual and k == "evidence_status":
                continue                        # 人工核实过的不降级
            if cur[k] != want:
                diffs.append({"field": k, "have": cur[k] or "（缺）", "want": want})
        rows.append({"slug": slug, "card": card, "claims": claims, "evs": evs,
                     "derived": d, "current": cur, "diffs": diffs, "manual": manual,
                     "soft_gaps": soft, "missing": missing, "optional": optional,
                     "fm": fm, "body": body,
                     "path": Path(card["path"])})
    return rows


# ---------------------------------------------------------------- 渲染 ------
def md(s: str) -> str:
    return (s or "").replace("|", "\\|").replace("\n", " ")


def render_report(rows: list[dict], ctx_reviews: dict) -> str:
    n_diff = sum(1 for r in rows if r["diffs"])
    parts = ["# 状态派生报告（第六步）", "",
             "派生规则见 `63-status-contract.md`。本报告只报差异，不改卡片；"
             "`--fix` 才回写 frontmatter。", "",
             f"共 {len(rows)} 张卡，**{n_diff} 张与本卡现值不一致**。", ""]

    parts += ["## 一、逐卡比对", "",
              "| 卡 | 类型 | 陈述 | 事实 | 派生状态 | 卡上 | 派生 confidence | 卡上 | 源数 | 差异 |",
              "|---|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        d, c = r["derived"], r["current"]
        n = len(r["diffs"])
        parts.append(f"| `{r['slug']}` | {r['card']['type']} | {len(r['claims'])} | {d['facts']} | "
                     f"`{d['status']}` | `{c['evidence_status'] or '（缺）'}` | "
                     f"`{d['confidence']}` | `{c['confidence'] or '（缺）'}` | "
                     f"{d['source_count']} | {n if n else '—'} |")
    parts.append("")

    if n_diff:
        parts += ["## 二、差异明细", "",
                  "「卡上」是手填值，「应」是算出的值。先判是卡片错还是判读错，再决定改哪边。", "",
                  "| 卡 | 字段 | 卡上 | 应 | 依据 |", "|---|---|---|---|---|"]
        for r in rows:
            for x in r["diffs"]:
                lowest = min((s["status"] for s in r["derived"]["fields"].values() if s["eligible"]),
                             key=lambda x: RANK.get(x, 0), default="—")
                why = {"evidence_status": f"整卡取最低 = `{lowest}`；未闭合 {len(r['derived']['hard_gaps'])} 个字段",
                       "confidence": ("有缺口 " + str(len(r['derived']['hard_gaps']) + len(r['derived']['soft_gaps'])) + " 处"
                                      if r["derived"]["confidence"] == "low" else "无缺口，按独立分组数定级"),
                       "source_count": "不同 source_id 计数"}[x["field"]]
                parts.append(f"| `{r['slug']}` | `{x['field']}` | `{x['have']}` | `{x['want']}` | {md(why)} |")
        parts.append("")

    parts += ["## 三、逐条陈述的账", ""]
    for r in rows:
        d = r["derived"]
        parts += [f"### `{r['slug']}` · `{d['status']}` / `{d['confidence']}`", ""]
        parts += ["| 字段 | 值 | 证据 | 分组 | 判读 | 状态 | 理由 |",
                  "|---|---|---|---|---|---|---|"]
        for c in r["claims"]:
            st = d["fields"].get(c["field"], {})
            cr = ctx_reviews.get(c["claim_id"]) or {}
            n_ev = len([e for e in r["evs"] if e["field"] == c["field"]])
            parts.append(f"| `{c['field']}` | {md(c['value'][:44])}{'…' if len(c['value']) > 44 else ''} | "
                         f"{n_ev} | {st.get('groups', 0)} | `{cr.get('outcome', '未判')}` | "
                         f"`{st.get('status', '—')}` | {md(st.get('reason', ''))} |")
        if d["hard_gaps"]:
            parts.append("")
            parts.append(f"**未闭合字段**：{'、'.join('`' + f + '`' for f in d['hard_gaps'])}")
        if d["soft_gaps"]:
            parts.append("")
            parts.append(f"**缺必填字段**：{'；'.join(d['soft_gaps'])}")
        if r["optional"]:
            parts.append("")
            parts.append(f"**未录入的条件字段**（本章无此项，不计缺口）："
                         f"{'、'.join('`' + f + '`' for f in r['optional'])}")
        parts.append("")

    parts += ["## 四、口径说明", "",
              f"- **单源封顶**：本章三张卡的证据全部来自 `ch01` 一个独立性分组，"
              f"`partially_verified` 需要 ≥2 个独立分组，因此在本批语料里**结构上不可达**。"
              f"这不是判读不到，是只有一本书。",
              f"- **`{MANUAL}` 不自动降级**：卡上若写 `{MANUAL}`，脚本跳过该字段，只提示「人工值优先」。",
              "- **非事实陈述不参与**：边界判定、译名说明、书目字段算 `n/a`，不进最低值；"
              "否则整卡永远压到 `unverified`。",
              "- **正文不回写**：`--fix` 只改 frontmatter。正文「## 验证状态」里的旧状态另列成「需人工同步」。",
              ""]
    # 正文里写着的状态与派生不一致，就要人改。判的是「正文说了什么」，不是「刚才有没有差异」。
    def body_status(body: str) -> str:
        m = re.search(r"^##\s*验证状态\s*$(.*?)(?=^##\s|\Z)", body, re.M | re.S)
        seg = (m.group(1) if m else "").replace("`", "")
        hits = [(seg.find(k), k) for k in ("externally_verified", "partially_verified",
                                           "source_backed", "unverified") if k in seg]
        return min(hits)[1] if hits else ""     # 取正文第一次提到的那个，不按枚举顺序

    sync = []
    for r in rows:
        bs = body_status(r["body"])
        if bs and bs != r["derived"]["status"]:
            sync.append({**r, "body_status": bs})
    if sync:
        parts += ["## 五、需人工同步的正文", "",
                  "下列卡片的正文里写有状态结论，已与派生不一致。脚本不改正文，请人工核后改：", ""]
        for r in sync:
            parts.append(f"- `{r['slug']}`：正文写 `{r['body_status']}`，派生为 `{r['derived']['status']}`，"
                         f"按派生改写正文那一句")
        parts.append("")
    return "\n".join(parts)


def render_json(rows: list[dict]) -> str:
    doc = {
        "note": "状态派生的机器摘要；供下游脚本与检查器读，不手改。",
        "summary": {"cards": len(rows), "drift": sum(1 for r in rows if r["diffs"])},
        "cards": [{
            "slug": r["slug"], "type": r["card"]["type"],
            "derived": {"evidence_status": r["derived"]["status"],
                        "confidence": r["derived"]["confidence"],
                        "source_count": r["derived"]["source_count"]},
            "current": r["current"], "diffs": r["diffs"],
            "hard_gaps": r["derived"]["hard_gaps"], "soft_gaps": r["derived"]["soft_gaps"],
        } for r in rows],
    }
    return json.dumps(doc, ensure_ascii=False, indent=2) + "\n"


def render_contract(rows: list[dict]) -> str:
    drift = sum(1 for r in rows if r["diffs"])
    return f"""## 14 状态派生与回写（第六步末，放行前最后一道）

> 第 13 章定了「证据怎么写」，本章定「状态怎么算、谁有权改」。
> 一句话：**`evidence_status` 与 `confidence` 是算出来的，不是填出来的**。
> 本章不给新类型、不改卡片形态，只约束这两个值。

### 14.1 两个值，两条线

| 值 | 管什么 | 由什么算 | 取值范围 |
|---|---|---|---|
| `evidence_status` | 有没有证据、够不够独立 | 陈述级判读 + 证据判读 + 独立性分组 | `unverified` / `source_backed` / `partially_verified` / `externally_verified` |
| `confidence` | 有没有缺口 | 未闭合字段 + 未录入字段 | `low` / `medium` / `high` |
| `source_count` | 有几个来源 | 不同 `source_id` 计数；无证据行时取 frontmatter `sources` 条数 | 整数 |

**两件事不合并**。一张卡可以 `source_backed` 而 `confidence: low`——证据成立，
但还有字段没录。反过来 `unverified` + `high` 不存在：没证据就是有缺口。

### 14.2 派生顺序：陈述 → 字段 → 整卡取最低

```
每条事实陈述 → 一个状态
每个字段（该字段各陈述取最低）→ 一个状态
整卡（各字段取最低）→ evidence_status
```

取最低不是保守，是因为卡是一个整体：十句里九句有据、一句是猜的，这张卡就不能按「有据」放行。
非事实陈述（边界判定、译名说明、书目字段）标 `n/a`，**不进最低值**——它们不是关于世界的断言，
算进来会把整卡永远压死。

### 14.3 单源封顶，不是判读不到

`partially_verified` 要求 **≥2 个独立性分组**同时支持同一陈述。`independence_group` 由来源决定
（`book_<doc_id>`），同一本书的不同章节同组。所以：

| 情形 | 可到的最高状态 |
|---|---|
| 只有一个来源 | `source_backed` |
| 两个及以上独立来源，且都确认支持 | `partially_verified` |
| 人工完整核实 | `externally_verified`（**脚本永不赋值，也永不自动降级**） |

推论：只用一本书建卡时，`partially_verified` **结构上不可达**。看到全库都是 `source_backed`，
先数来源，不要以为是判读偷懒。

### 14.4 `--fix` 的边界

| 改 | 不改 |
|---|---|
| frontmatter 的 `evidence_status` / `confidence` / `source_count` | 正文任何字符 |
| 只在该字段现值 ≠ 派生值时 | `externally_verified`（人工值优先） |

正文「## 验证状态」里往往写着一句「证据状态 `source_backed`」。脚本改 frontmatter 后
这句话就过时了，但**脚本不许改它**：那句话是人写的摘要，改了就是替人下结论。
报告单列「需人工同步的正文」，人自己改。

### 14.5 差异不为 0 时怎么判

差异不是「脚本对了、卡片错了」，是**两个值不一致，必有一边错**。判的顺序：

1. **先看判读**：该字段的证据 `support_review` 是不是还 `pending`？`outcome` 是不是 `partial`？
   是的话，卡片上的 `source_backed` 就是填早了。
2. **再看证据**：是不是漏登记了一条证据行？补证据比重判便宜。
3. **最后看卡片**：证据确实齐、判读确实 `supported`，那就是手填值保守了，改卡片。
4. **都不对**：说明模型在编。回到第 13 章的 E1–E13 逐条查。

判完再 `--fix`。顺序反了就会把「漏证据」洗成「状态正确」。

### 14.6 机械门禁（接第 13 章的 E1–E13）

| 门 | 查什么 |
|---|---|
| S1 | 每张卡的 `evidence_status` 等于派生值（`externally_verified` 除外） |
| S2 | 每张卡的 `confidence` 等于派生值 |
| S3 | `source_count` 等于不同 `source_id` 数 |
| S4 | 派生状态不低于任一字段状态（取最低没有被绕过） |
| S5 | 有 `hard_gap` 的卡不得为 `source_backed` 以上 |
| S6 | 证明 `partially_verified` 的卡，必须能指出 ≥2 个不同的 `independence_group` |

### 14.7 本批实况

| 项 | 值 |
|---|---|
| 卡 | {len(rows)} |
| 当前与派生不一致 | {drift} |
| 可达最高状态 | `source_backed`（本批只有一个独立性分组） |

这个数字是**当下**的，不是历史：首轮跑出差异、判完、`--fix` 之后它才变 0。
数字不为 0 时先按 14.5 判，判完再回写；为 0 才是可以放行的状态。
过不了 S1–S3 而报告显示 0 差异，说明判读输入还没收敛，不是回写没生效。

### 14.8 交稿前四问

1. 这张卡的 `evidence_status`，是 `status.py` 算的，还是我写的？
2. 差异为 0 之前，我改的是判读还是卡片？改对了吗？
3. 我说「已核实」的时候，能指出第二个独立性分组吗？
4. `confidence: low` 的那几个缺口，是补了，还是就这么留着？

四问有一问答不上，就不要放行。
"""


# ---------------------------------------------------------------- 主流程 ----
def build() -> dict[Path, str]:
    ctx = EV.compute()
    rows = derive_all(ctx)
    return {OUT_REPORT: render_report(rows, ctx["claim_reviews"]), OUT_JSON: render_json(rows),
            OUT_CONTRACT: render_contract(rows)}, rows


def do_fix(rows: list[dict]) -> int:
    n = 0
    for r in rows:
        if not r["diffs"]:
            continue
        fm = r["fm"]
        for x in r["diffs"]:
            fm = fm_set(fm, x["field"], x["want"])
        text = f"---\n{fm}\n---\n" + r["body"]
        r["path"].write_text(text, encoding="utf-8", newline="\n")
        n += 1
        print(f"  回写 {r['slug']}：{'、'.join(x['field'] for x in r['diffs'])}")
    print(f"回写 {n} 张卡" if n else "无差异，未改动任何卡片")
    return 0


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
        print(f"共 {len(drift)} 处漂移；重跑 python step6/status.py")
        return 1
    print(f"{len(out)} 个文件与派生一致")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--fix", action="store_true")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    out, rows = build()
    if a.fix:
        rc = do_fix(rows)
        out, rows = build()          # 回写后重算，报告反映回写结果
        for p, text in out.items():
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text, encoding="utf-8", newline="\n")
        print(f"已重写 {len(out)} 个报告文件")
        return rc
    if a.check:
        return check(out)
    for p, text in out.items():
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8", newline="\n")
    n = sum(1 for r in rows if r["diffs"])
    print(f"已生成 {len(out)} 个文件；{n} 张卡与派生态不一致（未回写，用 --fix）")
    return 1 if n else 0


if __name__ == "__main__":
    raise SystemExit(main())
