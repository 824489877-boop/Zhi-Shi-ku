#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""一条命令把内容层重建成产物层（零依赖，Python 3.10+）

加完卡片、改完判读、动了 structure.json 之后，真正需要的是「按依赖顺序重跑一遍」，
而不是记住哪七个脚本谁先谁后。这个脚本就是那个顺序本身，写死在代码里，不靠文档。

它不生成任何内容，只调度：

    1  step5/admission.py        台账 → 准入与分类账
    2  step6/evidence.py         证据行 → 证据表 + 判读三件套（指纹不对会在这里拦下）
    3  step6/status.py --fix     派生状态 → 回写卡片 frontmatter
    4  index.py                  卡片 → 索引与倒排
    5  step6/relation_reviews.py 关系判读台账 → 逐边判读账（依赖第 4 步的边）
    6  graph.py                  关系 → 图、连通块、配对
    7  structure_build.py        卡 → Topic → Theme → Dimension → Domain
    8  graph_html.py             上面三件 → 一个能点开看的 74-graph.html
    9  graph_force.py            同一份数据的力导读法 → 75-force.html
   10  graph_view.py             把 74 与 75 合成一页：一个开关换读法 → 76-view.html

第 1 步不可省：新卡若不在台账里，第 7 步的归位会少一张，而第 4 步已经开始用它了。
失败即停，并打印失败那步的原始输出——半套产物比没有产物更难查。

用法：
  python rebuild.py           重跑全部九步
  python rebuild.py --dry     只列出将执行的命令，不跑

验收：
  python rebuild.py && python check_pipeline.py
"""

from __future__ import annotations

import argparse
import subprocess
import sys
import time
from pathlib import Path

PKG = Path(__file__).resolve().parent

STEPS = [
    ("准入与分类账", ["step5/admission.py"]),
    ("证据与判读", ["step6/evidence.py"]),
    ("派生状态回写", ["step6/status.py", "--fix"]),
    ("索引与倒排", ["index.py"]),
    ("关系判读", ["step6/relation_reviews.py"]),
    ("关系图", ["graph.py"]),
    ("五层发现", ["structure_build.py"]),
    ("可视图", ["graph_html.py"]),
    ("力导图", ["graph_force.py"]),
    ("双读法视图", ["graph_view.py"]),
]


def run_one(argv: list[str]) -> tuple[int, str]:
    r = subprocess.run([sys.executable] + argv, cwd=PKG, capture_output=True,
                       text=True, encoding="utf-8", errors="replace", timeout=600)
    return r.returncode, (r.stdout or "") + (r.stderr or "")


def main() -> int:
    ap = argparse.ArgumentParser(description="按依赖顺序重跑生成器")
    ap.add_argument("--dry", action="store_true", help="只列命令，不执行")
    ap.add_argument("--quiet", action="store_true", help="只报失败与总计")
    a = ap.parse_args()

    width = max(len(n) for n, _ in STEPS) + 2
    if a.dry:
        for i, (name, argv) in enumerate(STEPS, 1):
            print(f"{i}. {name:<{width}} python {' '.join(argv)}")
        print("\n窗口之外的前置步骤（源材料变动时才需要）：")
        print("   python step2/extract_sources.py && python step2/build_instances.py")
        print("   python step3/probe_chapter.py && python step3/build_annex.py")
        print("   python step4/boundary.py")
        return 0

    t0 = time.time()
    for i, (name, argv) in enumerate(STEPS, 1):
        t = time.time()
        code, out = run_one(argv)
        dt = time.time() - t
        if code != 0:
            print(f"[{i}/{len(STEPS)}] {name:<{width}} 失败（退出码 {code}，{dt:.1f}s）")
            print("-" * 60)
            print(out.rstrip()[-3000:])
            print("-" * 60)
            print(f"已停在「{name}」，后续 {len(STEPS) - i} 步未执行。"
                  f"改完再跑 python rebuild.py，或单独重跑这一步。")
            return 1
        first = ""
        for line in out.splitlines():
            if line.strip() and not line.startswith("  "):
                first = line.strip()
                break
        if not a.quiet:
            print(f"[{i}/{len(STEPS)}] {name:<{width}} ok {dt:5.1f}s  {first[:78]}")
    print("-" * 60)
    print(f"重建完成：{len(STEPS)} 步，{time.time() - t0:.1f}s。"
          f"接着跑 python check_pipeline.py 确认没有漂移。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
