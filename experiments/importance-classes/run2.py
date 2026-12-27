#!/usr/bin/env python3
"""Second version: classes from places to go, guides, being known and fighting; cuts and bars from the data.

    python3 experiments/importance-classes/run2.py

Reads inputs/signs.csv and inputs/run3_kinds.csv (the kind of each difference of run 3, from
experiments/from-nothing/inputs/run3/causes.csv) and the tables that run.py reads. Writes outputs/classes2.csv
and outputs/summary2.json.
"""
import csv
import json
import random
from collections import Counter
from math import comb, log1p

import run as first

HERE, DAY = first.HERE, 2026
# Which language speaks for which cultural area (used when signs.csv was made; one area, one voice).
AREAS = {
    "west and north of Europe, English": "en de fr nl it da no nn fi is ga cy eu lb",
    "Spanish and Portuguese, the Americas": "es pt ca gl qu ay gn nah",
    "east of Europe": "ru uk be pl cs sk hu ro bg sr hr bs sl mk sq el lt lv et",
    "Arab lands and Israel": "ar he ary", "Turkey and the Caucasus": "tr az hy ka ku",
    "Iran and Central Asia": "fa ps tg ckb uz kk ky tk mzn",
    "South Asia": "hi bn ur ta te ml mr ne pa pnb gu kn si or as sa dv bh",
    "South-East Asia": "id ms vi th tl my km lo jv su", "East Asia": "zh ja ko zh-yue wuu mn bo ug",
    "Africa south of the Sahara": "sw ha yo ig am so zu xh af sn rw ln wo ti om mg",
}
SIGNS = {r["key"]: {"points": int(r["catalogue_points"] or 0), "guides": int(r["guide_areas"]), "known": int(r["article_areas"]),
                    "fighting": int(r["last_fighting"] or 0), "item": r["wikidata_id"]} for r in first.read(HERE / "inputs/signs.csv")}


def breaks(values):
    """Fisher-Jenks: the two cuts that leave the least spread inside three groups. Returns the first value of groups 2 and 3."""
    v = sorted(values)
    n = len(v)
    s, q = [0.0], [0.0]
    for x in v:
        s.append(s[-1] + x)
        q.append(q[-1] + x * x)

    def spread(i, j):
        return q[j] - q[i] - (s[j] - s[i]) ** 2 / (j - i)

    ends = [i for i in range(1, n) if v[i] != v[i - 1]]
    best = min(((spread(0, a) + spread(a, b) + spread(b, n), v[a], v[b]) for a in ends for b in ends if a < b), default=None)
    return best[1:] if best else (v[-1], v[-1])


def cuts(keys):
    """One voice for each land: places with the same Wikidata item count once."""
    seen, rows = set(), []
    for k in keys:
        name = SIGNS[k]["item"] or k
        if name not in seen:
            seen.add(name)
            rows.append(SIGNS[k])
    return {"points": breaks([log1p(r["points"]) for r in rows]), "guides": breaks([r["guides"] for r in rows]), "known": breaks([r["known"] for r in rows])}


def klass(key, c, without=""):
    r = SIGNS[key]
    fighting = r["fighting"] >= DAY - 9 and without != "fighting"
    points, guides = (log1p(r["points"]) if without != "points" else 0), (r["guides"] if without != "guides" else 0)
    if points >= c["points"][1] or guides >= c["guides"][1] or fighting:
        return 1
    if points < c["points"][0] and guides < c["guides"][0] and (r["known"] < c["known"][0] or without == "known"):
        return 3
    return 2


def allowed(n, p):
    """The least m so that at most m of n differ in 95 of 100 runs, if each differs with probability p."""
    total = 0.0
    for m in range(n + 1):
        total += comb(n, m) * p**m * (1 - p) ** (n - m)
        if total >= 0.95:
            return m


