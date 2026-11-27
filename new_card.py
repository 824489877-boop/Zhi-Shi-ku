#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""新卡：从骨架起一张，或把已写好的卡登记进库（零依赖）

这套系统里「库里有哪些卡」不是由 `units/` 目录决定的，而是由
`step6/inputs/evidence.json` 的 `cards` 决定。目录里有、登记表里没有的卡，
四个生成器都不会报错，只是当作不存在——这是最容易踩的一次静默失败。

所以建卡是两件事，这个脚本各管一半：

    python new_card.py --type work --sub building --slug crystal-palace-1851 \\
        --title "水晶宫（The Crystal Palace）" --en "The Crystal Palace" --doc ch02

        从 step2/build/skeletons/<type>.md 复制骨架，填好标识行，落到
        step3/build/units/<目录>/<slug>.md。**此时还没有登记**，填完内容再登记。

    python new_card.py --register crystal-palace-1851

        把已有卡登进 evidence.json：path／ku_id／type／doc_id／title 全部从
        frontmatter 读，不让人手抄一遍（抄就会抄错）。

建完的完整流程：

    python new_card.py --type ... --slug ...        # 1 起骨架
    （填内容：描述、知识主体、关系、验证状态）
    python step2/checks/validate_instance.py <卡>   # 2 过 G1–G13
    python new_card.py --register <slug>            # 3 登记
    python rebuild.py                               # 4 重建产物
    python step6/checks/validate_registry.py        # 5 确认没漏
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

PKG = Path(__file__).resolve().parent
SCHEMAS = PKG / "step2" / "build" / "22-instance.schema.json"
SKELETONS = PKG / "step2" / "build" / "skeletons"
UNITS = PKG / "step3" / "build" / "units"
REG = PKG / "step6" / "inputs" / "evidence.json"

# 类型 → 目录。与现有目录保持一致，不另立新写法。
DIRS = {
    "term": "terms", "concept": "concepts", "work": "works", "person": "persons",
    "institution": "institutions", "place": "places", "material": "materials",
    "procedure": "procedures", "publication": "publications", "taxon": "taxons",
    "group": "groups", "archive": "archives", "movement": "movements", "event": "events",
}


def load_schema() -> dict:
    return json.loads(SCHEMAS.read_text(encoding="utf-8"))


def sub_types(schema: dict, t: str) -> list[str]:
    d = (schema.get("types") or {}).get(t) or {}
    st = d.get("sub_types") or []
    if isinstance(st, dict):
        return list(st.keys())
    return [x.get("id") if isinstance(x, dict) else x for x in st]


def doc_id_of(text: str, default: str = "") -> str:
    """doc_id 在卡片里是 sources 下的缩进字段，不在顶层——fm_of 会跳过缩进行。

    这一处踩过：登记时按顶层取，取到空串，卡片于是归进「*」这个不存在的章，
    结构层的章节统计少一张、还多一条「doc_id 未登记」的假警告。
    """
    m = re.search(r'^\s+doc_id:\s*"?([^"\n]+)"?\s*$', text, re.M)
    return m.group(1).strip() if m else default


def fm_of(text: str) -> dict:
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    fm = {}
    for line in text[3:end].splitlines():
        if not line or line[0] in " \t-" or ":" not in line:
            continue
        k, v = line.split(":", 1)
        fm[k.strip()] = v.strip().strip('"').strip("'")
    return fm


