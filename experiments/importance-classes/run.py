#!/usr/bin/env python3
"""How the differences between runs spread over classes of importance. Run from the repository root:

    python3 experiments/importance-classes/run.py

Reads inputs/places.csv (residents and languages, fetched from Wikidata on 2026-12-27) and the tables of
experiments/from-nothing and experiments/rule-agreement. Writes outputs/classes.csv and outputs/summary.json.
"""
import csv
import importlib.util
import json
from collections import Counter, defaultdict
from math import sqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
RUNS, ROUNDS = EXP / "from-nothing", EXP / "rule-agreement"
LIMITS = {"as fixed": (100_000, 50, 1_000, 20), "halved": (50_000, 25, 500, 10), "doubled": (200_000, 100, 2_000, 40)}


def read(path):
    with open(path, encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


PLACES = {r["key"]: (int(r["residents"] or 0), int(r["languages"] or 0)) for r in read(HERE / "inputs/places.csv")}


def klass(key, limits):
    people, languages = PLACES[key]
    a, b, c, d = limits
    return 1 if people >= a or languages >= b else 2 if people >= c or languages >= d else 3


def against_edition(run):
    """(key, same) for every territory without an ISO entry in one of the two lists."""
    diff = read(RUNS / f"outputs/{run}/list_differences.csv")
    ours = {r["territory"] for r in diff if r["only_in"] == "ours"}
    both = {r["ours"] for r in read(RUNS / f"inputs/{run}/matches.csv") if "/" in r["ours"] and r["theirs"]} - ours
    return [(k, True) for k in sorted(both)] + [(r["territory"], False) for r in diff]


def two_runs():
    diff = read(RUNS / "outputs/run3/differences_run2.csv")
    lost = {(r["only_in"][:4], r["territory"]) for r in diff}
    to_ours = {r["theirs"]: r["ours"] for r in read(RUNS / "inputs/run3/matches.csv") if r["ours"]}
    both = set()
    for r in read(RUNS / "inputs/run3/matches_run2.csv"):
        if r["run2"] and r["run3"] and r["note"] != "ISO entry" and ("run2", r["run2"]) not in lost and ("run3", r["run3"]) not in lost:
            key = to_ours.get(r["run3"], r["run3"])
            if "/" in key or key in PLACES:
                both.add(key)
            # a pair without figures is a territory in neither run (three such places) or has an ISO entry
    return [(k, True) for k in sorted(both)] + [(r["territory"], False) for r in diff]


def two_teams():
    spec = importlib.util.spec_from_file_location("decide", EXP.parent / "process/4-decide.py")
    step = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(step)
    tables = [step.load(str(ROUNDS / f"answers/round9_{t}.csv"))[0] for t in ("t1", "t2")]
    names = [r["name"] for r in read(ROUNDS / "inputs/round9_places.csv") if r["drawn_from"] != "invented"]
    return [(n, step.decide(tables[0][n], 2026)[0] == step.decide(tables[1][n], 2026)[0]) for n in names]


def interval(k, n):
    """95% Wilson interval in per cent."""
    if not n:
        return [0, 100]
    p, z = k / n, 1.96
    mid, half = p + z * z / (2 * n), z * sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return [round(100 * (mid - half) / (1 + z * z / n)), round(100 * (mid + half) / (1 + z * z / n))]


def main():
    trials = {f"{r} and our edition": against_edition(r) for r in ("run1", "run2", "run3")}
    ways = {}
    for run in ("run1", "run2", "run3"):
        rows, side = against_edition(run), {r["territory"]: r["only_in"] for r in read(RUNS / f"outputs/{run}/list_differences.csv")}
        for label, limits in LIMITS.items():
            for c in (1, 2, 3):
                here = [(k, same) for k, same in rows if klass(k, limits) == c]
                both = sum(same for _, same in here)
                ours, theirs = (sum(not same and side[k] == s for k, same in here) for s in ("ours", "theirs"))
                ways[f"{run}, {label}, class {c}"] = {"ours_that_it_has": [both, both + ours], "its_that_we_have": [both, both + theirs]}
                print(run, label, c, f"ours that it has {both}/{both + ours} {100 * both / (both + ours):.0f}%, its that we have {both}/{both + theirs} {100 * both / (both + theirs):.0f}%")
    trials["run2 as mended and run3"] = two_runs()
    trials["round 9, two teams"] = two_teams()
    out = {"limits": LIMITS, "places_by_class": {n: dict(sorted(Counter(klass(k, v) for k in PLACES).items())) for n, v in LIMITS.items()}, "both_ways": ways, "trials": {}}
    for name, rows in trials.items():
        out["trials"][name] = {}
        for label, limits in LIMITS.items():
            count = defaultdict(lambda: [0, 0])
            for key, same in rows:
                c = klass(key, limits)
                count[c][0] += same
                count[c][1] += 1
            out["trials"][name][label] = {c: {"same": k, "of": n, "percent": round(100 * k / n), "interval": interval(k, n)} for c, (k, n) in sorted(count.items())}
        print(name)
        for label, by in out["trials"][name].items():
            print("  ", label.ljust(9), "  ".join(f"{c}: {v['same']}/{v['of']} {v['percent']}% {v['interval']}" for c, v in by.items()))
        fixed = LIMITS["as fixed"]
        out["trials"][name]["differences"] = {c: [k for k, same in rows if not same and klass(k, fixed) == c] for c in (1, 2, 3)}
        for c in (1, 2, 3):
            print("     differ in", c, ":", "; ".join(out["trials"][name]["differences"][c]))
    print(out["places_by_class"])
    print("change class when halved or doubled:", sum(len({klass(k, v) for v in LIMITS.values()}) > 1 for k in PLACES), "of", len(PLACES))
    ours = [r["region_id"] for r in read(EXP / "release-draft/release/regions.csv") if "/" in r["region_id"]]
    out["our_edition"] = dict(sorted(Counter(klass(k, LIMITS["as fixed"]) for k in ours).items()))
    print("our edition:", out["our_edition"])
    with (HERE / "outputs/classes.csv").open("w", encoding="utf-8", newline="") as handle:
        w = csv.writer(handle, lineterminator="\n")
        w.writerow(["key", "residents", "languages", "class", "class_halved", "class_doubled"])
        w.writerows([k, *PLACES[k], *(klass(k, v) for v in LIMITS.values())] for k in sorted(PLACES))
    (HERE / "outputs/summary.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
