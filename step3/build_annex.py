#!/usr/bin/env python3
"""生成「本章来源约定」附录，并作为第 10 章并入单文件复制版。

读取：
    step3/build/30-chapter-profile.json   探测结果（机械统计）
    step3/chapter-rules.json              本章裁决（证据定位、命名、类型/谓词缺口、OCR 陷阱）
    catalog/types.json                    子类与字段中文名
    catalog/predicates-domain.json        补充谓词中文名与反向

输出：
    step3/build/31-chapter-annex.md       附录正文（以 `## 10` 起头，可直接接在契约后）

用法：
    python step3/build_annex.py
    python step3/build_annex.py --check
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PKG = ROOT.parent
PROFILE = ROOT / "build" / "30-chapter-profile.json"
RULES = ROOT / "chapter-rules.json"
OUT = ROOT / "build" / "31-chapter-annex.md"


def load(p: Path) -> dict:
    return json.loads(p.read_text(encoding="utf-8"))


def table(headers: list[str], rows: list[list[str]]) -> str:
    def c(x) -> str:
        return str(x).replace("|", "\\|").replace("\n", " ").strip()
    out = ["| " + " | ".join(c(h) for h in headers) + " |",
           "|" + "|".join("---" for _ in headers) + "|"]
    for r in rows:
        out.append("| " + " | ".join(c(x) for x in r) + " |")
    return "\n".join(out)


def build() -> str:
    prof = load(PROFILE)
    rules = load(RULES)
    types = load(PKG / "catalog" / "types.json")["types"]
    preds = {p["id"]: p for p in load(PKG / "catalog" / "predicates-domain.json")["predicates"]}
    by = {t["id"]: t for t in types}
    st = prof["stats"]
    ch = rules["chapter"]

    # 类型落位：把 "type/subtype：a、b、c" 解析成表
    rows = []
    for line in rules["scope"]["build"]:
        head, _, items = line.partition("：")
        tid, _, sub = head.partition("/")
        zh_t = by.get(tid, {}).get("zh", tid)
        zh_s = next((s["zh"] for s in by.get(tid, {}).get("sub_types", []) if s["id"] == sub), sub or "—")
        rows.append([f"`{tid}`" + (f" / `{sub}`" if sub else ""), f"{zh_t}" + (f"·{zh_s}" if sub else ""), items])

    gap_types = [[g["decision"], g["evidence"], g["reason"]] for g in rules["type_gaps"]]
    gap_fields = [[g["decision"], g["evidence"], g["reason"]] for g in rules["field_gaps"]]
    gap_preds = [[f"`{g['id']}`", preds.get(g["id"], {}).get("zh", ""),
                  f"`{preds.get(g['id'], {}).get('inverse', '')}`", g["evidence"]]
                 for g in rules["predicate_gaps"]]

    spans = [[f"`{s['form']}`", s["use"], f"`{s['example']}`"] for s in rules["evidence"]["span_forms"]]
    cautions = [[c["kind"], "、".join(f"L{x}" for x in c["lines"]), c["note"]] for c in rules["ocr_cautions"]]

    figs = [[f"图{f['no']}", f["caption"], f["rights"] or "无版权行",
             "有" if f["image_exists"] else "引用存在、文件缺失"] for f in prof["figures"]]
    sample = "、".join(f"{n['zh']}（{n['latin']}）" for n in prof["names"][:4])
    bib = "\n".join(f"- {b['text']}" for b in prof["bibliography"])

    n_sub = len(rules["type_gaps"])
    n_field = len(rules["field_gaps"])
    n_pred = len(rules["predicate_gaps"]) * 2

    return f"""## 10 本章来源约定与建卡范围（{ch['title']}）

> 本章语料与前面的通用契约有三处不同：**没有页码**、**图注即证据锚点**、**正文被图版切断**。
> 下列约定优先于通用契约；两者冲突时按本章执行。

### 10.1 本章来源

