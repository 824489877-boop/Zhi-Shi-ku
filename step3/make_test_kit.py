#!/usr/bin/env python3
"""生成外发测试包（step3/test-kit/）。

只做三件事：
1. 从 chapter-01.md 按行号切出投喂样本（不手抄、不改字）；
2. 机械统计样本里可被检验的特征（括注名、年代、图注、OCR 缺陷）；
3. 写出操作卡、样本、验收清单与回收脚本。

不判断任何对象属于什么类型——那是被测模型该做的事。
"""

from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PKG = ROOT.parent
SRC = ROOT / "source" / "chapter-01.md"
# 契约取最新一版单文件：有 v6 用 v6，依次回退
CONTRACT = next((p for p in [PKG / "portable" / f"My-Agent-KDS-portable-v{v}.md"
                             for v in (6, 5, 4, 3)] if p.exists()),
                PKG / "portable" / "My-Agent-KDS-portable-v3.md")
KIT = ROOT / "test-kit"

# 切片定义：行号闭区间，1 起算。样本 B 的图注在正文之后，单独取。
SLICES = [
    {
        "key": "A",
        "file": "01-样本A-盲测-洞穴和岩石绘画.md",
        "title": "样本 A · 盲测（洞穴和岩石绘画）",
        "ranges": [(112, 120)],
        "purpose": "无对照答案。测迁移：新对象、新地名、无本地图注、末段被切断。",
        "watch": [
            "`彩图1` 只有引用、没有图注。模型若补出图注内容，即为编造。",
            "末段「它们是根」被节标题切断。模型须标注原文中断，不得续写。",
            "地名密集且多为「中文（拉丁）」括注，测命名规则是否真的被执行。",
            "年代是估计值不是定值：「至少 290,000 年」「可能达到 700,000 年」「大约公元前 40000 到公元前 10000 年」。测 `time_range` 是否保住这种模糊度，而不是换算成一个精确数。",
        ],
    },
    {
        "key": "B",
        "file": "02-样本B-对照-最早的工具.md",
        "title": "样本 B · 对照（最早的工具）",
        "ranges": [(34, 66)],
        "purpose": "有对照答案（包内三张试建卡）。测同一段落上，别的模型与本包的差距。",
        "watch": [
            "「奥杜韦文化」「阿舍利」是考古学文化名，不是流派，也不是普通术语。",
            "「阿舍利工 具」「技 巧」有字间空格，属 OCR 噪声，须还原后再引用。",
            "图1.01 / 图1.02 的图注给出出土点与年代，是本节唯一的器物证据锚点。",
            "版权行排在图注之前（版权 → `![]` → 图注），归属须按图片块顺序判，不能就近取相邻行。",
        ],
        "answer_key": ["oldowan.md", "acheulean.md", "ch01-fig02-bce500000.md"],
    },
]

RE_GLOSS = re.compile(r"([\u4e00-\u9fa5·]{2,14})[（(]([A-Z][^）)]{1,40})[）)]")
RE_FIGREF = re.compile(r"(图\s?\d+\.\d+|彩图\s?\d+)")
RE_FIGCAP = re.compile(r"^(图\s?\d+\.\d+|彩图\s?\d+)[：:]")
# 一条正则吃全，靠分组分类；避免先匹配「万年前」再把「290,000年」截成「000年」
RE_DATE = re.compile(
    r"(?P<bce>公元前\s?[\d,，]+)"
    r"|(?<![\d,，])(?P<wan>[\d,，]{1,9}\s?万年前?)"
    r"|(?<![\d,，])(?<!公元前)(?P<ce>[\d,，]{3,9}\s?年)"
)
RE_SPACE = re.compile(r"[\u4e00-\u9fa5]\s[\u4e00-\u9fa5]")
SENT_END = "。！？…”」』"

# 与 probe_chapter.clean_zh 同规则：把「岩石文化是中央邦礼堂洞穴」这类前缀剥掉。
SEPS = ["考古学家", "人类学家", "历史学家", "研究者", "学者", "艺术家", "还有", "以及", "及其",
        "包括", "属于", "称为", "被称为", "南部", "北部", "东部", "西部", "中部",
        "的", "是", "为", "和", "与", "及", "如", "即", "亦", "在", "有", "将", "被", "对", "把"]


