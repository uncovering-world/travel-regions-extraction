#!/usr/bin/env python3
"""Ask the facts of the runs 2 to 4 only two questions: who holds the land, and who claims it in two of the last ten years?

    python3 experiments/per-place-questions/recount.py [folder of the runs, default ~/.cache/ctr-from-nothing]

The rules about an edge, a front, residents and size are left out. Writes outputs/answers.csv and prints the counts.
"""
import csv
import glob
import itertools
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
RUNS = ("run2", "run3", "run4")
YEARS = range(2017, 2027)
SAME = {"northern_cyprus": "northern-cyprus", "trnc": "northern-cyprus", "kosovo": "xk", "pmr": "transnistria", "sadr": "eh", "taiwan": "tw"}
NOBODY = {"unknown", "none", "split", "-"}
# lands that came into our edition after run 2, which its matches.csv does not have
LATER = {("run2", "area/petserimaa"): ["Pechory district"], ("run2", "area/al-fashaga"): ["Al-Fashaga"]}


def rows(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def name(x):
    x = x.lower()
    return SAME.get(x, x.replace("_", "-"))


def facts(paths):
    out = defaultdict(lambda: defaultdict(list))
    for path in paths:
        for r in rows(path):
            out[r["place"]][r["field"]].append(r["value"])
    return out


def answer(sheets):
    holder, claims = set(), set()
    for s in sheets:
        holder |= {name(x) for v in s.get("holder", []) for x in v.split()} - NOBODY
        named = {name(x) for v in s.get("claimants", []) for x in v.split()} - NOBODY
        years = defaultdict(set)
        for act in s.get("act", []):
            m = re.match(r"(\S+) (\d{4})", act)
            if m and int(m[2]) in YEARS:
                years[name(m[1])].add(m[2])
        claims |= {x for x in named if len(years[x]) >= 2}
    return " ".join(sorted(holder)), " ".join(sorted(claims - holder))


def main(cache):
    places = {r["territory"]: int(r["places"]) for r in rows(HERE / "inputs/places_per_land.csv")}
    sheets = {r: facts([cache / r / "facts.csv"]) for r in RUNS}
    pairs = {r: defaultdict(list) for r in RUNS}
    for r in RUNS:
        for m in rows(ROOT / f"experiments/from-nothing/inputs/{r}/matches.csv"):
            if m["ours"] and m["theirs"] in sheets[r]:
                pairs[r][m["ours"]].append(m["theirs"])
    for (r, land), names in LATER.items():
        pairs[r][land] = names
    ours = facts([ROOT / "experiments/stage1-list/outputs/facts.csv"])
    table = {}
    for land in places:
        table[land] = {"ours": answer([ours[land]])}
        table[land] |= {r: answer([sheets[r][n] for n in pairs[r][land]]) for r in RUNS if pairs[r][land]}
    with open(HERE / "outputs/answers.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["territory", "places"] + [f"{r}_{x}" for r in ("ours", *RUNS) for x in ("holder", "claimants")])
        for land in sorted(places):
            w.writerow([land, places[land]] + [x for r in ("ours", *RUNS) for x in table[land].get(r, ("not judged", "not judged"))])
    for text, some in (("with places", True), ("without", False)):
        lands = [k for k in places if (places[k] > 0) == some]
        for a, b in itertools.combinations(RUNS, 2):
            both = [k for k in lands if a in table[k] and b in table[k]]
            print(f"{text}: {a} and {b} give the same answer for {sum(table[k][a] == table[k][b] for k in both)} of {len(both)}")
    readers = [facts(sorted(glob.glob(str(cache / f"run4/work/{n}/facts_*.csv")))) for n in ("fern", "kite")]
    of = defaultdict(set)
    for land, names in pairs["run4"].items():
        for n in names:
            of[n].add(land)
    count = Counter()
    for n in readers[0]:
        if readers[0][n].get("claimants") and n in readers[1] and readers[1][n].get("claimants"):
            kind = "with places" if any(places.get(k) for k in of[n]) else "ours without" if of[n] & set(places) else "other"
            count[kind, "all"] += 1
            count[kind, "same"] += answer([readers[0][n]]) == answer([readers[1][n]])
    for kind in ("with places", "ours without", "other"):
        print(f"the two readers of run 4, {kind}: {count[kind, 'same']} of {count[kind, 'all']}")


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else Path.home() / ".cache/ctr-from-nothing")
