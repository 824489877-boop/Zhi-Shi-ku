"""Verify the topic snapshot against its evidence and linked card files."""
from collections import Counter, defaultdict, deque
import json
from pathlib import Path

root = Path(__file__).resolve().parent
data = json.loads((root / "专题数据.json").read_text(encoding="utf-8"))

def index(rows):
    result = {row["id"]: row for row in rows}
    assert len(result) == len(rows), "存在重复 ID"
    return result

sources = index(data["sources"])
cards = index(data["nodes"])
claims = index(data["claims"])
relations = index(data["relations"])
evidence = index(data["evidence"])
seen = set()
neighbors = defaultdict(set)
for card in cards.values():
    path = root / card["path"]
    assert path.is_file(), path
    assert f"role: {card['role']}" in path.read_text(encoding="utf-8"), card["id"]
for row in relations.values():
    left, right = row["from"], row["to"]
    triple = (left, row["predicate"], right)
    assert left in cards and right in cards and left != right and triple not in seen, row["id"]
    assert row["id"] in (root / cards[left]["path"]).read_text(encoding="utf-8"), row["id"]
    seen.add(triple)
    neighbors[left].add(right)
    neighbors[right].add(left)
for c in claims.values():
    assert c["node"] in cards, c["id"]
    assert c["id"] in (root / cards[c["node"]]["path"]).read_text(encoding="utf-8"), c["id"]
used = set()
for item in [*claims.values(), *relations.values()]:
    assert item["evidence"], item["id"]
    for eid in item["evidence"]:
        e = evidence[eid]
        assert e["target"] == item["id"] and e["locator"], eid
        assert e["independence_group"] == sources[e["source"]]["independence_group"], eid
        used.add(eid)
assert used == set(evidence), "存在孤立证据"
assert {x["source"] for x in evidence.values()} == set(sources), "存在未使用的来源记录"

def shortest_path(start, end):
    queue = deque([(start,)])
    visited = {start}
    while queue:
        path = queue.popleft()
        if path[-1] == end:
            return path
        for neighbor in sorted(neighbors[path[-1]] - visited):
            visited.add(neighbor)
            queue.append((*path, neighbor))
    return ()

path = shortest_path("charles-robert-ashbee", "wiener-tea-service-1906")
assert path == ("charles-robert-ashbee", "guild-of-handicraft", "wiener-werkstatte", "wiener-tea-service-1906")
connected = sum(bool(shortest_path("john-ruskin", n)) for n in cards)
assert connected == len(cards), "本专题应构成一个可沿任意方向遍历的连通分量"
print(f"{len(cards)} 张卡 / {len(relations)} 条关系 / {len(claims)} 条陈述 / {len(evidence)} 条证据 / {len(sources)} 个来源")
print(dict(Counter(c["type"] for c in cards.values())))
print("跨国查询（允许逆向遍历）", " → ".join(cards[n]["title"] for n in path))
print("通过 ID、端点、卡片、证据引用与连通性检查。")
