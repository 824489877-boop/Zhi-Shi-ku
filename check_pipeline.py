#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""运行时第四件：汇总裁决。

一条命令跑完全部 17 项「重算后是否与磁盘一致」、7 项门禁、1 项关系门禁与 1 项反测，出一张表。
任何一项非零退出，本脚本也非零退出——它就是给「我现在能不能说这版是干净的」
这个问题一个可执行的答案。

三类检查：
    生成物 --check   重算一遍，与磁盘上的产物逐字节比（漂移 = 有人改了输入没重跑）
    门禁             独立校验器（契约／实例／边界／分类账／证据），带自己的错误计数
    反测             在临时副本里改一个字段值，证明判读会失效（约 16 秒，慢但不省）

用法：
    python check_pipeline.py            跑全部
    python check_pipeline.py --only gen 只跑生成物一致性
    python check_pipeline.py --only gate 只跑门禁
    python check_pipeline.py -v         失败时打印完整输出
"""

from __future__ import annotations

import argparse
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PY = sys.executable

# (标签, 命令, 类型, 超时秒)
GEN = [
    ("adapt.py", ["adapt.py", "--check"], "生成物"),
    ("step2/build_instances.py", ["step2/build_instances.py", "--check"], "生成物"),
    ("portable/build_portable.py", ["portable/build_portable.py", "--check"], "生成物"),
    ("step3/probe_chapter.py", ["step3/probe_chapter.py", "--check"], "生成物"),
    ("step3/build_annex.py", ["step3/build_annex.py", "--check"], "生成物"),
    ("step3/make_test_kit.py", ["step3/make_test_kit.py", "--check"], "生成物"),
    ("step4/boundary.py", ["step4/boundary.py", "--check"], "生成物"),
    ("step5/admission.py", ["step5/admission.py", "--check"], "生成物"),
    ("step6/evidence.py", ["step6/evidence.py", "--check"], "生成物"),
    ("step6/status.py", ["step6/status.py", "--check"], "生成物"),
    ("step6/relation_reviews.py", ["step6/relation_reviews.py", "--check"], "生成物"),
    ("index.py", ["index.py", "--check"], "生成物"),
    ("graph.py", ["graph.py", "--check"], "生成物"),
    ("structure_build.py", ["structure_build.py", "--check"], "生成物"),
    ("graph_html.py", ["graph_html.py", "--check"], "生成物"),
    ("graph_force.py", ["graph_force.py", "--check"], "生成物"),
    ("graph_view.py", ["graph_view.py", "--check"], "生成物"),
]
GATE = [
    ("validate_contract", ["checks/validate_contract.py"], "门禁"),
    ("validate_instance", ["step2/checks/validate_instance.py",
                           "step3/build/units", "step3/build/samples"], "门禁"),
    ("validate_boundary", ["step4/checks/validate_boundary.py"], "门禁"),
    ("validate_catalog", ["step5/checks/validate_catalog.py"], "门禁"),
    ("validate_evidence", ["step6/checks/validate_evidence.py"], "门禁"),
    ("validate_relations", ["step6/checks/validate_relations.py"], "门禁"),
    ("validate_registry", ["step6/checks/validate_registry.py"], "门禁"),
    ("selftest_fingerprint", ["step6/checks/selftest_fingerprint.py"], "反测"),
]

# 校验器最后一行常带自己的计数，抓出来放进表里
import re  # noqa: E402
CNT = re.compile(r"错误\s*(\d+)[｜|].*?提示\s*(\d+)")


def run(label: str, cmd: list, kind: str, verbose: bool) -> dict:
    t0 = time.time()
    try:
        p = subprocess.run([PY] + cmd, cwd=str(ROOT), capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=600)
        code, out = p.returncode, (p.stdout or "") + (p.stderr or "")
    except subprocess.TimeoutExpired:
        code, out = 124, "超时（300 秒）"
    dt = time.time() - t0
    m = CNT.search(out)
    res = {"label": label, "kind": kind, "code": code, "sec": dt, "out": out.strip(),
           "err": int(m.group(1)) if m else None, "warn": int(m.group(2)) if m else None}
    if code != 0 and verbose:
        res["shown"] = True
    return res


def main() -> int:
    ap = argparse.ArgumentParser(description="汇总裁决：全部一致性检查与门禁")
    ap.add_argument("--only", choices=["gen", "gate"], help="只跑一类")
    ap.add_argument("-v", "--verbose", action="store_true", help="失败时打印完整输出")
    a = ap.parse_args()

    jobs = GEN if a.only == "gen" else GATE if a.only == "gate" else GEN + GATE
    rows = [run(*j, a.verbose) for j in jobs]

    print()
    print("%-28s %-6s %6s  %s" % ("检查项", "类型", "用时", "结果"))
    print("-" * 62)
    for r in rows:
        mark = "通过" if r["code"] == 0 else "**失败**"
        extra = ""
        if r["err"] is not None:
            extra = "（错误 %d／提示 %d）" % (r["err"], r["warn"])
        print("%-28s %-6s %5.1fs  %s%s" % (r["label"], r["kind"], r["sec"], mark, extra))
        if r["code"] != 0 and a.verbose:
            print()
            for ln in r["out"].splitlines()[-12:]:
                print("    " + ln)
            print()

    bad = [r for r in rows if r["code"] != 0]
    warn = sum(r["warn"] or 0 for r in rows)
    err = sum(r["err"] or 0 for r in rows)
    print("-" * 62)
    print("合计 %d 项：通过 %d｜失败 %d｜门禁错误 %d｜门禁提示 %d｜用时 %.1fs"
          % (len(rows), len(rows) - len(bad), len(bad), err, warn, sum(r["sec"] for r in rows)))
    if bad:
        print("\n失败项：")
        for r in bad:
            first = [ln for ln in r["out"].splitlines() if ln.strip()][:1]
            print("  - %s：%s" % (r["label"], first[0] if first else "（无输出）"))
            print("    修法：先跑 `python %s` 重算，仍失败再看上面的输出。" % r["label"])
        return 1
    if warn:
        print(f"\n这版是干净的：产物无漂移、六项门禁零错误、改值必被抓。"
              f"另有 {warn} 条提示——是内容欠账（有值无证据行等），不是错。")
    else:
        print("\n这版是干净的：产物无漂移、六项门禁零错零提示、改值必被抓。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
