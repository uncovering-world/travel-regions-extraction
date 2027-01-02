#!/usr/bin/env python3
"""Sixth rule: a part of another culture stands by itself, the rest stays one region (the owner's test of a region, README).

    python3 experiments/travel-canon/culture.py         # all working countries, a few seconds

  1. A country is split into its parts of `floor` days if the typical one has `typical` days; so is a region of more than `cap` days.
  2. Any other region: a part of `floor` days whose languages differ from those of all the rest by `other` or more stands by
     itself and is looked at in the same way. So does a part of `floor` days that shares no land with another part and is looked
     up at least `half` as often as the whole (Zanzibar). Everything else stays together under the region's own name.
  3. Only parts under `floor` days in a split by rule 1 join the nearest.

Languages: cache/asher_traditional.geojson, the Glottography project's digitisation of Asher & Moseley's Atlas of the World's
Languages (2007), CC BY 4.0 by its README; families: cache/glottolog_languoid.csv (Glottolog). A part has the languages of its
destinations, each destination sharing one between the polygons it stands in. Two languages are as near as the share of the way
from the family's root that they have in common. Language is one side of culture only: no religion, no dialects, no history."""
import csv
import json
import statistics
from collections import defaultdict
from pathlib import Path

import shapely

import spoken
import tree
import typical as water

HERE = Path(__file__).resolve().parent

# drawn without a code; without one a language would look unrelated to everything, its neighbours in the family included
CODE = {"Borneo Coastal Malay": "nucl1806", "Northwest Malay": "keda1251", "Coastal Malay": "patt1249", "Java Languages": "java1253"}


class Speech:
    def __init__(self, t):
        self.t = t
        features = json.loads((HERE / "cache/asher_traditional.geojson").read_text())["features"]
        self.name = [f["properties"] for f in features]
        # the same name stands with and without a code (Pak Tay): one language
        self.code = {}
        for p in self.name:
            if p.get("cldf:languageReference"):
                self.code.setdefault(p["name"], p["cldf:languageReference"])
        shapes = shapely.make_valid(shapely.from_geojson([json.dumps(f["geometry"]) for f in features]))
        self.parent = {r["id"]: r["parent_id"] for r in csv.DictReader((HERE / "cache/glottolog_languoid.csv").open())}
        at = [p for c in tree.COUNTRY.values() for p in t.places(c) if t.rows[p]["lat"]]
        points = shapely.points([(float(t.rows[p]["lon"]), float(t.rows[p]["lat"])) for p in at])
        self.at = defaultdict(set)
        # a town on the shore stands up to 0.1 degree beside a roughly drawn polygon
        store = shapely.STRtree(shapes)
        for i, j in store.query(points, predicate="intersects").T:
            self.at[at[i]].add(self.key(int(j)))
        rest = [i for i, p in enumerate(at) if p not in self.at]
        for i, j in store.query_nearest(points[rest], max_distance=0.1).T:
            self.at[at[rest[i]]].add(self.key(int(j)))

    def key(self, j):
        p = self.name[j]
        return p.get("cldf:languageReference") or self.code.get(p["name"]) or CODE.get(p["name"], p["name"])

    def way(self, code):
        out = []
        while code:
            out.append(code)
            code = self.parent.get(code)
        return out[::-1]

    def near(self, a, b):
        if a == b:
            return 1.0
        x, y = self.way(a), self.way(b)
        n = 0
        while n < min(len(x), len(y)) and x[n] == y[n]:
            n += 1
        return 2 * n / (len(x) + len(y))

    def of(self, places):
        out = defaultdict(float)
        for p in places:
            for k in self.at.get(p, ()):
                out[k] += 1 / len(self.at[p])
        n = sum(out.values())
        return {k: v / n for k, v in out.items()} if n else {}

    def apart(self, one, two):
        """0: the same languages; 1: nothing in common, not even the family."""
        a, b = self.of(one), self.of(two)
        if not a or not b:
            return None
        return 1 - (sum(v * max(self.near(k, m) for m in b) for k, v in a.items()) + sum(v * max(self.near(k, m) for m in a) for k, v in b.items())) / 2


