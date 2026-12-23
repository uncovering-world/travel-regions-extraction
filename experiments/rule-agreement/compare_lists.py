#!/usr/bin/env python3
"""Which places of one list found from nothing are not in the other?

    python3 experiments/rule-agreement/compare_lists.py answers/places2_g_places.csv answers/places2_h_places.csv 6

The last argument is the number of the question about entry rules in that version of the guide. Two places match if they
share a word of their names and lie within 800 km (or one has no point), or lie within 15 km. So the figures are close, not exact.
"""
import sys

from compare_places import HERE, km, read, words


def at(p):
    try:
        return float(p["lat"]), float(p["lon"])
    except ValueError:
        return None


def missing(a, b):
    out = []
    for p in a:
        for q in b:
            known = at(p) and at(q)
            d = km(at(p), at(q)) if known else None
            if (words(p["name"]) & words(q["name"]) and (d is None or d < 800)) or (d is not None and d < 15):
                break
        else:
            out.append(p)
    return out


a, b, entry = read(HERE / sys.argv[1]), read(HERE / sys.argv[2]), sys.argv[3]
for name, x, y in ((sys.argv[1], a, b), (sys.argv[2], b, a)):
    only = lambda p: p["questions"].replace(";", " ").replace(",", " ").split() == [entry]
    gone = missing(x, y)
    for label, test in (("whose land", lambda p: not only(p)), ("entry rules only", only)):
        n, m = sum(map(test, x)), [p for p in gone if test(p)]
        print(f"{name}: {label}: {n} places, {len(m)} not in the other ({100 * (n - len(m)) / max(n, 1):.0f}% found)")
        print("   ", "; ".join(p["name"][:60] for p in m))
