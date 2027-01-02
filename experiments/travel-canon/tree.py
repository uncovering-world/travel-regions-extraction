#!/usr/bin/env python3
"""Borders people already use, level chosen by contents (#38): Wikivoyage's tree of regions, cut where a trip's worth is.

    python3 experiments/travel-canon/tree.py            # all working countries, a few seconds

From the country down: a region is replaced by its parts if at least `share` of what there is to do in it lies in parts that
have `least` days each. Parts with less join the nearest sibling that has enough. Days: see contents(). No geometry yet: a
region is the set of its destinations. Because Wikivoyage is read here, only the other guides measure the result."""
import csv
import json
import math
from collections import defaultdict
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
COUNTRY = {"IT": "Italy", "TH": "Thailand", "JP": "Japan", "NP": "Nepal", "TZ": "Tanzania", "RU": "Russia", "GB": "United Kingdom", "ID": "Indonesia"}


def km(a, b):
    return math.hypot((a[0] - b[0]) * 111.3 * math.cos(math.radians((a[1] + b[1]) / 2)), (a[1] - b[1]) * 111.2)


class Tree:
    def __init__(self):
        rows = {r["title"]: r for r in csv.DictReader((HERE / "cache/destinations.csv").open())}
        self.rows, self.parts = rows, defaultdict(list)
        for t, r in sorted(rows.items()):
            if r["part_of"] in rows and r["part_of"] != t and r["kind"] not in ("topic", "itinerary", "phrasebook", "diveguide"):
                self.parts[r["part_of"]].append(t)
        self.memo = {}

    def places(self, t, seen=()):
        """Every destination at or under t, with days of things to do and point."""
        if t in self.memo:
            return self.memo[t]
        r = self.rows[t]
        own = [] if r["kind"] in ("region", "country", "continent") else [t]
        out = own + [p for c in self.parts[t] if c not in seen for p in self.places(c, (*seen, t))]
        self.memo[t] = out
        return out

    def days(self, places):
        return sum((3 + 1.5 * int(self.rows[p]["see"]) + 3 * int(self.rows[p]["do"])) / 9 for p in places)

    def middle(self, places):
        at = [(float(self.rows[p]["lon"]), float(self.rows[p]["lat"])) for p in places if self.rows[p]["lat"]]
        return (sum(a for a, _ in at) / len(at), sum(b for _, b in at) / len(at)) if at else None

    def cut(self, top, least, share):
        """{name: places}"""
        regions = [c for c in self.parts[top] if self.rows[c]["kind"] == "region"]
        loose = [p for c in self.parts[top] if c not in regions for p in self.places(c)]
        have = {c: self.places(c) for c in regions}
        enough = {c for c in regions if self.days(have[c]) >= least}
        total = self.days(self.places(top))
        if len(enough) < 2 or sum(self.days(have[c]) for c in enough) < share * total:
            return {top: self.places(top)}
        joined = defaultdict(list)
        for group in [have[c] for c in regions if c not in enough] + [[p] for p in loose]:
            m = self.middle(group)
            if m:
                joined[min(enough, key=lambda c: (km(m, self.middle(have[c]) or (999, 0)), c))] += group
        out = {}
        for c in sorted(enough):
            down = self.cut(c, least, share)
            if joined[c]:
                for p in joined[c]:
                    at = self.middle([p])
                    near = min(down, key=lambda d: (km(at, self.middle(down[d]) or (999, 0)) if at else 0, d))
                    down[near] = down[near] + [p]
            out.update(down)
        return out


def guide_pairs(country, tree, places):
    """Pairs of destinations by the guides that are not Wikivoyage: together in all that have both, or apart in all."""
    spots = [(p, (float(tree.rows[p]["lon"]), float(tree.rows[p]["lat"]))) for p in places if tree.rows[p]["lat"]]
    where = defaultdict(lambda: defaultdict(set))
    for r in csv.DictReader((HERE / "cache/guide_places.csv").open()):
        if r["country"] == country and not r["guide"].startswith("Wikivoyage") and r["lat"] and r["level"] == "1":
            p, d = min(((p, km(a, (float(r["lon"]), float(r["lat"])))) for p, a in spots), key=lambda x: (x[1], x[0]))
            if d <= 5:
                where[r["guide"]][p].add(r["region"])
    votes = defaultdict(set)
    for g in where.values():
        for a, b in combinations(sorted(p for p, v in g.items() if len(v) == 1), 2):
            votes[a, b].add(g[a] == g[b])
    return [p for p, v in votes.items() if v == {True}], [p for p, v in votes.items() if v == {False}]


def measure(cut, pairs):
    of = {p: k for k, v in cut.items() for p in v}
    both = [sum((of.get(a) == of.get(b)) == want for a, b in ps) / len(ps) if ps else None for ps, want in zip(pairs, (True, False))]
    return [None if b is None else round(b, 2) for b in both]


def kept(one, two):
    a, b = ({p: k for k, v in c.items() for p in v} for c in (one, two))
    both = either = 0
    for p, q in combinations(sorted(set(a) & set(b)), 2):
        s, t = a[p] == a[q], b[p] == b[q]
        both += s and t
        either += s or t
    return round(both / max(1, either), 2)


def main():
    tree, out = Tree(), {}
    for code, top in COUNTRY.items():
        pairs = guide_pairs(code, tree, tree.places(top))
        res = {"destinations": len(tree.places(top)), "days": round(tree.days(tree.places(top))), "pairs together, apart": [len(p) for p in pairs]}
        for least in (10, 20, 40):
            plain = tree.cut(top, least, 0.8)
            res[f"{least} days"] = {"regions": len(plain), "kept together, apart": measure(plain, pairs),
                                    "moved": {f"{k} {v:g}": [len(m), kept(plain, m)] for k, v, m in (
                                        ("least", least * .75, tree.cut(top, least * .75, .8)), ("least", least * 1.25, tree.cut(top, least * 1.25, .8)),
                                        ("share", .6, tree.cut(top, least, .6)), ("share", 1, tree.cut(top, least, 1)))},
                                    "names": sorted(plain)}
        out[code] = res
    (HERE / "outputs/tree.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
    for code, res in out.items():
        print(code, {k: v for k, v in res.items() if not isinstance(v, dict)})
        for k, v in res.items():
            if isinstance(v, dict):
                print("  ", k, v["regions"], v["kept together, apart"], v["moved"], "; ".join(v["names"])[:520] if k == "20 days" else "")


if __name__ == "__main__":
    main()
