#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""证据层与状态派生的机械门禁：E1–E13 + S1–S6。

    python step6/checks/validate_evidence.py            # 全量
    python step6/checks/validate_evidence.py --quiet

判定标准从 `step2/build/22-instance.schema.json` 读，不在这里另抄一份枚举。
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PKG = ROOT.parent
sys.path.insert(0, str(ROOT))

import evidence as EV          # noqa: E402
import status as ST            # noqa: E402
from derive import claim_id, OUTCOMES, STANCES, SUPPORT_REVIEWS, MANUAL, RANK   # noqa: E402

SCHEMA = PKG / "step2" / "build" / "22-instance.schema.json"
RE_EID = re.compile(r"^evd-([a-z0-9][a-z0-9-]*)-(\d{3})$")
UNKNOWN = ("未核", "未载", "不适用")


class Result:
    def __init__(self, name: str):
        self.name = name
        self.errors: list[str] = []
        self.warns: list[str] = []

    def err(self, gate: str, msg: str) -> None:
        self.errors.append(f"[{gate}] {msg}")

    def warn(self, gate: str, msg: str) -> None:
        self.warns.append(f"[{gate}] {msg}")


def check() -> tuple[Result, dict]:
    r = Result("batch")
    if not SCHEMA.exists():
        r.err("E0", f"缺 schema：{SCHEMA}；先跑 python step2/build_instances.py")
        return r, {}
    sch = json.loads(SCHEMA.read_text(encoding="utf-8"))["evidence"]
    scopes = set(sch["claim_scope"])
    grp_enum = set(sch["independence_group"])
    grp_pat = re.compile(r"^book_[a-z0-9]+$")

    # 不 strict：输入有问题时要报清单，不是崩掉
    ctx = EV.compute(strict=False)
    rows = ST.derive_all(ctx)
    for p in ctx.get("problems", []):
        r.err("E0", f"输入未通过前置校验：{p}")

    ev_rows = ctx["ev_rows"]
    seen: dict[str, int] = {}

    # ---- E1 id 唯一且合规
    for e in ev_rows:
        m = RE_EID.match(e["evidence_id"])
        if not m:
            r.err("E1", f"evidence_id 形状不合规：{e['evidence_id']}")
            continue
        if m.group(1) != e["slug"]:
            r.err("E1", f"{e['evidence_id']} 的 slug 段与卡片 {e['slug']} 不符")
        seen[e["evidence_id"]] = seen.get(e["evidence_id"], 0) + 1
    for k, n in seen.items():
        if n > 1:
            r.err("E1", f"evidence_id 重复：{k} ×{n}")

    # ---- E2 来源一致
    for e in ev_rows:
        doc = ctx["cards"][e["slug"]]["doc_id"]
        if e["source_id"] != doc:
            r.err("E2", f"{e['evidence_id']}：source_id {e['source_id']} ≠ 卡片 doc_id {doc}")

    # ---- E3 定位可解析（按证据行的 source_id 选章，不能拿第一章正文验第三章）
    for e in ev_rows:
        try:
            EV.source_for(e["source_id"]).resolve(EV.strip_ref(e["source_span"]))
        except ValueError as exc:
            r.err("E3", f"{e['evidence_id']}：{exc}")
        except FileNotFoundError as exc:
            r.err("E3", f"{e['evidence_id']}：{exc}")

    # ---- E4 引文逐字
    for e in ev_rows:
        if not EV.source_for(e["source_id"]).has_verbatim(e["original_quote"]):
            r.err("E4", f"{e['evidence_id']}：引文不是来源原文子串——{e['original_quote'][:20]}…")

    # ---- E5 受控值
    for e in ev_rows:
        if e["claim_scope"] not in scopes:
            r.err("E5", f"{e['evidence_id']}：claim_scope 不受控 {e['claim_scope']}")
        g = e["independence_group"]
        if g not in grp_enum and not grp_pat.match(g):
            r.err("E5", f"{e['evidence_id']}：independence_group 不受控 {g}")
        if g.startswith("book_") and g != f"book_{e['source_id']}":
            r.err("E5", f"{e['evidence_id']}：独立性分组 {g} 与来源 {e['source_id']} 不一致")

    # ---- E6 判读覆盖双向
    rv = ctx["review_by_ev"]
    for e in ev_rows:
        if e["evidence_id"] not in rv:
            r.err("E6", f"{e['evidence_id']}：缺 _review.yml 条目")
    ids = {e["evidence_id"] for e in ev_rows}
    for k in rv:
        if k not in ids:
            r.err("E6", f"_review.yml 指向不存在的证据：{k}")

    # ---- E7 事实陈述有判读结论
    cr = ctx["claim_reviews"]
    for slug, claims in ctx["claims_by_slug"].items():
        for c in claims:
            has_ev = any(e["field"] == c["field"] for e in ev_rows if e["slug"] == slug)
            if c["kind"] == "fact" and has_ev and c["claim_id"] not in cr:
                r.err("E7", f"{slug}/{c['field']}：事实陈述缺 outcome")
            if c["claim_id"] in cr and cr[c["claim_id"]]["outcome"] not in OUTCOMES:
                r.err("E7", f"{slug}/{c['field']}：outcome 不受控 {cr[c['claim_id']]['outcome']}")

    # ---- E8 指纹与卡内文本一致
    for slug, claims in ctx["claims_by_slug"].items():
        for c in claims:
            if c["claim_id"] != claim_id(c["ku_id"], c["field"], c["value"]):
                r.err("E8", f"{slug}/{c['field']}：claim_id 与值不符，判读已失效")

    # ---- E9 组合支持
    for cid, b in ctx["bundles"].items():
        if not b["members"]:
            r.err("E9", f"组合 {cid} 没有成员")
        for m in b["members"]:
            if m["evidence"] not in ids:
                r.err("E9", f"组合 {cid} 的成员不存在：{m['evidence']}")
                continue
            rv1 = rv.get(m["evidence"]) or {}
            if rv1.get("support_review") != "confirmed" or rv1.get("stance") not in ("supports", "partially_supports"):
                r.err("E9", f"组合 {cid} 的成员 {m['evidence']} 未确认支持")
            if not m.get("role"):
                r.warn("E9", f"组合 {cid} 的成员 {m['evidence']} 未写 role")
        if b["joint"] not in ("supported", "partial", "unsupported", "unverifiable"):
            r.err("E9", f"组合 {cid}：joint 不受控 {b['joint']}")

    # ---- E10 未核与证据不并存
    for slug, claims in ctx["claims_by_slug"].items():
        for c in claims:
            is_unknown = c["value"].strip() in UNKNOWN
            has_ev = [e for e in ev_rows if e["slug"] == slug and e["field"] == c["field"]]
            if is_unknown and has_ev:
                r.err("E10", f"{slug}/{c['field']}：值为「{c['value']}」却有 {len(has_ev)} 条证据行")
            if not is_unknown and not has_ev and c["kind"] == "fact":
                r.warn("E10", f"{slug}/{c['field']}：有值无证据行（应补证据或改标未核）")

    # ---- E11 stance 与 support_review 不矛盾
    for k, v in rv.items():
        if v["stance"] not in STANCES:
            r.err("E11", f"{k}：stance 不受控 {v['stance']}")
        if v["support_review"] not in SUPPORT_REVIEWS:
            r.err("E11", f"{k}：support_review 不受控 {v['support_review']}")
        if v["stance"] == "rejects" and v["support_review"] == "confirmed":
            r.err("E11", f"{k}：stance=rejects 却 support_review=confirmed")
        if v["stance"] == "unclear" and v["support_review"] == "confirmed":
            r.err("E11", f"{k}：stance=unclear 却 support_review=confirmed")

    # ---- E12 陈述判读无孤儿
    live = {c["claim_id"] for claims in ctx["claims_by_slug"].values() for c in claims}
    for cid in cr:
        if cid not in live:
            r.err("E12", f"_claim_reviews 指向不存在的陈述：{cid}")

    # ---- E13 判读值快照有效（防「改值后判读被无声迁移到新陈述」）
    # 直接读判读输入，不读 ctx：ctx 是挂接后的结果，正是要验的那一步。
    raw = EV.load_json(EV.INPUT_RV)
    # 同字段多行（并列成员）时，快照只要命中其中一条即算有效；
    # 第一章每字段一行，行为与旧版一致。
    by_field: dict[tuple, list[dict]] = {}
    for slug, claims in ctx["claims_by_slug"].items():
        for c in claims:
            by_field.setdefault((slug, c["field"]), []).append(c)
    for sec in ("evidence", "claims", "bundles"):
        for i, e in enumerate(raw.get(sec) or []):
            key = (e.get("card"), e.get("field"))
            cands = by_field.get(key) or []
            if not cands:
                r.err("E13", f"{sec}[{i}] {key[0]}/{key[1]}：找不到对应陈述，无法核对快照")
                continue
            snap = e.get("claim")
            if not isinstance(snap, str) or not snap.strip():
                r.err("E13", f"{sec}[{i}] {key[0]}/{key[1]}：缺值快照 `claim`（无法证明审的是哪句话）")
            elif not any(EV.norm(snap) == EV.norm(c["value"]) for c in cands):
                r.err("E13", f"{sec}[{i}] {key[0]}/{key[1]}：快照「{snap[:24]}」"
                             f"与全部 {len(cands)} 条现值都不符，判读已失效，须重审")

    # ---- S1–S6 状态派生
    for row in rows:
        d, cur = row["derived"], row["current"]
        if not row["manual"] and cur["evidence_status"] != d["status"]:
            r.err("S1", f"{row['slug']}：evidence_status 卡上 `{cur['evidence_status']}`，派生 `{d['status']}`")
        if cur["confidence"] != d["confidence"]:
            r.err("S2", f"{row['slug']}：confidence 卡上 `{cur['confidence']}`，派生 `{d['confidence']}`")
        if cur["source_count"] not in ("", str(d["source_count"])):
            r.err("S3", f"{row['slug']}：source_count 卡上 `{cur['source_count']}`，派生 `{d['source_count']}`")

        eligible = [s for s in d["fields"].values() if s["eligible"]]
        if eligible:
            lowest = min((s["status"] for s in eligible), key=lambda x: RANK.get(x, 0))
            if RANK.get(d["status"], 0) > RANK.get(lowest, 0):
                r.err("S4", f"{row['slug']}：整卡 `{d['status']}` 高于最低字段 `{lowest}`，取最低被绕过")
        if d["hard_gaps"] and RANK.get(d["status"], 0) >= RANK["source_backed"]:
            r.err("S5", f"{row['slug']}：有 {len(d['hard_gaps'])} 个未闭合字段，却为 `{d['status']}`")
        if d["status"] == "partially_verified":
            groups = {e["independence_group"] for e in row["evs"]
                      if (rv.get(e["evidence_id"]) or {}).get("support_review") == "confirmed"}
            if len(groups) < 2:
                r.err("S6", f"{row['slug']}：partially_verified 但只有 {len(groups)} 个独立性分组")
        if row["manual"]:
            r.warn("S1", f"{row['slug']}：卡上为 `{MANUAL}`，按人工值放行，脚本不降级")
    return r, {"cards": len(rows), "evidence": len(ev_rows),
               "claims": sum(len(v) for v in ctx["claims_by_slug"].values()),
               "bundles": len(ctx["bundles"])}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args()
    r, st = check()
    for w in r.warns[:8]:
        print(f"   提示 {w}")
    for e in r.errors:
        print(f"   错误 {e}")
    print(f"\n共 {st.get('cards', 0)} 卡｜{st.get('claims', 0)} 陈述｜{st.get('evidence', 0)} 证据｜"
          f"{st.get('bundles', 0)} 组合｜错误 {len(r.errors)}｜提示 {len(r.warns)}")
    return 1 if r.errors else 0


if __name__ == "__main__":
    sys.exit(main())
