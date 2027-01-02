#!/usr/bin/env python3
"""Borders people already use, level chosen by contents (#38): Wikivoyage's tree of regions, cut where a trip's worth is.

    python3 experiments/travel-canon/tree.py            # all working countries, a few seconds
    python3 experiments/travel-canon/tree.py sights     # days from Wikidata's sights (sights.py) instead of Wikivoyage's listings

From the country down: a region is replaced by its parts if at least `share` of what there is to do in it lies in parts that
have `least` days each. Parts with less join the nearest sibling that has enough. Days: see contents(). No geometry yet: a
region is the set of its destinations. Because Wikivoyage is read here, only the other guides measure the result."""
import csv
import json
import math
import sys
from collections import defaultdict
from itertools import combinations
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
COUNTRY = {"IT": "Italy", "TH": "Thailand", "JP": "Japan", "NP": "Nepal", "TZ": "Tanzania", "RU": "Russia", "GB": "United Kingdom", "ID": "Indonesia"}


def km(a, b):
    return math.hypot((a[0] - b[0]) * 111.3 * math.cos(math.radians((a[1] + b[1]) / 2)), (a[1] - b[1]) * 111.2)


class Tree:
    def __init__(self, by="listings"):
        rows = {r["title"]: r for r in csv.DictReader((HERE / "cache/destinations.csv").open())}
        self.rows, self.parts = rows, defaultdict(list)
        for t, r in sorted(rows.items()):
            if r["part_of"] in rows and r["part_of"] != t and r["kind"] not in ("topic", "itinerary", "phrasebook", "diveguide"):
                self.parts[r["part_of"]].append(t)
        self.memo, self.by = {}, by
        self.worth = {t: (3 + 1.5 * int(r["see"]) + 3 * int(r["do"])) / 9 for t, r in rows.items()}
        if by == "sights":
            self.worth = dict.fromkeys(rows, 0.0)
            # a town or park whose point is more than 20 km from every point Wikidata gives it has no point (points.py)
            known, self.doubted = defaultdict(list), []
            for r in csv.DictReader((HERE / "cache/points.csv").open()):
                known[r["title"]].append((float(r["lon"]), float(r["lat"])))
            for t, r in rows.items():
                if r["lat"] and known[t] and r["kind"] in ("city", "park") and min(km((float(r["lon"]), float(r["lat"])), k) for k in known[t]) > 20:
                    self.doubted.append(t)
                    r["lat"] = r["lon"] = ""
            self.lost, self.built = defaultdict(float), defaultdict(float)
            for code, top in COUNTRY.items():
                spots = [(p, float(rows[p]["lon"]), float(rows[p]["lat"])) for p in self.places(top) if rows[p]["lat"]]
                x, y = np.array([a for _, a, _ in spots]), np.array([b for _, _, b in spots])
                for s in csv.DictReader((HERE / "cache/sights.csv").open()):
                    if s["country"] == code:
                        a, b = float(s["lon"]), float(s["lat"])
                        d = np.hypot((x - a) * 111.3 * math.cos(math.radians(b)), (y - b) * 111.2)
                        k = int(d.argmin())
                        if d[k] <= 500:                    # Siberia is wide; overseas land stays out
                            self.worth[spots[k][0]] += float(s["days"])
                            self.built[spots[k][0]] += float(s["days"]) * (s["kind"] == "built")
                        else:
                            self.lost[code] += float(s["days"])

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
        return sum(self.worth[p] for p in places)

    def middle(self, places):
        at = [(float(self.rows[p]["lon"]), float(self.rows[p]["lat"])) for p in places if self.rows[p]["lat"]]
        return (sum(a for a, _ in at) / len(at), sum(b for _, b in at) / len(at)) if at else None

    def cut(self, top, least, share):
        """{name: places}"""
        regions = [c for c in self.parts[top] if self.rows[c]["kind"] == "region"]
        if self.by == "sights":                                                # a town directly under a region can be a part of its own
            regions += [c for c in self.parts[top] if c not in regions and self.days(self.places(c)) >= least and self.middle(self.places(c))]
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


def merge_up(tree, top, least):
    """Second rule, one number. From the country down: the weakest part joins its nearest sibling until every part has `least`
    days; if two or more are left, the region is replaced by them, and each is looked at in the same way. A town that stands
    directly under a region is a part of its own if it has enough, and otherwise goes to the nearest part."""
    regions = [c for c in tree.parts[top] if tree.rows[c]["kind"] == "region"]
    parts, loose = {(c,): list(tree.places(c)) for c in regions if tree.middle(tree.places(c))}, []
    for c in tree.parts[top]:
        if c not in regions:
            got = tree.places(c)
            if tree.days(got) >= least and tree.middle(got):
                parts[c,] = list(got)
            else:
                loose += got
    if not parts:
        return {(top,): tree.places(top)}
    at = {c: tree.middle(v) for c, v in parts.items()}
    for p in loose:
        m = tree.middle([p])
        near = min(at, key=lambda c: (km(m, at[c]) if m else 0, c))
        parts[near].append(p)
    while len(parts) > 1:
        weak = min(parts, key=lambda c: (tree.days(parts[c]), c))
        if tree.days(parts[weak]) >= least:
            break
        m, own = tree.middle(parts[weak]), parts.pop(weak)
        near = min(parts, key=lambda c: (km(m, tree.middle(parts[c])), c))
        parts[tuple(sorted(near + weak))] = parts.pop(near) + own
    if len(parts) < 2:
        return {(top,): tree.places(top)}
    out = {}
    for names, places in sorted(parts.items()):
        down = merge_up(tree, names[0], least) if len(names) == 1 and tree.rows[names[0]]["kind"] == "region" else {}
        if len(down) < 2:
            out[names] = places
            continue
        have = {p for v in down.values() for p in v}
        for p in places:                                                       # the loose ones given to it above
            if p not in have:
                m = tree.middle([p])
                near = min(down, key=lambda c: (km(m, tree.middle(down[c])) if m else 0, c))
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
    by = sys.argv[1] if len(sys.argv) > 1 else "listings"
    tree, out = Tree(by), {}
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
        for least in (7.5, 10, 15, 20):
            plain = merge_up(tree, top, least)
            res[f"one number, {least} days"] = {
                "regions": len(plain), "kept together, apart": measure(plain, pairs),
                "moved": {f"least {v:g}": [len(m), kept(plain, m)] for v in (least * .75, least * 1.25) for m in [merge_up(tree, top, v)]},
                "names": [" + ".join(n) for n in sorted(plain)]}
        out[code] = res
    (HERE / f"outputs/tree{'' if by == 'listings' else '_' + by}.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
    for code, res in out.items():
        print(code, {k: v for k, v in res.items() if not isinstance(v, dict)})
        for k, v in res.items():
            if isinstance(v, dict):
                print("  ", k, v["regions"], v["kept together, apart"], v["moved"], "; ".join(v["names"])[:900] if k == "20 days" or k == "one number, 10 days" else "")


if __name__ == "__main__":
    main()
