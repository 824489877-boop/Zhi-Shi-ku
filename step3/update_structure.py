#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把第 4–36 章登记进发现层结构（幂等）。

一章一个 Topic， era 一个 Theme；Topic 规则只看 chNN 标签，保证每张新卡
恰好归位一次。新 Topic 放在最前面，旧章的通用规则不会抢走新章的卡。
"""

from __future__ import annotations

import json
from pathlib import Path

PKG = Path(__file__).resolve().parent.parent
STRUCT = PKG / "runtime" / "inputs" / "structure.json"

CHAPTERS = {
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
ERAS = [
    ("medieval-world", "中世纪世界", [4, 5]),
    ("renaissance-exchange", "文艺复兴与交汇", [6, 7]),
    ("industrial-age", "工业革命与博览会", [8, 9, 10, 11, 12]),
    ("expanding-world", "工业化外围与殖民世界", [13, 14, 15, 16]),
    ("modern-war", "现代设计与战争", [17, 18, 19]),
    ("interwar-europe", "两次大战之间的欧洲", [20, 21, 22, 23, 24, 25, 26, 27, 28]),
    ("interwar-world", "两次大战之间的世界", [29, 30, 31, 32, 33, 34, 35, 36]),
]


def main() -> int:
    d = json.loads(STRUCT.read_text(encoding="utf-8"))
    declared = {c["id"]: c for c in d["domain"]["chapters"]}
    for n, zh in CHAPTERS.items():
        declared[f"ch{n:02d}"] = {"id": f"ch{n:02d}", "zh": zh}
    d["domain"]["chapters"] = sorted(declared.values(), key=lambda c: c["id"])

    new_ids = {f"ch{n:02d}-chapter" for n in CHAPTERS}
    d["topics"] = [t for t in d["topics"] if t["id"] not in new_ids]
    new_topics = [{
        "id": f"ch{n:02d}-chapter", "zh": zh,
        "rule": {"tags_any": [f"ch{n:02d}"]},
        "note": "按来源章节归位；本章卡片先看这一簇，再谈跨章主题。",
    } for n, zh in CHAPTERS.items()]
    # 旧主题（ch01–ch03 通用规则）必须排除所有新章标签，否则新章卡同时命中
    # 章节主题与通用主题，先到先得虽能归位，却会刷屏「命中多个 Topic」警告。
    new_tags = [f"ch{n:02d}" for n in CHAPTERS]
    old_topics = []
    for t in d["topics"]:
        if t["id"] in new_ids:
            continue
        rule = t.setdefault("rule", {})
        none = set(rule.get("tags_none", []))
        none.update(new_tags)
        rule["tags_none"] = sorted(none)
        old_topics.append(t)
    d["topics"] = new_topics + old_topics

    era_ids = {e[0] for e in ERAS}
    d["themes"] = [t for t in d["themes"] if t["id"] not in era_ids]
    d["themes"] += [{
        "id": eid, "zh": zh,
        "topics": [f"ch{n:02d}-chapter" for n in nums],
        "note": "按章节顺序归并的历史段落；跨章比较在这一层做。",
    } for eid, zh, nums in ERAS]

    STRUCT.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"章节 {len(d['domain']['chapters'])}，Topic {len(d['topics'])}，Theme {len(d['themes'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
