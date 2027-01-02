#!/usr/bin/env python3
"""Existing borders, level chosen by the typical part (#38): the third rule for Wikivoyage's tree, days from Wikidata's sights.

    GADM_GPKG=<gadm_410.gpkg> python3 experiments/travel-canon/typical.py [code ...]

From the country down. A part counts if it has `floor` days. A region is split if the typical part that counts (the geometric
mean, so that one rich city does not decide for all) has `typical` days. Each part that counts then stands by itself and is
looked at in the same way; the others join the nearest. A town directly under a region is a part if what people built in it makes
`typical` days: the mountains around a village do not make it one.
If a region is not split, a part that counts and shares no land with any other part is taken out all the same."""
import json
import statistics
import sys
from pathlib import Path

import shapely

import first_look
import tree

HERE = Path(__file__).resolve().parent
AREAS = {"IT": ("ITA", 3), "TH": ("THA", 2), "JP": ("JPN", 2), "NP": ("NPL", 3), "TZ": ("TZA", 2), "RU": ("RUS", 2), "GB": ("GBR", 2), "ID": ("IDN", 2)}
MEANS = {"geometric": statistics.geometric_mean, "mean": statistics.mean, "median": statistics.median}


class Cut:
    def __init__(self, t, code):
        self.t, self.top = t, tree.COUNTRY[code]
        whole = shapely.union_all(shapely.buffer([r[3] for r in first_look.areas(*AREAS[code])], 0.002, quad_segs=1))
        pieces = [p for p in shapely.get_parts(whole)]
        at = [p for p in t.places(self.top) if t.rows[p]["lat"]]
        points = shapely.points([(float(t.rows[p]["lon"]), float(t.rows[p]["lat"])) for p in at])
        self.land = {at[i]: int(j) for i, j in shapely.STRtree(pieces).query_nearest(points, all_matches=False).T}

    def lands(self, places):
        """The pieces of land its destinations stand on."""
        return {self.land[p] for p in places if p in self.land}

    def __call__(self, typical=12, floor=3, mean="geometric", water=True, top=None):
        t, top = self.t, top or self.top
        have = {c: list(t.places(c)) for c in t.parts[top] if t.middle(t.places(c))}
        regions = {c for c in have if t.rows[c]["kind"] == "region"}
        have = {c: v for c, v in have.items() if (t.days(v) >= floor if c in regions else
                                                  t.rows[c]["kind"] == "city" and sum(t.built[p] for p in v) >= typical)}
        if not have:
            return {top: list(t.places(top))}
        if len(have) < 2 or MEANS[mean]([t.days(v) for v in have.values()]) < typical:
            lands = {c: self.lands(v) for c, v in have.items() if c in regions}
            have = {c: have[c] for c in lands if water and len(lands) > 1 and not any(lands[c] & lands[d] for d in lands if d != c)}
            rest = [p for p in t.places(top) if not any(p in v for v in have.values())]
            if not have or t.days(rest) < floor:
                return {top: list(t.places(top))}
            out = {top: rest}
        else:
            out = {}
        for c in sorted(have):
            out.update(self(typical, floor, mean, water, c) if c in regions else {c: have[c]})
        got, middle = {p for v in out.values() for p in v}, {k: t.middle(v) for k, v in out.items()}
        for p in t.places(top):
            if p not in got:
                m = t.middle([p])
                out[min(middle, key=lambda k: (tree.km(m, middle[k]) if m and middle[k] else 0, k))].append(p)
        return out


def main(codes):
    t = tree.Tree("sights")
    for code in codes:
        cut, out = Cut(t, code), {}
        pairs = tree.guide_pairs(code, t, t.places(cut.top))
        for mean in MEANS:
            plain = cut(mean=mean)
            out[mean] = {"regions": len(plain), "kept together, apart": tree.measure(plain, pairs), "without the rule of water": len(cut(mean=mean, water=False)),
                         "moved": {f"{k} {v:g}": [len(m), tree.kept(plain, m)] for k, v in (("typical", 9), ("typical", 15), ("floor", 2.25), ("floor", 3.75))
                                   for m in [cut(mean=mean, **{k: v})]},
                         "days": {k: round(t.days(v), 1) for k, v in sorted(plain.items())}}
        (HERE / f"outputs/typical_{code.lower()}.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
        for mean, r in out.items():
            print(code, mean, r["regions"], r["kept together, apart"], "no water", r["without the rule of water"], r["moved"])
        print("    ", "; ".join(f"{k} {v:.0f}" for k, v in out["geometric"]["days"].items()), flush=True)


if __name__ == "__main__":
    main(sys.argv[1:] or list(tree.COUNTRY))
