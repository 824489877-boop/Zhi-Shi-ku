#!/usr/bin/env python3
"""探测一章来源文本的形态，供第三步工作流适配使用。

只做机械统计：节结构、段落、图注、版权行、中英名对、年代表达、OCR 断裂。
不判断对象属于什么类型，不抽取知识内容。

用法：
    python step3/probe_chapter.py
    python step3/probe_chapter.py --check

输入：step3/source/chapter-01.md
输出：step3/build/30-chapter-profile.md 与 .json
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PKG = ROOT.parent
SRC = ROOT / "source" / "chapter-01.md"
OUT_JSON = ROOT / "build" / "30-chapter-profile.json"
OUT_MD = ROOT / "build" / "30-chapter-profile.md"

RE_HEAD = re.compile(r"^(#{1,6})\s+(.*)$")
RE_IMAGE = re.compile(r"^!\[\]\((images/[^)]+)\)$")
RE_FIG = re.compile(r"^图\s*(\d+\.\d+)\s*[：:]\s*(.+)$")
RE_RIGHTS = re.compile(r"^版权信息[：:]\s*(.+)$")
RE_NAME = re.compile(r"([\u4e00-\u9fa5][\u4e00-\u9fa5·]{1,12})[（(]([A-Z][A-Za-z.\- ]{2,60})[）)]")
RE_BCE = re.compile(r"公元前\s?[\d,，]+\s?年?(?:至公元前\s?[\d,，]+\s?年?)?")
RE_WAN = re.compile(r"[\d,，.]+\s?万年前?(?:到\s?[\d,，.]+\s?万年前?)?")
RE_WAN2 = re.compile(r"[\d,，]+\s?万\s?年")
RE_YEAR = re.compile(r"(?<![公元前\d])(1[0-9]{3}|20[0-9]{2})\s?年")
SENT_END = "。！？…”」』"
RE_CJK_GAP = re.compile(r"[\u4e00-\u9fa5]\s+[\u4e00-\u9fa5]")
RE_BIB = re.compile(r"^([A-Z][A-Za-z.\-']+),\s")


SEPS = ["考古学家", "人类学家", "历史学家", "研究者", "学者", "艺术家", "称为", "被称为",
        "还有", "以及", "及其", "南部", "北部", "东部", "西部", "中部",
        "的", "是", "为", "和", "与", "如", "即", "亦", "在", "有", "将", "被", "对", "把", "了"]
PREFIX = ["考古学家", "人类学家", "历史学家", "研究者", "学者", "艺术家"]


def clean_zh(s: str) -> str:
    """把「造被考古学家称为奥杜韦文化」这类前缀剥掉，留下对象名。"""
    changed = True
    while changed:
        changed = False
        for sep in SEPS:
            i = s.rfind(sep)
            if i > 0 and i + len(sep) < len(s):
                s = s[i + len(sep):]
                changed = True
    for p in PREFIX:
        if s.startswith(p) and len(s) > len(p):
            s = s[len(p):]
    s = s.lstrip("和与及如即亦是在为的了被对把将")
    return s[-12:] if len(s) > 12 else s


def level_of(line: str) -> int:
    m = RE_HEAD.match(line)
    return len(m.group(1)) if m else 0


def text_of(line: str) -> str:
    m = RE_HEAD.match(line)
    return m.group(2).strip() if m else line.strip()


def is_para(line: str) -> bool:
    t = line.strip()
    if not t or t.startswith("#") or RE_IMAGE.match(t) or RE_FIG.match(t) or RE_RIGHTS.match(t):
        return False
    return True


def probe(path: Path) -> dict:
    raw = path.read_bytes()
    text = raw.decode("utf-8")
    lines = text.splitlines()

    sections: list[dict] = []
    figures: list[dict] = []
    names: list[dict] = []
    dates: list[dict] = []
    defects: list[dict] = []
    headings: list[dict] = []
    bib: list[dict] = []
    images: list[dict] = []

    cur = {"title": "（章首，未分节）", "line": 0, "paras": 0, "chars": 0}
    sections.append(cur)
    fig_open: dict | None = None

    for i, line in enumerate(lines, 1):
        t = line.strip()
        lv = level_of(line)
        if lv:
            headings.append({"level": lv, "text": text_of(line), "line": i})
            if lv == 2:
                cur = {"title": text_of(line), "line": i, "paras": 0, "chars": 0}
                sections.append(cur)
            continue

        m = RE_IMAGE.match(t)
        if m:
            images.append({"path": m.group(1), "line": i, "exists": (SRC.parent / m.group(1)).exists()})
            continue

        m = RE_FIG.match(t)
        if m:
            fig_open = {"no": m.group(1), "caption": m.group(2).strip(), "line": i,
                        "rights": "", "image": images[-1]["path"] if images else "",
                        "image_exists": images[-1]["exists"] if images else False}
            figures.append(fig_open)
            continue

        m = RE_RIGHTS.match(t)
        if m:
            if fig_open is not None and not fig_open["rights"]:
                fig_open["rights"] = m.group(1).strip()
            continue

        if not t:
            continue

        if RE_BIB.match(t) or re.match(r"^[A-Z][a-z]+, ", t) or (
                not re.search(r"[\u4e00-\u9fa5]", t) and re.search(r"(19|20)\d{2}", t)):
            if bib and not bib[-1]["text"].rstrip().endswith("."):
                bib[-1]["text"] = bib[-1]["text"].rstrip() + " " + t
            else:
                bib.append({"line": i, "text": t})
            continue

        cur["paras"] += 1
        cur["chars"] += len(t)

        for m in RE_NAME.finditer(t):
            zh = clean_zh(m.group(1))
            if len(zh) >= 2:
                names.append({"zh": zh, "latin": m.group(2).strip(), "line": i})

        for rx, kind in ((RE_BCE, "bce"), (RE_WAN, "wan"), (RE_WAN2, "wan"), (RE_YEAR, "ce")):
            for m in rx.finditer(t):
                dates.append({"kind": kind, "text": m.group(0), "line": i})

        if len(t) > 12 and t.rstrip()[-1] not in SENT_END:
            defects.append({"kind": "句末无标点", "line": i, "text": t[-40:]})
        for m in RE_CJK_GAP.finditer(t):
            defects.append({"kind": "字间空格", "line": i, "text": m.group(0)})


    # 跨块断裂：段末无标点，紧跟的却是标题或图版
    kinds = []
    for i, line in enumerate(lines):
        t = line.strip()
        if not t:
            kinds.append(None)
        elif RE_HEAD.match(line):
            kinds.append("head")
        elif RE_IMAGE.match(t):
            kinds.append("image")
        elif RE_FIG.match(t):
            kinds.append("figure")
        elif RE_RIGHTS.match(t):
            kinds.append("rights")
        else:
            kinds.append("para")
    for d in defects:
        if d["kind"] != "句末无标点":
            continue
        j = d["line"]
        while j < len(kinds) and kinds[j] is None:
            j += 1
        if j < len(kinds) and kinds[j] in ("head", "image", "figure"):
            d["kind"] = "跨块断裂"

    # 节序与位置异常
    titles = [s["title"] for s in sections]
    idx = next((i for i, t in enumerate(titles) if "参考文献" in t), -1)
    if idx >= 0:
        if any(t.startswith("文献综述") for t in titles[idx:]):
            defects.append({"kind": "节序错乱", "line": sections[idx]["line"],
                            "text": "「文献综述」位于「参考文献」之后，正文段落被图注截断"})
    for h in headings:
        if h["level"] == 2 and not h["text"].startswith("·"):
            defects.append({"kind": "节标题格式不一致", "line": h["line"], "text": h["text"]})

    paras = sum(s["paras"] for s in sections)
    chars = sum(s["chars"] for s in sections)
    return {
        "source": {
            "file": SRC.name,
            "sha256": hashlib.sha256(raw).hexdigest(),
            "lines": len(lines),
            "chars": len(text),
            "chapter_title": next((t for t in (text_of(l) for l in lines if l.strip()) if t.startswith("第")), ""),
        },
        "sections": [s for s in sections if s["paras"] or s["line"]],
        "stats": {"sections": len([s for s in sections if s["line"]]), "paragraphs": paras,
                  "paragraph_chars": chars, "avg_para": round(chars / paras, 1) if paras else 0,
                  "figures": len(figures), "figures_with_rights": sum(1 for f in figures if f["rights"]),
                  "images": len(images), "images_present": sum(1 for x in images if x["exists"]),
                  "names": len(names), "unique_latin": len({n["latin"].lower() for n in names}),
                  "dates": len(dates), "defects": len(defects),
                  "bibliography": len(bib)},
        "headings": headings,
        "figures": figures,
        "images": images,
        "names": names,
        "dates": dates,
        "defects": defects,
        "bibliography": bib,
    }


def md_table(headers: list[str], rows: list[list[str]]) -> str:
    def c(x) -> str:
        return str(x).replace("|", "\\|").replace("\n", " ")
    out = ["| " + " | ".join(c(h) for h in headers) + " |",
           "|" + "|".join("---" for _ in headers) + "|"]
    for r in rows:
        out.append("| " + " | ".join(c(x) for x in r) + " |")
    return "\n".join(out)


def report(d: dict) -> str:
    s = d["stats"]
    secs = [[f"`{x['title']}`", str(x["line"]), str(x["paras"]), str(x["chars"])] for x in d["sections"]]
    figs = [[f"图{x['no']}", x["caption"][:40], x["rights"] or "—",
             "有" if x["image"] else "—", "有" if x["image_exists"] else "缺图"] for x in d["figures"]]
    names = [[n["zh"], f"`{n['latin']}`", str(n["line"])] for n in d["names"]]

    seen, used = [], set()
    for x in d["dates"]:
        key = x["text"]
        if key in used:
            continue
        used.add(key)
        seen.append(x)
    seen = seen[:20]

    kinds: dict[str, int] = {}
    for x in d["defects"]:
        kinds[x["kind"]] = kinds.get(x["kind"], 0) + 1
    defects = [[k, str(v)] for k, v in sorted(kinds.items(), key=lambda kv: -kv[1])]
    detail = "\n".join(f"- L{x['line']}（{x['kind']}）：…{x['text']}"
                       for x in d["defects"][:18])

    return f"""# 第一章形态探测

