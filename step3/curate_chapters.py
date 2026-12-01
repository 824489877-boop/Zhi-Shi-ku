#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""逐章筛选：宁可少而可审，不要一堆只有一句证据的薄卡。

规则（每章独立）：
  1. 至少 2 条证据行；人工 force 的卡可保留 1 条；
  2. 卡名至少 2 字，且不在通用词表；
  3. 按证据数降序、人工 force 优先，每章最多 LIMIT 张。

未入选的卡文件不删除，移到 step3/build/_stale-cards/ 留档；登记表只收入选者。
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
from collections import Counter
from datetime import datetime
from pathlib import Path

PKG = Path(__file__).resolve().parent.parent
CARDS = PKG / "step3" / "build" / "chapter-cards"
UNITS = PKG / "step3" / "build" / "units"
STALE = PKG / "step3" / "build" / "_stale-cards" / datetime.now().strftime("%Y%m%d-%H%M%S")
OVERRIDE = PKG / "step3" / "chapter-overrides.json"
LIMIT = 50

GENERIC = {
    "艺术", "图像", "现代", "责任", "社交", "文学", "心灵", "女孩", "损失", "娱乐",
    "时尚", "实践", "明天", "笑声", "格子", "棉布", "对照", "逆天", "装饰", "展览",
    "出版", "教育", "设计", "研究", "作品", "对象", "问题", "方法", "历史", "文化",
    "形式", "风格", "材料", "技术", "功能", "意义", "语境", "公司", "集团", "画报",
    # 抽象/泛指词：作为知识元没有可回查的具体指称，宁可不建卡。
    "工业", "工业化", "工业艺术", "故事", "生活", "发展", "发展史", "主张", "房子",
    "力量", "社会", "国家", "电影", "插图", "图像", "机器", "周刊", "文明", "复兴",
    "指导", "细节", "基础", "趋势", "自然", "青年", "世界", "时代", "世纪", "时期",
    "现代评论", "公报", "论坛", "地平线", "海报艺术", "书籍设计", "书籍插图", "出版物",
    "设计教育", "设计学校", "设计中心", "装饰艺术", "艺术产品", "工业产品", "美术",
    "关于它", "这部分", "这些", "那些", "其他", "目录", "附录", "索引", "参考文献",
    "前言", "导言", "简介", "概述", "结论", "小结", "注释", "图注", "说明",
}


def zh_of(title: str) -> str:
    return title.split("（", 1)[0].strip()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=LIMIT)
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()
    ov = json.loads(OVERRIDE.read_text(encoding="utf-8")) if OVERRIDE.exists() else {}

    kept_paths: set[str] = set()
    total_before = total_after = 0
    for p in sorted(CARDS.glob("ch??.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        ch = str(d["chapter"])
        forced = {x["zh"] if isinstance(x, dict) else x
                  for x in ov.get("global", {}).get("force", [])
                  + ov.get(ch, {}).get("force", [])}
        skip = set(GENERIC) | set(ov.get("global", {}).get("skip", [])) | set(ov.get(ch, {}).get("skip", []))
        ev_count = Counter(r["card"] for r in d["evidence"])
        scored = []
        for c in d["cards"]:
            zh = zh_of(c["title"])
            if zh in skip or len(zh) < 2:
                continue
            n = ev_count[c["slug"]]
            is_forced = zh in forced
            if n < 2 and not is_forced:
                continue
            scored.append((is_forced, n, zh, c))
        # 稳定排序：先人工点名，再证据多，最后保持原文出现顺序
        scored.sort(key=lambda x: (x[0], x[1]), reverse=True)
        chosen = [x[3] for x in scored[:a.limit]]
        slugs = {c["slug"] for c in chosen}
        d["cards"] = chosen
        d["evidence"] = [r for r in d["evidence"] if r["card"] in slugs]
        d["reviews"]["evidence"] = [r for r in d["reviews"]["evidence"] if r["card"] in slugs]
        d["reviews"]["claims"] = [r for r in d["reviews"]["claims"] if r["card"] in slugs]
        total_before += len(scored)
        total_after += len(chosen)
        print(f"ch{ch}: {len(scored)} → {len(chosen)} 张，证据 {len(d['evidence'])} 条")
        if not a.dry:
            p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        kept_paths.update(c["path"] for c in chosen)

    print(f"合计 {total_before} → {total_after} 张")
    if a.dry:
        print("--dry：未写盘、未移动文件")
        return 0

    # 未入选的卡移出 units/，不删除；R1 门禁只看 units/，不会再把它们当漏登。
    tracked = set(subprocess.run(["git", "ls-files", "step3/build/units"],
                                 capture_output=True, text=True, encoding="utf-8").stdout.splitlines())
    moved = 0
    for p in sorted(UNITS.rglob("*.md")):
        rel = p.relative_to(PKG).as_posix()
        if rel in tracked or rel in kept_paths:
            continue
        dst = STALE / rel.split("units/", 1)[1]
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(p), str(dst))
        moved += 1
    print(f"未入选卡 {moved} 份 → {STALE.relative_to(PKG)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
