"""一次性核对：本批新增的跨卡关系，是否在对方卡里有配对的反向关系。

不属于管线（不改产物、不进门禁），只回答一个问题：
「双向配对」现在有机械保障，还是只是人写的时候注意了。
"""
import re
import sys
from pathlib import Path

ROOT = Path(r"C:/Users/Administrator/WorkBuddy/2026-11-27-00-38-20/my-agent-kds")
UNITS = ROOT / "step3/build/units"
SAMPLES = ROOT / "step3/build/samples"

INV = {
    "part_of": "contains", "contains": "part_of",
    "source_of": "derived_from", "derived_from": "source_of",
    "produced_at": "production_site_of", "production_site_of": "produced_at",
    "name_source_of": "named_after", "named_after": "name_source_of",
    "location_of": "located_at", "located_at": "location_of",
    "uses_procedure": "procedure_used_by", "procedure_used_by": "uses_procedure",
    "created_by": "creator_of", "creator_of": "created_by",
    "successor_of": "predecessor_of", "predecessor_of": "successor_of",
    "includes_unit": "part_of",
    "exemplified_by": "instantiates", "instantiates": "exemplified_by",
    "variant_of": "variant_of", "same_as": "same_as",
    "associated_work": "associated_work",
    "excavation_site_of": "excavated_at", "excavated_at": "excavation_site_of",
    # 第五批新增：人物—出版物、人物—术语/观念、发现者
    "author_of": "authored_by", "authored_by": "author_of",
    "discoverer_of": "discovered_by", "discovered_by": "discoverer_of",
    "introducer_of": "introduced_by", "introduced_by": "introducer_of",
}

ROW = re.compile(r"^\|\s*`([a-z_]+)`\s*\|\s*([^|]+)\|\s*([^|]*)\|\s*$")
PATH = re.compile(r"`([a-z]+/[a-z0-9.-]+\.md)`")

cards = {}
for p in list(UNITS.rglob("*.md")) + list(SAMPLES.glob("*.md")):
    cards[p] = p.read_text(encoding="utf-8")


def rels(text):
    """从「## 关系」节里抽 (谓词, 目标路径, 是否标待建)。"""
    out = []
    inside = False
    for ln in text.split("\n"):
        if ln.startswith("## "):
            inside = ln.strip() == "## 关系"
            continue
        if not inside:
            continue
        m = ROW.match(ln)
        if not m or m.group(1) == "方向与关系":
            continue
        pred, mid = m.group(1), m.group(2)
        for tgt in PATH.findall(mid):
            out.append((pred, tgt, "待建" in mid))
    return out


def find(tgt):
    for cand in (UNITS / tgt, SAMPLES / Path(tgt).name):
        if cand.exists():
            return cand
    return None


NEW = {
    "olduvai-gorge.md", "english-lake-district.md", "langdale-pike-axe-factory.md",
    "lascaux.md", "arnhem-land.md", "clay.md", "greenstone.md", "levallois.md",
    # 第四批
    "mode-1-to-mode-5.md", "three-age-system.md", "national-museum-of-denmark.md",
    "hunters-and-gatherers.md",
    # 第五批
    "leakey.md", "thomsen.md", "daniel-wilson.md", "mumford.md",
    "arnhem-land-aboriginal-artists.md", "transformations-of-man.md",
    "world-history-a-new-perspective.md", "world-history-roberts.md",
}

# 本批涉及的卡：新卡 + 被新卡指到的卡
focus = {p for p in cards if p.name in NEW}
edges = []
for p in sorted(focus):
    for pred, tgt, tb in rels(cards[p]):
        edges.append((p, pred, tgt, tb))

print(f"新卡 {len(focus)} 张，出边 {len(edges)} 条\n")
ok, nocard, pending, bad = [], [], [], []
for src, pred, tgt, tb in edges:
    dst = find(tgt)
    if dst is None:
        nocard.append((src, pred, tgt))
        continue
    inv = INV.get(pred)
    if inv is None:
        pending.append((src, pred, tgt, "无已知逆谓词"))
        continue
    back = [(q, t, tb2) for q, t, tb2 in rels(cards[dst]) if q == inv and Path(t).name == src.name]
    (ok if back else bad).append((src, pred, tgt, inv))

print(f"有反向配对 {len(ok)} 条")
for s, p, t, i in ok:
    print(f"  ✓ {s.name:30s} --{p}--> {t}  ⟲ {i}")
print(f"\n对方卡未建（无法核对） {len(nocard)} 条")
for s, p, t in nocard:
    print(f"  · {s.name:30s} --{p}--> {t}")
print(f"\n无已知逆谓词 {len(pending)} 条")
for s, p, t, why in pending:
    print(f"  ? {s.name:30s} --{p}--> {t}  ({why})")
print(f"\n【缺反向配对】{len(bad)} 条")
for s, p, t, i in bad:
    print(f"  ✗ {s.name:30s} --{p}--> {t}    对方缺 {i}")