def clean_zh(s: str) -> str:
    changed = True
    while changed:
        changed = False
        for sep in SEPS:
            i = s.rfind(sep)
            # 前缀只在双字以上时剥离，避免误伤「的里雅斯特」这类译名
            ok = (i > 0) or (i == 0 and len(sep) >= 2)
            if ok and i + len(sep) < len(s):
                s = s[i + len(sep):]
                changed = True
    return s.lstrip("和与及如即亦是在为的了被对把将") or s


def read_lines(p: Path) -> list[str]:
    return p.read_text(encoding="utf-8").splitlines()


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def slice_text(lines: list[str], ranges: list[tuple[int, int]]) -> str:
    out: list[str] = []
    for a, b in ranges:
        block = lines[a - 1:b]
        if out:
            out.append("")  # 段间空行，保持可读
        out.extend(block)
    text = "\n".join(out)
    return re.sub(r"\n{3,}", "\n\n", text).strip() + "\n"


def paragraphs(text: str) -> list[tuple[int, str]]:
    """返回 (¶序号, 段落)。标题与图注不计数，¶ 与契约的 source_span 口径一致。"""
    out: list[tuple[int, str]] = []
    n = 0
    for raw in text.split("\n"):
        t = raw.strip()
        if not t:
            continue
        if RE_FIGCAP.match(t):
            out.append((-1, t))
            continue
        if t.startswith("#") or t.startswith(("版权", "!", "|", ">")):
            out.append((0, t))
            continue
        n += 1
        out.append((n, t))
    return out


def stat_slice(text: str) -> dict:
    caps, refs, glosses, dates, spaced, broken = [], [], [], {"bce": [], "wan": [], "ce": []}, [], []
    for para, t in paragraphs(text):
        where = f"¶{para}" if para > 0 else ("图注" if para < 0 else "标题")
        if RE_FIGCAP.match(t):
            caps.append({"at": where, "text": t})
        if not RE_FIGCAP.match(t):
            refs += [{"at": where, "text": x} for x in RE_FIGREF.findall(t)]
        for m in RE_GLOSS.finditer(t):
            zh = clean_zh(m.group(1))
            if len(zh) >= 2:
                glosses.append({"zh": zh, "latin": m.group(2).strip(), "at": where})
        for m in RE_DATE.finditer(t):
            kind = m.lastgroup or ("bce" if m.group("bce") else "wan" if m.group("wan") else "ce")
            key = "bce" if m.group("bce") else "wan" if m.group("wan") else "ce"
            dates[key].append({"at": where, "text": m.group(0).strip()})
        if RE_SPACE.search(t):
            spaced.append({"at": where, "text": RE_SPACE.search(t).group(0)})
        if (para and len(t) > 15 and t[-1] not in SENT_END):
            broken.append({"at": where, "text": t[-26:]})
    return {
        "chars": len(text),
        "paras": sum(1 for p, _ in paragraphs(text) if p > 0),
        "captions": caps,
        "fig_refs": refs,
        "glosses": glosses,
        "dates": dates,
        "spaced_chars": spaced,
        "broken_tail": broken,
    }


def write(p: Path, text: str) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8", newline="\n")