def create(a) -> int:
    schema = load_schema()
    types = schema.get("types") or {}
    if a.type not in types:
        print(f"没有这个类型：{a.type}。现有：{'、'.join(sorted(types))}")
        return 1
    subs = sub_types(schema, a.type)
    if a.sub and a.sub not in subs:
        print(f"{a.type} 没有这个子类：{a.sub}\n现有：{'、'.join(subs)}")
        return 1
    sk = SKELETONS / f"{a.type}.md"
    if not sk.exists():
        print(f"缺少骨架：{sk.relative_to(PKG)}（重跑 python step2/build_instances.py）")
        return 1

    text = sk.read_text(encoding="utf-8")
    today = dt.date.today().isoformat()
    lines, out = text.splitlines(), []
    for ln in lines:
        if re.match(r"^title:", ln):
            ln = f'title: "{a.title}"'
        elif re.match(r"^name_en:", ln):
            ln = f'name_en: "{a.en or a.title}"'
        elif re.match(r"^sub_type:", ln):
            ln = f'sub_type: "{a.sub or ""}"'
        elif re.match(r"^role:", ln):
            ln = f'role: "{a.role}"'
        elif re.match(r"^created:", ln) or re.match(r"^updated:", ln):
            ln = re.sub(r"^(\w+):.*$", rf'\1: "{today}"', ln)
        elif "doc_id:" in ln:
            ln = re.sub(r'doc_id: .*$', f'doc_id: "{a.doc}"', ln)
        elif re.match(r"^aliases:", ln):
            ln = f"aliases: [{a.alias}]" if a.alias else "aliases: []"
        out.append(ln)

    dest = UNITS / DIRS.get(a.type, a.type + "s") / f"{a.slug}.md"
    rel = dest.relative_to(PKG)
    if dest.exists() and not a.force:
        print(f"已经存在：{rel}\n要用 --force 覆盖（会丢掉现有内容）。")
        return 1
    if a.dry:
        print(f"[dry] 将写入 {rel}")
        print("\n".join(out[:14]))
        return 0
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"已起卡：{rel}")
    print("\n接下来：")
    print("  1. 填内容——## 描述、## 知识主体（每个值后带 S1 或留空，别写「未载」）")
    print("  2. python step2/checks/validate_instance.py " + str(rel))
    print(f"  3. python new_card.py --register {a.slug}")
    return 0


def register(slug: str, dry: bool) -> int:
    # 两步建的三张样张落在 samples/，扫两个目录才不会「明明有却找不到」
    hits = sorted(list(UNITS.rglob(f"{slug}.md")) + list((PKG / "step3" / "build" / "samples").glob(f"{slug}.md")))
    if not hits:
        print(f"找不到 {slug}.md（在 step3/build/units/ 下）")
        return 1
    if len(hits) > 1:
        print("同名卡有 %d 张：%s" % (len(hits), "、".join(str(h.relative_to(PKG)) for h in hits)))
        return 1
    p = hits[0]
    rel = p.relative_to(PKG).as_posix()
    fm = fm_of(p.read_text(encoding="utf-8"))
    if not fm.get("type"):
        print(f"{rel} 的 frontmatter 里没有 type，先补上")
        return 1
    d = DIRS.get(fm["type"], fm["type"] + "s")
    entry = {
        "slug": slug,
        "path": rel,
        "ku_id": f"units/{d}/{slug}",
        "type": fm["type"],
        "doc_id": doc_id_of(p.read_text(encoding="utf-8")) or fm.get("doc_id") or "",
        "title": fm.get("title") or slug,
        "non_factual_fields": [],
        "bibliographic_fields": [],
    }
    reg = json.loads(REG.read_text(encoding="utf-8"))
    cards = reg.get("cards") or []
    old = [c for c in cards if c.get("slug") == slug]
    if old:
        i = cards.index(old[0])
        cards[i] = {**old[0], **entry}
        print(f"已更新登记：{slug}")
    else:
        cards.append(entry)
        print(f"已登记：{slug}（共 {len(cards)} 张）")
    if dry:
        print("[dry] 未写文件。")
        return 0
    reg["cards"] = cards
    REG.write_text(json.dumps(reg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if not entry["non_factual_fields"]:
        print("注意：non_factual_fields 为空 —— 翻译说明、边界说明一类的字段若不排除，"
              "会被当成需要判读的陈述。填完再跑 step6/evidence.py。")
    print("\n下一步：python rebuild.py")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="起一张新卡，或把已有卡登记进库")
    ap.add_argument("--type", help="term / work / person / institution …")
    ap.add_argument("--sub", default="", help="子类，须在该类型的 sub_types 里")
    ap.add_argument("--slug", help="文件名与唯一标识，小写连字符")
    ap.add_argument("--title", help="标题，含英文时写作「中文（English）」")
    ap.add_argument("--en", default="", help="英文名")
    ap.add_argument("--doc", default="ch01", help="章节标识，须在 structure.json 的 chapters 里")
    ap.add_argument("--role", default="subject", help="role，默认 subject")
    ap.add_argument("--alias", default="", help="别名，逗号分隔")
    ap.add_argument("--register", metavar="SLUG", help="登记已有卡（不新建）")
    ap.add_argument("--force", action="store_true", help="覆盖同名卡")
    ap.add_argument("--dry", action="store_true", help="只看将写什么")
    a = ap.parse_args()

    if a.register:
        return register(a.register, a.dry)
    if not (a.type and a.slug and a.title):
        ap.print_help()
        print("\n要么给 --type/--slug/--title 新建，要么给 --register SLUG 登记。")
        return 1
    return create(a)


if __name__ == "__main__":
    sys.exit(main())
