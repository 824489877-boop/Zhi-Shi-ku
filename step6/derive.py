#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""状态派生：逐陈述 → 字段 → 整卡取最低。

纯函数，不读文件、不写文件。`evidence.py`、`status.py`、
`checks/validate_evidence.py` 与夹具共用同一份实现，
避免「报告说一套、回写做另一套」。

输入都是普通字典，字段名与三件套一致。
"""

from __future__ import annotations

import hashlib
import re

RANK = {"unverified": 0, "source_backed": 1, "partially_verified": 2, "externally_verified": 3}
MANUAL = "externally_verified"          # 脚本永不自动赋值，也不自动降级
CONFIRMED_STANCES = {"supports", "partially_supports"}
OUTCOMES = {"supported", "partial", "unsupported", "unverifiable", "not_a_factual_claim"}
STANCES = {"supports", "partially_supports", "rejects", "unclear"}
SUPPORT_REVIEWS = {"confirmed", "pending", "rejected"}


def norm(s: str) -> str:
    return re.sub(r"\s+", "", s or "")


def claim_id(ku_id: str, field: str, value: str) -> str:
    """陈述指纹：改一个字就是另一条陈述，旧判读自动失效。"""
    h = hashlib.sha1(f"{ku_id}|{field}|{norm(value)}".encode("utf-8")).hexdigest()
    return "claim-" + h[:16]


def min_status(statuses) -> str:
    vals = [s for s in statuses if s in RANK]
    if not vals:
        return "unverified"
    return min(vals, key=lambda s: RANK[s])


def state_of(claim: dict, evs: list[dict], review_by_ev: dict,
             claim_review: dict | None, bundle: dict | None) -> dict:
    """一条陈述的状态。返回 {status, reason, groups, eligible}。"""
    if claim["kind"] != "fact":
        return {"status": "n/a", "reason": "非事实陈述，不参与派生", "groups": 0, "eligible": False}

    if not evs:
        return {"status": "unverified", "reason": "无证据行（字段标 未核/未载 或未登记）",
                "groups": 0, "eligible": True}

    if claim_review is None:
        return {"status": "unverified", "reason": "无陈述级判读", "groups": 0, "eligible": True}

    outcome = claim_review.get("outcome")
    if outcome == "not_a_factual_claim":
        return {"status": "n/a", "reason": claim_review.get("reason") or "判为非事实陈述",
                "groups": 0, "eligible": False}
    if outcome not in OUTCOMES:
        return {"status": "unverified", "reason": f"判读结论不是受控值：{outcome}",
                "groups": 0, "eligible": True}

    # 组合：成员各自只能确认自己的局部，joint 决定整句
    if bundle is not None:
        members = [m["evidence"] for m in bundle.get("members", [])]
        if not bundle.get("reviewed"):
            return {"status": "unverified", "reason": "组合判读未复核", "groups": 0, "eligible": True}
        if bundle.get("joint") == "partial":
            return {"status": "unverified", "reason": "组合判读：仅部分成立", "groups": 0, "eligible": True}
        if bundle.get("joint") != "supported":
            return {"status": "unverified", "reason": f"组合判读未成立：{bundle.get('joint')}",
                    "groups": 0, "eligible": True}
        confirmed = [m for m in members if (review_by_ev.get(m) or {}).get("support_review") == "confirmed"
                     and (review_by_ev.get(m) or {}).get("stance") in CONFIRMED_STANCES]
        if len(confirmed) != len(members) or not members:
            return {"status": "unverified", "reason": "组合成员未全部确认，组合不生效",
                    "groups": 0, "eligible": True}
        evs = [e for e in evs if e["evidence_id"] in set(members)]

    # 单条证据：支持关系必须显式核准
    confirmed = [e for e in evs
                 if (review_by_ev.get(e["evidence_id"]) or {}).get("support_review") == "confirmed"
                 and (review_by_ev.get(e["evidence_id"]) or {}).get("stance") in CONFIRMED_STANCES]
    if not confirmed:
        return {"status": "unverified", "reason": "支持关系未确认（pending / rejected）",
                "groups": 0, "eligible": True}

    if outcome in ("unsupported", "unverifiable"):
        return {"status": "unverified", "reason": f"判读为 {outcome}", "groups": 0, "eligible": True}
    if outcome == "partial":
        return {"status": "unverified", "reason": "判读为 partial，缺口未补", "groups": 0, "eligible": True}

    groups = {e["independence_group"] for e in confirmed}
    if claim.get("conflict"):
        return {"status": "source_backed", "reason": "有未决冲突，不得升 partially_verified",
                "groups": len(groups), "eligible": True}
    if len(groups) >= 2:
        return {"status": "partially_verified",
                "reason": f"{len(groups)} 个独立分组支持", "groups": len(groups), "eligible": True}
    return {"status": "source_backed", "reason": "单源已核准，无独立印证", "groups": 1, "eligible": True}


def card_derive(claims: list[dict], evs: list[dict], review_by_ev: dict,
                claim_reviews: dict, bundles: dict, gaps: list[str]) -> dict:
    """整卡状态与 confidence。

    - 状态只看事实陈述，取最低；非事实陈述（边界判定、译名说明）不参与。
    - confidence 另看「缺口」：空字段、未核值、未决判读。状态管有没有证据，
      confidence 管有没有缺口——两件事，不合并。
    """
    by_field: dict[str, list[dict]] = {}
    for e in evs:
        by_field.setdefault(e["field"], []).append(e)

    states = {}
    for c in claims:
        st = state_of(c, by_field.get(c["field"], []), review_by_ev,
                      claim_reviews.get(c["claim_id"]), bundles.get(c["claim_id"]))
        states[c["field"]] = st

    eligible = [s for s in states.values() if s["eligible"]]
    status = min_status([s["status"] for s in eligible])

    hard_gaps = [f for f, s in states.items() if s["eligible"] and s["status"] == "unverified"]
    soft_gaps = list(gaps)
    all_groups = all(s["groups"] >= 2 for s in eligible) if eligible else False

    if hard_gaps or soft_gaps:
        confidence = "low"
    elif all_groups:
        confidence = "high"
    else:
        confidence = "medium"

    return {
        "status": status,
        "confidence": confidence,
        "source_count": len({e["source_id"] for e in evs}),
        "fields": states,
        "hard_gaps": hard_gaps,
        "soft_gaps": soft_gaps,
        "claims": len(claims),
        "facts": len(eligible),
    }