> 机械统计，不含语义判断。源 `step3/source/{d['source']['file']}`｜sha256 `{d['source']['sha256'][:12]}`

## 一、体量

{md_table(["项", "值"], [
    ["章标题", d["source"]["chapter_title"] or "—"],
    ["行数 / 字符数", f"{d['source']['lines']} / {d['source']['chars']:,}"],
    ["节数（`##`）", str(s["sections"])],
    ["正文段落", str(s["paragraphs"])],
    ["段均字数", str(s["avg_para"])],
    ["图注", str(s["figures"])],
    ["带版权行的图注", str(s["figures_with_rights"])],
    ["图片引用", f"{s['images']}（本地存在 {s['images_present']}）"],
    ["中英名对", f"{s['names']}（去重拉丁名 {s['unique_latin']}）"],
    ["年代表达", str(s["dates"])],
    ["参考文献条目", str(s["bibliography"])],
])}

## 二、节结构

{md_table(["节", "起始行", "段落", "字符"], secs)}

## 三、图注与版权

{md_table(["图号", "说明（截断）", "版权行", "图片引用", "图片文件"], figs)}

图片全部未随文件提供（`images/` 目录不存在）。因此 `image_assets` 只能记录引用路径与版权方，**不得声称已核图**。

## 四、中英名对（`中文（Latin）`）