def main(suffix="2"):
    keys = sorted(SIGNS)
    c = cuts(keys)
    of = {k: klass(k, c) for k in keys}
    readable = {"points": [round(2.718281828459045**x - 1) for x in c["points"]], "guides": list(c["guides"]), "known": list(c["known"])}
    out = {"cuts": readable, "places": dict(sorted(Counter(of.values()).items()))}
    print("groups 2 and 3 begin at", readable)
    ours = [r["region_id"] for r in first.read(first.EXP / "release-draft/release/regions.csv") if "/" in r["region_id"]]
    out["our_edition"] = {n: [k for k in ours if of[k] == n] for n in (1, 2, 3)}
    for n, v in out["our_edition"].items():
        print("our edition, class", n, len(v), *v)

    random.seed(20261227)
    moved, drawn = Counter(), []
    for _ in range(300):
        d = cuts(random.choices(keys, k=len(keys)))
        drawn.append(json.dumps(d))
        for k in keys:
            moved[k] += klass(k, d) != of[k]
    out["changes_class_when_drawn_again_percent"] = round(100 * sum(moved.values()) / 300 / len(keys), 1)
    out["changes_in_more_than_a_quarter_of_the_draws"] = sorted(k for k in keys if moved[k] > 75)
    print("a place changes its class in", out["changes_class_when_drawn_again_percent"], "% of the draws; unsteady:", out["changes_in_more_than_a_quarter_of_the_draws"])

    trials = {r: first.against_edition(r) for r in ("run1", "run2", "run3")}
    out["both_ways"] = {}
    for run, rows in trials.items():
        side = {r["territory"]: r["only_in"] for r in first.read(first.RUNS / f"outputs/{run}/list_differences.csv")}
        for without in ("", "points", "guides", "known", "fighting") if run == "run3" else ("",):
            text = []
            for n in (1, 2, 3):
                here = [(k, same) for k, same in rows if klass(k, c, without) == n]
                both = sum(s for _, s in here)
                a, b = (sum(not s and side[k] == w for k, s in here) for w in ("ours", "theirs"))
                out["both_ways"][f"{run} class {n}" + (f" without {without}" if without else "")] = {"ours_that_it_has": [both, both + a], "its_that_we_have": [both, both + b], "all": [both, len(here)]}
                text.append(f"{n}: {both}/{both + a}={100 * both / max(1, both + a):.0f}% {both}/{both + b}={100 * both / max(1, both + b):.0f}% all {both}/{len(here)}={100 * both / max(1, len(here)):.0f}%")
            print(run, f"(without {without})" if without else "", " | ".join(text))
    for name, rows in (("run 2 as mended and run 3", first.two_runs()), ("round 9", first.two_teams())):
        by = {n: [sum(s for k, s in rows if of[k] == n), sum(of[k] == n for k, _ in rows)] for n in (1, 2, 3)}
        out[name] = by
        print(name, by)

    kinds = {r["key"]: r["kind"] for r in first.read(HERE / "inputs/run3_kinds.csv")}
    out["bars"] = {}
    for n in (1, 2, 3):
        rows = [(k, s) for k, s in trials["run3"] if of[k] == n]
        count = Counter(kinds[k] for k, s in rows if not s)
        p = count["sources"] / len(rows)
        upper = next(x / 1000 for x in range(1001) if sum(comb(len(rows), i) * (x / 1000) ** i * (1 - x / 1000) ** (len(rows) - i) for i in range(count["sources"] + 1)) <= 0.05)
        m = allowed(len(rows), p)
        out["bars"][n] = {"places": len(rows), "differences": dict(count), "unavoidable": round(p, 3), "at_most": round(upper, 3), "allowed": m, "must_agree_percent": round(100 * (1 - m / len(rows)))}
        print("class", n, out["bars"][n], [k for k, s in rows if not s])
    with (HERE / f"outputs/classes{suffix}.csv").open("w", encoding="utf-8", newline="") as handle:
        w = csv.writer(handle, lineterminator="\n")
        w.writerow(["key", "class", "points", "guide_areas", "article_areas", "last_fighting"])
        w.writerows([k, of[k], SIGNS[k]["points"], SIGNS[k]["guides"], SIGNS[k]["known"], SIGNS[k]["fighting"] or ""] for k in keys)
    (HERE / f"outputs/summary{suffix}.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