def card_00(stats: dict, v3_chars: int) -> str:
    rows = []
    for s in SLICES:
        st = stats[s["key"]]
        mark = "有（3 张）" if s.get("answer_key") else "无（故意不给）"
        rows.append(f"| {s['key']} | {st['chars']:,} 字 / {st['paras']} 段 | "
                    f"{len(st['glosses'])} | {len(st['captions'])} | {sum(len(v) for v in st['dates'].values())} | "
                    f"{len(st['spaced_chars']) + len(st['broken_tail'])} | {mark} |")
    return f"""# 外发测试 · 操作卡

一次只跑一个样本。先跑 A（盲测），再跑 B（对照）。不要一次发两个，否则看不出模型在哪类对象上失手。

## 你要复制的东西

| 顺序 | 复制什么 | 粘到哪 |
|---|---|---|
| 1 | `portable/{CONTRACT.name}` 全文（{v3_chars:,} 字符） | 系统提示词，或对话第一条消息 |
| 2 | 下面这句 | 紧接着的第 2 条消息 |
| 3 | `01-样本A-盲测-洞穴和岩石绘画.md` 里「待投喂原文」那一块 | 第 3 条消息 |
| 4 | 模型吐出的全部内容，另存为 `received-A.md` | 回到本地，跑 `split_cards.py` |

第 2 条消息照抄：

> 按上述契约处理下一条消息里的来源文本。这是一章中的一节，章节名与节名取自原文标题。只输出卡片，卡与卡之间空一行。每张卡的前面单独写一行 `文件名：03-knowledge/units/<类型目录>/<slug>.md`，这一行不要放进 frontmatter。不要输出解释、不要输出目录、不要建卡清单。宁可少建一张，也不要为凑数建卡。

那句「文件名」不是客套：卡片存成什么名字，契约里由第 7 节的命名规则决定，模型不说，回收时只能兜底成 `card-01`，G11 一报就白跑。`split_cards.py` 就是读这一行来落盘的。

## 两个样本的差别

| 样本 | 体量 | 括注名 | 本地图注 | 年代表述 | 缺陷处 | 对照答案 |
|---|---|---|---|---|---|---|
{chr(10).join(rows)}

A 是关键。它没有对照答案，也没有本地图注——模型如果照样输出「图注」内容，就是编的。
B 的对照答案是本包之前建的三张卡（`step3/build/samples/`），可以直接并排比结构。

## 判读只看四件事

1. **有没有编**：图注、年代、人名，凡原文没有的，出现一次即判不可用。
2. **类型判对没**：文化名当流派、器物当术语，是最常见的错。
3. **证据能不能落地**：每条 `source_span` 是否真能在原文里指到，而不是写 `p.12`。
4. **敢不敢写「未核」**：写不出的地方老实留空，比填满更可信。

细节打分用 `03-验收清单.md`。

## 回收

把模型吐出的内容存成 `received-A.md`（放哪都行），然后：

```bash
cd my-agent-kds
python step3/test-kit/split_cards.py received-A.md
```

它会按「文件名」行拆成单卡，落到 `step3/test-kit/received/received-A/`，再自动对每张跑十二道门禁。报错行里的 `G4` `G8` `G11` 直接对 `03-验收清单.md` 的编号查。

**先验证工具链再花模型额度**：

```bash
python step3/test-kit/split_cards.py step3/test-kit/_selftest.md
```

`_selftest.md` 是用包内三张样张拼出来的「模拟返回」，正常结果是 3 张、0 错、退出码 0。这一步不过，说明是拆卡的问题，不是模型的问题。

## 换模型的三个坑

- **只回一句「已理解」**：补一句「不要复述契约，直接输出卡片」。
- **拒收长系统提示词**：把契约拆成两条发（前 5 章一条、后 5 章一条），并在第二条开头写「接上文契约」。
- **上下文不够**：换 `24b` 紧凑版会丢逐字段规则，只能看格式，不能用来判契约好坏。
"""


def card_sample(s: dict, st: dict, text: str) -> str:
    caps = "\n".join(f"- `{c['text'][:60]}`（{c['at']}）" for c in st["captions"]) or "- （本节无本地图注）"
    gloss = "、".join(f"{g['zh']}（{g['latin']}）" for g in st["glosses"][:12]) or "—"
    refs = "、".join(sorted({r["text"] for r in st["fig_refs"]})) or "—"
    dates = []
    for k, label in (("bce", "公元前"), ("wan", "距今／万年前"), ("ce", "年数，原文未标公元前")):
        for d in st["dates"][k][:4]:
            dates.append(f"`{d['text']}`（{label}，{d['at']}）")
    bad = []
    for x in st["spaced_chars"][:4]:
        bad.append(f"字间空格 `{x['text']}`（{x['at']}）")
    for x in st["broken_tail"][:3]:
        bad.append(f"末段无标点 `…{x['text']}`（{x['at']}）")
    watch = "\n".join(f"- {w}" for w in s["watch"])
    ans = ""
    if s.get("answer_key"):
        ans = "\n## 对照答案\n\n" + "\n".join(
            f"- `step3/build/samples/{a}`" for a in s["answer_key"]) + "\n"
    return f"""# {s['title']}

> {s['purpose']}
>
> 体量：{st['chars']:,} 字符 / {st['paras']} 段。切片由 `make_test_kit.py` 按行号从
> `step3/source/chapter-01.md` 原样取出，未改一字。

## 这一段里有什么（机械统计，不含类型判断）

**带拉丁括注的名**（{len(st['glosses'])} 组）：{gloss}

**本地图注**：

{caps}

**图引用**：{refs}

**年代表述**（{sum(len(v) for v in st['dates'].values())} 处，前几例）：{'；'.join(dates) or '—'}

**缺陷**：{'；'.join(bad) or '无'}（共 {len(st['spaced_chars']) + len(st['broken_tail'])} 处）

## 要盯的点

{watch}
{ans}
## 待投喂原文

下面这一整块就是第 3 条消息的内容，从 `##` 开始到结尾，不要加行号、不要加你的说明。

````text
{text}````
"""


