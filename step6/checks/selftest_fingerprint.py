#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""反测：改一个字段值，判读必须失效。

这个脚本存在的原因：指纹曾经是假的。判读按 (卡, 字段) 挂接、claim_id 在挂接时
按当前值现算，于是「改卡片值 → 门禁全绿」。人工改一遍只能证明一次；本脚本把它
变成可重复执行的一步，跑在 check_pipeline.py 里。

四个用例，全部在临时副本里做，原件一个字节都不动：

    A 基线      不改任何东西，evidence.py --check 必须通过
    B 改值      改一个字 → 必须报「判读失效」，且不得生成产物
    C 删快照    拿掉某条判读的 claim → 必须报「缺值快照」
    D 改值重审  改值并同步更新快照与结论 → 必须通过（门禁是「变了要重审」，不是「不许变」）

    python step6/checks/selftest_fingerprint.py          # 静默通过
    python step6/checks/selftest_fingerprint.py -v       # 打印每个用例的输出
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PKG = ROOT.parent
sys.path.insert(0, str(ROOT))

import evidence as EV          # noqa: E402
from span import Source        # noqa: E402

APPEND = "。"                 # 改值用的尾巴：加一个字符，norm 之后必然不等


def copy_pkg(dst: Path) -> Path:
    # 排除与反测无关的大目录：未入选卡留档、调试截图、构建中间账。
    # 1503 卡规模下，把这些一起 copytree 会让四个用例累计超过 300s 超时。
    ignore = shutil.ignore_patterns("__pycache__", "*.pyc", ".git",
                                    "_stale-cards", ".cdp-*", "shot-*.png", "v-*.png")
    shutil.copytree(PKG, dst, ignore=ignore)
    return dst


def run(cwd: Path, *args: str) -> tuple[int, str]:
    p = subprocess.run([sys.executable, *args], cwd=str(cwd), capture_output=True,
                       text=True, encoding="utf-8", errors="replace", timeout=600)
    return p.returncode, (p.stdout or "") + (p.stderr or "")


def pick_target() -> tuple[str, str, str, str]:
    """挑一条「改一个字也不会破坏表结构」的陈述：返回 (卡片相对路径, slug, 字段, 值)。"""
    ev_cfg = EV.load_json(EV.INPUT_EV)
    src = Source(EV.SRC)
    for card in ev_cfg["cards"]:
        rel = card["path"]                       # 相对包根，如 step3/build/units/terms/oldowan.md
        text = (PKG / rel).read_text(encoding="utf-8")
        for c in EV.card_claims(card, src):
            if "|" in c["value"] or "`" in c["value"] or len(c["value"]) < 4:
                continue
            if text.count(c["value"]) != 1:
                continue
            return rel, card["slug"], c["field"], c["value"]
    raise SystemExit("找不到可安全改动的陈述，自测无法进行")


def mutate_value(pkg: Path, rel: str, value: str, new: str) -> None:
    p = pkg / rel
    text = p.read_text(encoding="utf-8")
    assert text.count(value) == 1, f"值在 {rel} 中出现不止一次，改动会误伤"
    p.write_text(text.replace(value, new, 1), encoding="utf-8")


class Case:
    def __init__(self, name: str, ok: bool, detail: str):
        self.name, self.ok, self.detail = name, ok, detail


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("-v", "--verbose", action="store_true")
    a = ap.parse_args()

    rel, slug, field, value = pick_target()
    cases: list[Case] = []
    tmp = Path(tempfile.mkdtemp(prefix="kds-selftest-"))
    try:
        # ---- A 基线
        pkg = copy_pkg(tmp / "a")
        code, out = run(pkg, "step6/evidence.py", "--check")
        cases.append(Case("A 基线通过", code == 0, out.strip().splitlines()[-1] if out.strip() else ""))

        # ---- B 只改值，不改判读
        pkg = copy_pkg(tmp / "b")
        mutate_value(pkg, rel, value, value + APPEND)
        code, out = run(pkg, "step6/evidence.py", "--check")
        hit = "判读失效" in out and field in out
        cases.append(Case("B 改值→判读失效", code != 0 and hit,
                          f"退出码 {code}；" + ("报出判读失效" if hit else "**没报**")))
        if a.verbose:
            print(out)
        # 同一次改动，门禁也要能独立抓到（不依赖生成器）
        code2, out2 = run(pkg, "step6/checks/validate_evidence.py")
        cases.append(Case("B2 改值→E13 报错", code2 != 0 and "E13" in out2,
                          f"退出码 {code2}；" + ("报出 E13" if "E13" in out2 else "**没报 E13**")))
        if a.verbose:
            print(out2)

        # ---- C 保留条目、只拿掉快照
        pkg = copy_pkg(tmp / "c")
        rvp = pkg / "step6" / "inputs" / "reviews.json"
        rv = json.loads(rvp.read_text(encoding="utf-8"))
        hit = 0
        for sec in ("evidence", "claims", "bundles"):
            for e in rv.get(sec) or []:
                if (e["card"], e["field"]) == (slug, field):
                    e.pop("claim", None)
                    hit += 1
        rvp.write_text(json.dumps(rv, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        assert hit, "目标判读条目没找到"
        code, out = run(pkg, "step6/evidence.py", "--check")
        cases.append(Case("C 删快照→报缺快照", code != 0 and "缺值快照" in out,
                          f"退出码 {code}；" + ("报出缺快照" if "缺值快照" in out else "**没报**")))
        if a.verbose:
            print(out)

        # ---- D 改值 + 重审（同步快照，重跑生成物）
        pkg = copy_pkg(tmp / "d")
        mutate_value(pkg, rel, value, value + APPEND)
        rvp = pkg / "step6" / "inputs" / "reviews.json"
        rv = json.loads(rvp.read_text(encoding="utf-8"))
        touched = 0
        for sec in ("evidence", "claims", "bundles"):
            for e in rv.get(sec) or []:
                if (e["card"], e["field"]) == (slug, field):
                    e["claim"] = value + APPEND
                    touched += 1
        rvp.write_text(json.dumps(rv, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        code_build, out_build = run(pkg, "step6/evidence.py")     # 真实流程：重审后重跑
        code, out = run(pkg, "step6/evidence.py", "--check")
        cases.append(Case(f"D 改值并重审（{touched} 条判读）→通过",
                          code_build == 0 and code == 0,
                          f"重跑退出码 {code_build}／校验退出码 {code}；"
                          + ("通过" if code == 0 else out.strip()[:160])))
        if a.verbose:
            print(out_build + out)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    print(f"自测目标：{slug}/{field}（{rel}）")
    print(f"  值：「{value}」 → 改成：「{value + APPEND}」")
    bad = 0
    for c in cases:
        print(f"  {'通过' if c.ok else '失败'}  {c.name}　{c.detail}")
        bad += 0 if c.ok else 1
    print(f"共 {len(cases)} 项，失败 {bad} 项")
    if bad:
        print("指纹门禁没兜住：改值能过，或改值重审也被挡。前者是漏洞复发，后者是误伤。")
        return 1
    print("改值必被抓、重审必放行——判读钉在句子上，不钉在字段上。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
