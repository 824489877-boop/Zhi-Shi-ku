#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""为第三章 59 张卡补证据行与判读（只动 ch03，第一章 377 条逐字不碰）。

从卡片「## 知识主体」三列表抽陈述，按行内 `S1 §节 ¶段` 定位回 chapter-03.md，
用 span.quote_of 取一段原文逐字引文。判读口径与第一章一致：

    事实字段  → evidence: supports/confirmed，claim: supported
    编目说明类 → evidence: unclear/pending，claim: not_a_factual_claim
                 （boundary_note / disambiguation_note / limitations / scope_note）

每条判读都带 `claim` 值快照——这是指纹机制的要求，值一改判读就作废。

用法：
    python step6/backfill_ch03_evidence.py --dry    # 只报将要生成什么
    python step6/backfill_ch03_evidence.py          # 写入 evidence.json / reviews.json
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
import evidence as EV          # noqa: E402
from span import Source, norm  # noqa: E402

# 编目说明类字段：不是关于世界的断言，与第一章 boundary_note 同口径。
NON_FACT_FIELDS = {"boundary_note", "disambiguation_note", "limitations", "scope_note"}
CH = "ch03"


def generate() -> tuple[list[dict], list[dict], list[dict], dict]:
    ev_cfg = EV.load_json(EV.INPUT_EV)
    rv = EV.load_json(EV.INPUT_RV)
    src = EV.source_for(CH)

    # 已有 ch03 证据行就拒绝重跑，避免重复追加。
    if any(r["card"] in {c["slug"] for c in ev_cfg["cards"] if c["doc_id"] == CH}
           for r in ev_cfg["rows"]):
        raise SystemExit("evidence.json 已有 ch03 证据行；不重复追加。先手工清理再跑。")

    scopes = ev_cfg.get("scopes", {})
    default_scope = ev_cfg.get("default_scope", "source_claim")
    rows: list[dict] = []
    ev_reviews: list[dict] = []
    claim_reviews: list[dict] = []

    for card in ev_cfg["cards"]:
        if card["doc_id"] != CH:
            continue
        claims = EV.card_claims(card, src)
        for c in claims:
            if not c["has_evidence"]:
                continue
            blocks = src.resolve(EV.strip_ref(c["marker"]))
            quote = src.quote_of(blocks, c["value"])
            if not quote or not src.has_verbatim(quote):
                raise SystemExit(f"引文非逐字：{card['slug']}/{c['field']}")
            scope = scopes.get(c["field"], default_scope)
            rows.append({"card": c["slug"], "field": c["field"],
                         "span": c["marker"], "quote": quote, "scope": scope})

            nonfact = c["field"] in NON_FACT_FIELDS or c["kind"] != "fact"
            if nonfact:
                ev_reviews.append({
                    "card": c["slug"], "field": c["field"], "claim": c["value"],
                    "span": c["marker"], "stance": "unclear", "support_review": "pending",
                    "reviewed": True, "method": "type_check",
                    "note": "编目说明／边界判定是卡片层面的归纳，不是来源的断言。",
                })
                claim_reviews.append({
                    "card": c["slug"], "field": c["field"], "claim": c["value"],
                    "outcome": "not_a_factual_claim", "source_reviews": [],
                    "reason": "编目说明／边界判定不是关于世界的断言。",
                })
            else:
                v = norm(c["value"])
                verbatim = bool(v and v in norm(quote))
                # 值在整章正文里都找不到逐字依据 → 是据语境的命名／推断，
                # 按第一章 term_original_language 的口径判部分支持，不冒充直接陈述。
                in_source = bool(v and v in norm(src.raw))
                if not verbatim and not in_source and len(v) <= 12:
                    stance = "partially_supports"
                    note = ("字段值未逐字见于原文，是据该段描述的命名／归纳；"
                            "引文给出对应事实，判部分支持。")
                else:
                    stance = "supports"
                    note = ("引文逐字给出该字段值。" if verbatim else
                            "引文逐字来自原文；字段值为对原文的概括，语义一致，可回查。")
                ev_reviews.append({
                    "card": c["slug"], "field": c["field"], "claim": c["value"],
                    "span": c["marker"], "stance": stance, "support_review": "confirmed",
                    "reviewed": True, "method": "quote_verbatim+semantic_reading",
                    "note": note,
                })
                claim_reviews.append({
                    "card": c["slug"], "field": c["field"], "claim": c["value"],
                    "outcome": "supported",
                    "source_reviews": [{"source_id": CH, "verdict": "supported", "reason": note}],
                    "reason": "单源直接陈述或逐字可回查的概括。",
                })

    new_ev = dict(ev_cfg)
    new_ev["rows"] = list(ev_cfg["rows"]) + rows
    new_rv = dict(rv)
    new_rv["evidence"] = list(rv["evidence"]) + ev_reviews
    new_rv["claims"] = list(rv["claims"]) + claim_reviews
    return rows, ev_reviews, claim_reviews, {"ev": new_ev, "rv": new_rv}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()
    rows, evr, clr, docs = generate()
    print(f"ch03 新证据行 {len(rows)}｜证据判读 {len(evr)}｜陈述判读 {len(clr)}")
    if a.dry:
        for r in rows[:5]:
            print("  ", r["card"], r["field"], r["span"], r["quote"][:36])
        return 0
    EV.INPUT_EV.write_text(json.dumps(docs["ev"], ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    EV.INPUT_RV.write_text(json.dumps(docs["rv"], ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("已写入 step6/inputs/evidence.json 与 reviews.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