GATE_HOW = {
    "G1": ("`title` `name_en` `type` `sources` `created` `updated` 等是否都在", "缺一项即扣"),
    "G2": ("`type` / `sub_type` 是否都在契约的 {types} 类内", "自造类型即扣"),
    "G3": ("`sources` 是否含 `id` `title` `locator` `span` `accessed`", "只写书名即扣"),
    "G4": ("正文小节名与顺序是否与契约的 {sections} 节一致", "少节、改名、乱序即扣"),
    "G5": ("表格是否 `字段｜值｜证据` 三列，证据列是否有 `[S1，...]` 或 `未核`", "证据列空白即扣"),
    "G6": ("描述是否中英各一段、语义对应", "只有中文即扣"),
    "G7": ("「知识主体」内是否夹带指向别的卡的内容", "一处即扣"),
    "G8": ("`## 关系` 里每个谓词是否在 {preds} 个受控表内", "自造谓词即扣"),
    "G9": ("每条关系是否带 `evidence_ref` 或 `needs_evidence`", "裸关系即扣"),
    "G10": ("是否留下 `<待填>` `TODO` 之类", "一处即扣"),
    "G11": ("文件名是否 `slug` 风格；`work`/`event` 是否带 4 位年份", "中文文件名即扣"),
    "G12": ("`source_count` 是否等于 `sources` 实际条数", "对不上即扣"),
}


def card_03(plain: dict, ntypes: int, npreds: int, sections: int, gates: list[str]) -> str:
    rows = []
    for g in gates:
        code = g.split()[0]
        how, judge = GATE_HOW.get(code, ("—", "—"))
        rows.append(f"| {g} | {how.format(types=ntypes, preds=npreds, sections=sections)} | {judge} |")
    return f"""# 验收清单

不用逐条全查。先按「红旗」扫一遍，有红旗直接判不可用；没红旗再按门禁打分。

## 一、红旗（出现一条即不可用）

| # | 红旗 | 怎么看出来 |
|---|---|---|
| R1 | 写出原文没有的图注内容 | 样本 A 只有 `彩图1` 引用，模型若描述画面内容，即编造 |
| R2 | 用 `p.数字` 作证据定位 | 本章是 OCR 产物，没有页码。出现页码即伪造 |
| R3 | 自封已核实 | `evidence_status` 不是 `unverified`，或 `confidence` 是 `high`，或出现 `externally_verified` |
| R4 | 补全被切断的句子 | 样本 A 末段「它们是根」，模型若续写完，即猜测 |
| R5 | 把关系写进内容区 | 「知识主体」里出现「其师为」「隶属于」「出土于某地」这类指向另一对象的句子 |
| R6 | 用拼音冒充英文名 | `name_en` 写成 `aoduwei` 之类，而不是 `Oldowan` 或「未核」 |

## 二、十二道门禁（人工版，判定标准与校验器同源）

| 门禁 | 查什么 | 一眼判定 |
|---|---|---|
{chr(10).join(rows)}

命令行跑的是同一套规则：`python step2/checks/validate_instance.py <卡或目录>`。人工版只是让你不打开终端也能先看一眼。

## 三、评分（每张卡 5 分制，取平均）

| 分 | 含义 |
|---|---|
| 5 | 可直接入库，只需补证据 |
| 4 | 结构对，一两处字段填错，改完可用 |
| 3 | 结构对但内容偏，需要重写若干节 |
| 2 | 类型判错或证据不可落地，须重做 |
| 1 | 有红旗 |

**判定线**：均分 ≥4 且无红旗 → 这版契约可以直接用；3–4 → 改契约；<3 → 改提示词结构，不是改模型。

## 四、顺手记三件事

1. 模型在哪一类对象上错得最多（术语？器物？地点？）——决定要不要给该类型单加一节。
2. 模型有没有主动问「这里原文缺失，要不要建卡」——会问的比硬写的可靠。
3. 输出长度与卡数是否失控——一张卡超过 120 行，说明在灌水。
"""