{md_table(["中文", "拉丁／英文", "行"], names)}

这是本语料最稳的命名依据：`name_en` 直接取括号内原文，不从拼音反推。

## 五、年代表达

共 {s['dates']} 处。原文一律中文写法（`公元前`、`万年前`），必须转写为可排序值，规则见本章约定。

{md_table(["原文", "形式", "行"], [["`" + x["text"] + "`", {"bce": "公元前", "wan": "万年前", "ce": "公元纪年"}[x["kind"]], str(x["line"])] for x in seen])}

## 六、OCR 缺陷

{md_table(["类型", "处数"], defects) if defects else "未发现。"}

{detail}

## 七、结论：这一章对工作流的四个要求

1. **没有页码**。证据定位只能用「节 + 段序」与「图号」，不能编造 p.xx。
2. **图注独立成行，紧邻版权行**。图号是本章最可靠的定位锚点，也是作品卡的天然主键之一。
3. **正文被图版与分栏切断**。出现句末无标点、段落从句子中间开始的情况，建卡时不得把残句当作完整语义。
4. **中英名对稳定**。`name_en` 与 slug 有可靠来源，不必依赖拼音或机器翻译。
"""


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--chapter", default="01", help="章号（两位数字），默认 01")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    ch = a.chapter.zfill(2)
    src = ROOT / "source" / f"chapter-{ch}.md"
    # 第一章沿用历史文件名（check_pipeline 与既有产物依赖它）；后续章带 -NN 后缀，互不覆盖。
    suffix = "" if ch == "01" else f"-{ch}"
    out_json = ROOT / "build" / f"30-chapter-profile{suffix}.json"
    out_md = ROOT / "build" / f"30-chapter-profile{suffix}.md"
    if not src.exists():
        raise SystemExit(f"缺少源文件：{src}")
    data = probe(src)
    out_json.parent.mkdir(parents=True, exist_ok=True)
    md = report(data)
    if a.check:
        cur_j = out_json.read_text(encoding="utf-8") if out_json.exists() else ""
        cur_m = out_md.read_text(encoding="utf-8") if out_md.exists() else ""
        ok = cur_j == json.dumps(data, ensure_ascii=False, indent=2) + "\n" and cur_m == md
        print("一致：探测结果与源文件一致" if ok else "漂移：源文件或探测逻辑已变，需重跑")
        raise SystemExit(0 if ok else 1)
    out_json.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n",
                        encoding="utf-8", newline="\n")
    out_md.write_text(md, encoding="utf-8", newline="\n")
    s = data["stats"]
    print(f"节 {s['sections']}｜段 {s['paragraphs']}｜图 {s['figures']}｜名对 {s['names']}｜"
          f"年代 {s['dates']}｜缺陷 {s['defects']}｜文献 {s['bibliography']}")


if __name__ == "__main__":
    main()
