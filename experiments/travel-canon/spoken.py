#!/usr/bin/env python3
"""Existing borders, level chosen by what travellers look up (#38): the fourth rule for Wikivoyage's tree.

    python3 experiments/travel-canon/spoken.py          # all working countries, a few seconds

Views: readers of the English Wikivoyage in November 2026 (cache/views_en.csv, from Wikimedia's monthly file of page views).

  1. The country is split if its typical part has `typical` days (typical.py), or by rule 2.
  2. A region is split if one of its parts is looked up at least `half` as often as the whole, or if it has more than `cap` days.
  3. A part stands by itself if it is looked up at least `half` as often as the whole; or has `typical` days; or has `floor`
     days and is looked up at least `some` as often as the whole (the last is not asked of the parts of a country: a country is
     looked up for other reasons). The others join the nearest, and the region carries all names.
  4. A town directly under a region is a part if what people built in it makes `typical` days."""
import collections
import csv
import json
import statistics
from pathlib import Path

import tree

HERE = Path(__file__).resolve().parent
PLAIN = {"half": 0.5, "cap": 150, "floor": 3, "typical": 12, "some": 0.25}


def views():
    path = HERE / "cache/views_en.csv"
    if not path.exists():
        n = collections.Counter()
        with (HERE / "cache/views_raw.txt").open(errors="replace") as f:
            for line in f:
                p = line.split(" ")
                if p[0] == "en.wikivoyage" and len(p) >= 5 and p[4].isdigit():
                    n[p[1].replace("_", " ")] += int(p[4])
        with path.open("w", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerows(sorted(n.items()))
    return collections.Counter({a: int(b) for a, b in csv.reader(path.open())})


def cut(t, seen, top, half, cap, floor, typical, some, country=True):
    """{(name, joined names ...): places}"""
    have = {c: list(t.places(c)) for c in t.parts[top] if t.middle(t.places(c))}
    regions = {c for c in have if t.rows[c]["kind"] == "region"}
    strong = {c: v for c, v in have.items() if
              (seen[c] >= half * seen[top] or t.days(v) >= typical or t.days(v) >= floor and (country or seen[c] >= some * seen[top]) if c in regions
               else t.rows[c]["kind"] == "city" and sum(t.built[p] for p in v) >= typical)}
    split = len(strong) > 1 and (max(seen[c] for c in strong) >= half * seen[top] or
                                 (statistics.geometric_mean([max(t.days(v), 0.1) for v in strong.values()]) >= typical if country else t.days(t.places(top)) > cap))
    if not split:
        return {(top,): list(t.places(top))}
    out = {}
    for c in sorted(strong):
        out.update(cut(t, seen, c, half, cap, floor, typical, some, False) if c in regions else {(c,): strong[c]})
    got, middle = {p for v in out.values() for p in v}, {k: t.middle(v) for k, v in out.items()}

    def nearest(places):
        m = t.middle(places)
        return min(middle, key=lambda k: (tree.km(m, middle[k]) if m and middle[k] else 0, k))

    add = collections.defaultdict(list)
    for c in sorted(regions - set(strong)):
        add[nearest(have[c])].append((c, [p for p in have[c] if p not in got]))
    taken = {p for v in add.values() for _, ps in v for p in ps}
    for p in t.places(top):
        if p not in got and p not in taken:
            out[nearest([p])].append(p)
    for k, more in add.items():
        out[(*k, *(c for c, _ in more))] = out.pop(k) + [p for _, ps in more for p in ps]
    return out


def main():
    t, seen, out = tree.Tree("sights"), views(), {}
    read = [{(r["division"], r["region"]): r["verdict"] for r in csv.DictReader((HERE / f"outputs/readings/reader{i}.csv").open())} for i in (1, 2)]
    for code, top in tree.COUNTRY.items():
        plain = cut(t, seen, top, **PLAIN)
        names = {" + ".join(k): v for k, v in plain.items()}
        old = {r: (v, read[1][d, r]) for (d, r), v in read[0].items() if d == {"IT": "Italy-A"}.get(code, code)}
        good = [r for r, v in old.items() if v == ("right", "right")]
        bad = [r for r, v in old.items() if v == ("wrong", "wrong")]
        out[code] = {"regions": len(plain), "kept together, apart": tree.measure(names, tree.guide_pairs(code, t, t.places(top))),
                     "right for both readers, still there": [len([r for r in good if r in names]), len(good)], "gone though right": [r for r in good if r not in names],
                     "wrong for both, still there": [r for r in bad if r in names],
                     "moved": {f"{k} {v * m:g}": [len(x), tree.kept(names, {' + '.join(a): b for a, b in x.items()})]
                               for k, v in PLAIN.items() for m in (.75, 1.25) for x in [cut(t, seen, top, **{**PLAIN, k: v * m})]},
                     "days": {k: round(t.days(v), 1) for k, v in sorted(names.items())}}
    (HERE / "outputs/spoken.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
    for c, r in out.items():
        print(c, *(f"{k}: {v}" for k, v in r.items() if k != "days"), sep="\n   ")
        print("   ", "; ".join(f"{k} {v:.0f}" for k, v in r["days"].items()))


if __name__ == "__main__":
    main()