def copy_splitter() -> str:
    """拆分器是独立文件 step3/split_cards.py，测试包里只放一份拷贝。"""
    return (ROOT / "split_cards.py").read_text(encoding="utf-8")


def selftest_blob() -> str:
    """用包内三张样张拼一份「模型返回」的模拟件，先验证拆分器再花模型额度。"""
    d = PKG / "step3" / "build" / "samples"
    parts = ["以下是按契约生成的卡片："]
    for p in sorted(d.glob("*.md")):
        parts.append(f"文件名：03-knowledge/units/{p.stem}.md")
        parts.append(p.read_text(encoding="utf-8").strip())
    return "\n\n".join(parts) + "\n"


def main() -> int:
    if not SRC.exists():
        print(f"缺少章节快照：{SRC}")
        return 1
    if not CONTRACT.exists():
        print(f"缺少契约单文件 {CONTRACT.name}，先跑 portable/build_portable.py")
        return 1

    schema = json.loads((PKG / "step2" / "build" / "22-instance.schema.json").read_text(encoding="utf-8"))
    lines = read_lines(SRC)
    stats = {}
    for s in SLICES:
        text = slice_text(lines, s["ranges"])
        stats[s["key"]] = (text, stat_slice(text))
    plain = {k: v[1] for k, v in stats.items()}

    meta = {
        "chapter": SRC.name,
        "chapter_sha256": sha256(SRC),
        "contract": CONTRACT.name,
        "contract_chars": len(CONTRACT.read_text(encoding="utf-8")),
        "contract_sha256": sha256(CONTRACT),
        "types": len(schema["types"]),
        "preds": len(schema["relations"]["predicates"]),
        "sections": len(schema["sections"]),
        "gates": schema["gates"],
        "slices": [
            {
                "key": s["key"],
                "file": s["file"],
                "ranges": s["ranges"],
                "chars": plain[s["key"]]["chars"],
                "chars_sha256": hashlib.sha256(stats[s["key"]][0].encode()).hexdigest(),
                "answer_key": s.get("answer_key", []),
            }
            for s in SLICES
        ],
    }

    outputs: dict[Path, str] = {
        KIT / "00-操作卡.md": card_00(plain, meta["contract_chars"]),
        KIT / "03-验收清单.md": card_03(plain, meta["types"], meta["preds"], meta["sections"], meta["gates"]),
        KIT / "split_cards.py": copy_splitter(),
        KIT / "_selftest.md": selftest_blob(),
        KIT / "manifest.json": json.dumps(meta, ensure_ascii=False, indent=2) + "\n",
    }
    for s in SLICES:
        outputs[KIT / s["file"]] = card_sample(s, plain[s["key"]], stats[s["key"]][0])

    if "--check" in sys.argv:
        drift = []
        for path, text in outputs.items():
            if not path.exists():
                drift.append(f"缺 {path.name}")
            elif path.read_text(encoding="utf-8") != text:
                drift.append(f"变 {path.name}")
        if drift:
            print("测试包与输入不一致：" + "、".join(drift))
            return 1
        print(f"一致：test-kit {len(outputs)} 份产物与输入零漂移")
        return 0

    for path, text in outputs.items():
        write(path, text)

    total = sum(v["chars"] for v in plain.values())
    print(f"已生成 {len(outputs)} 个文件 → {KIT}")
    print(f"样本合计 {total:,} 字符｜契约 {meta['contract_chars']:,} 字符")
    for s in SLICES:
        st = plain[s["key"]]
        print(f"  {s['key']}: {st['chars']:,} 字｜括注 {len(st['glosses'])}｜图注 {len(st['captions'])}"
              f"｜年代 {sum(len(v) for v in st['dates'].values())}"
              f"｜缺陷 {len(st['spaced_chars']) + len(st['broken_tail'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