{table(["项", "值"], [
    ["章", ch["title"]],
    ["来源", f"`{ch['file']}`（{ch['origin']}）"],
    ["指纹", f"`{prof['source']['sha256'][:16]}`"],
    ["体量", f"{prof['source']['lines']} 行 / {prof['source']['chars']:,} 字符"],
    ["节 / 段", f"{st['sections']} 节 / {st['paragraphs']} 段（段均 {st['avg_para']} 字）"],
    ["图注", f"{st['figures']} 条（带版权行 {st['figures_with_rights']} 条）"],
    ["图片文件", f"{st['images']} 处引用，本地存在 {st['images_present']} 处"],
    ["中英名对", f"{st['names']} 组"],
    ["年代表达", f"{st['dates']} 处"],
    ["参考文献", f"{st['bibliography']} 条"],
])}

**图片全部缺失**。`images/` 目录未随文件提供，所有引用都指向不存在的文件。因此：

- `image_assets` 只写路径、图号与版权方，并注明「未见图像」；
- 不得描述画面内容、色彩、构图——那是未见于来源的推断；
- 图注文字可以引用，因为图注是文本。

### 10.2 证据定位（本章最关键的一条）

本章**没有页码**。`source_span` 只用下面三种形式：

{table(["形式", "用于", "示例"], spans)}

{rules['evidence']['forbidden']}。宁可写「§最早的工具 ¶4」，也不要为了看起来规范而编一个 p.45。

### 10.3 命名

- **首选**：源内括注拉丁名直接作 `name_en` 与 slug。本章共 {st['names']} 组括注，前四组是 {sample} 等（完整表见 `30-chapter-profile.md`）。
- **公元前**：{rules['naming']['bce']}。
- **万年前换算**：{rules['naming']['wan_to_bce']}。
- **无括注拉丁名**：{rules['naming']['no_latin']}。
- {rules['naming']['no_pinyin']}。

### 10.4 本章会出现的类型与落位

{table(["类型", "中文", "本章对象"], rows)}

本章新增 {n_sub} 个子类，起因都写在下面（不是先设类型再找例子，而是先有对象再补位）：

{table(["决定", "依据", "理由"], gap_types)}

另新增 {n_field} 个字段：

{table(["决定", "依据", "理由"], gap_fields)}

### 10.5 字段写法

- `date`：区间写 `公元前 500000–300000`，约数前置「约」，保留来源精度；不换算成公元纪元，不改写为单一年份。
- `image_assets`：`{{path, figure, rights, seen: false}}`。`seen` 必须为 `false`，直到真看到图。
- `time_range`（term 新增）：时期名与考古学文化必写；普通术语不适用时整条不出现。
- `attribution_status`：本章绝大多数石器无作者，写 `unknown`，不写 `anonymous` 冒充已判定。

### 10.6 本章用到的补充谓词

共 {n_pred} 个（{len(rules['predicate_gaps'])} 对）：

{table(["谓词", "中文", "反向", "本章依据"], gap_preds)}

这些谓词只在卡上能指出具体依据时才用。`named_after` 不要拿来代替「相关」：它要求来源明写「得名于」。

### 10.7 OCR 陷阱（逐条处置）

{table(["类型", "行", "处置"], cautions)}

通用原则：**残句不是语义**。句子被切断时，只引用确有的部分，不补写、不猜测、不把两段话合成来源没说过的一句。

### 10.8 建卡顺序

{"".join(f"{i}. {x}" + chr(10) for i, x in enumerate(rules['delivery_order'], 1))}
先建上层（时期、文化），后建下层（器物），否则关系会大面积悬空。

### 10.9 本章图注清单（候选，不是结论）

{table(["图号", "图注（原文）", "版权", "图像"], figs)}

### 10.10 本章参考文献（可直接作 publication 的来源锚点）

{bib}

这些条目只有书目信息，没有内容。按契约建 `publication` 卡时，「内容与论证」「接受与研究」两节应整节省略，不得用书名推测论点。
"""


def main() -> None:
    text = build()
    if "--check" in sys.argv:
        cur = OUT.read_text(encoding="utf-8") if OUT.exists() else ""
        ok = cur == text
        print("一致：附录与裁决文件一致" if ok else "漂移：裁决文件或探测结果已变，需重跑")
        raise SystemExit(0 if ok else 1)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(text, encoding="utf-8", newline="\n")
    print(f"写出 {OUT.relative_to(PKG)}  {len(text):,} 字符  {text.count(chr(10))} 行")


if __name__ == "__main__":
    main()
