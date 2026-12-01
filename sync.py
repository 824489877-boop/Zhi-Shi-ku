#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""知识库 → GitHub 实时同步（零依赖，轮询式）

每 INTERVAL 秒查一次 git 改动，有改动就 commit + push；同时把两张图复制到根目录，
保持 GitHub Pages 的在线图谱同步：

    runtime/build/76-view.html    →  index.html      首页：层级／力导同一页，一个开关
    runtime/build/76-view.html    →  76-view.html    同名副本，站内链接不走首页
    runtime/build/74-graph.html   →  74-graph.html   单读法版，旧链接还能开
    runtime/build/75-force.html   →  75-force.html   单读法版，旧链接还能开

两张图互相链接，靠的是同目录下的文件名，所以要么都在 runtime/build/，要么都在根目录，
不能一张在这儿一张在那儿。源文件 step3/source/ 由 .gitignore 排除，不会被推上去。

用法：
    python sync.py                 # 前台常驻，Ctrl+C 停
    python sync.py --once          # 只同步一次就退出
    python sync.py --interval 15   # 改轮询间隔（秒）

Windows 常驻：把下面命令加到「任务计划程序」开机运行，或放一个快捷方式到启动目录：
    python <本文件绝对路径>
"""

from __future__ import annotations

import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BUILD = ROOT / "runtime" / "build"
# (源, 目标)：首页给力导版；另外两张同名副本，让页面之间的跳转在 Pages 上也能用
COPIES = [
    (BUILD / "76-view.html", ROOT / "index.html"),      # 首页：一页两种读法
    (BUILD / "76-view.html", ROOT / "76-view.html"),
    (BUILD / "74-graph.html", ROOT / "74-graph.html"),  # 单读法版留着，旧链接不断
    (BUILD / "75-force.html", ROOT / "75-force.html"),
]
INTERVAL = 20


def run(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(args, cwd=ROOT, capture_output=True, text=True,
                          encoding="utf-8", errors="replace")


def sync_once() -> str | None:
    # 1. 在线图谱快照（字节不同才复制，避免每次 sync 都产生改动）
    for src, dst in COPIES:
        if src.exists() and (not dst.exists() or dst.read_bytes() != src.read_bytes()):
            shutil.copy2(src, dst)

    # 2. 有改动才提交，提交后推送
    run("git", "add", "-A")
    st = run("git", "status", "--porcelain")
    if not st.stdout.strip():
        return None
    n = len(st.stdout.splitlines())
    msg = "自动同步 %s · %d 个文件" % (time.strftime("%Y-%m-%d %H:%M:%S"), n)
    run("git", "commit", "-q", "-m", msg)
    r = run("git", "push")
    tail = (r.stderr.strip() or r.stdout.strip()).splitlines()
    status = tail[-1] if tail else "已推送"
    return "[%s] %s（%d 文件）" % (time.strftime("%H:%M:%S"), status, n)


def main() -> None:
    once = "--once" in sys.argv
    interval = INTERVAL
    if "--interval" in sys.argv:
        try:
            interval = int(sys.argv[sys.argv.index("--interval") + 1])
        except (IndexError, ValueError):
            pass
    print("监视 %s，每 %ds 检查一次（Ctrl+C 停止）" % (ROOT.name, interval))
    while True:
        out = sync_once()
        if out:
            print(out, flush=True)
        if once:
            break
        time.sleep(interval)


if __name__ == "__main__":
    main()