PLAIN = {"other": 0.3, "floor": 3, "typical": 12, "cap": 150, "half": 0.5}


def cut(t, speech, sea, seen, top, other, floor, typical, cap, half, country=True):
    have = {c: list(t.places(c)) for c in t.parts[top] if t.middle(t.places(c))}
    regions = {c for c in have if t.rows[c]["kind"] == "region"}
    strong = {c for c in regions if t.days(have[c]) >= floor}
    strong |= {c for c in have if t.rows[c]["kind"] == "city" and sum(t.built[p] for p in have[c]) >= typical} if country or t.days(t.places(top)) > cap else set()
    every, out = list(t.places(top)), {}
    if len(strong) > 1 and (t.days(every) > cap or country and statistics.geometric_mean([t.days(have[c]) for c in strong]) >= typical):
        stand = strong
    else:
        stand = {c for c in strong if (speech.apart(have[c], [p for p in every if p not in set(have[c])]) or 0) >= other}
        lands = {c: sea.lands(have[c]) for c in regions}
        stand |= {c for c in strong & regions if seen[c] >= half * seen[top] and not any(lands[c] & lands[d] for d in regions if d != c)}
        rest = [p for p in every if not any(p in have[c] for c in stand)]
        if t.days(rest) >= floor or not stand:
            out[(top,)] = rest
    for c in sorted(stand):
        out.update(cut(t, speech, sea, seen, c, other, floor, typical, cap, half, False) if c in regions else {(c,): have[c]})
    got, middle = {p for v in out.values() for p in v}, {k: t.middle(v) for k, v in out.items()}

    def nearest(places):
        m = t.middle(places)
        return min(middle, key=lambda k: (tree.km(m, middle[k]) if m and middle[k] else 0, k))

    add = defaultdict(list)
    for c in sorted(regions - stand):
        left = [p for p in have[c] if p not in got]
        if left:
            add[nearest(have[c])].append((c, left))
            got |= set(left)
    for p in every:
        if p not in got:
            out[nearest([p])].append(p)
    for k, more in add.items():
        out[(*k, *(c for c, _ in more))] = out.pop(k) + [p for _, ps in more for p in ps]
    return out


def main():
    t = tree.Tree("sights")
    speech, seen, out = Speech(t), spoken.views(), {}
    verdicts = defaultdict(list)
    for i, decoy in ((1, "Italy-B"), (2, "Italy-B"), (3, "Italy-A"), (4, "Italy-A")):
        for r in csv.DictReader((HERE / f"outputs/readings/reader{i}.csv").open()):
            if r["division"] != decoy:
                verdicts["IT" if r["division"].startswith("Italy") else r["division"], r["region"]].append(r["verdict"])
    for code, top in tree.COUNTRY.items():
        sea = water.Cut(t, code)
        plain = {" + ".join(k): v for k, v in cut(t, speech, sea, seen, top, **PLAIN).items()}
        assert sorted(p for v in plain.values() for p in v) == sorted(t.places(top))
        known = {k: verdicts[code, k] for k in plain if (code, k) in verdicts}
        out[code] = {"regions": len(plain), "kept together, apart": tree.measure(plain, tree.guide_pairs(code, t, t.places(top))),
                     "read before under this name": {"all right": sum(set(v) == {"right"} for v in known.values()), "all wrong": [k for k, v in known.items() if set(v) == {"wrong"}],
                                                     "mixed": sum(len(set(v)) > 1 or set(v) == {"cannot tell"} for v in known.values())},
                     "moved": {f"{k} {v * m:g}": [len(x), tree.kept(plain, {" + ".join(a): b for a, b in x.items()})]
                               for k, v in PLAIN.items() for m in (.75, 1.25) for x in [cut(t, speech, sea, seen, top, **{**PLAIN, k: v * m})]},
                     "days": {k: round(t.days(v), 1) for k, v in sorted(plain.items())}}
    (HERE / "outputs/culture.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
    for c, r in out.items():
        print(c, *(f"{k}: {v}" for k, v in r.items() if k != "days"), sep="\n   ")
        print("   ", "; ".join(f"{k} {v:.0f}" for k, v in r["days"].items()))


if __name__ == "__main__":
    main()
