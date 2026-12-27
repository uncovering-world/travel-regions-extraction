#!/usr/bin/env python3
"""Compare any number of readers' facts (process/3-facts.md), pair by pair and with fixed answers for invented places.

    python3 experiments/rule-agreement/compare_readers.py round8 --readers a b c --day 2026-12-27

Reads answers/<round>_<reader>.csv, inputs/<round>_places.csv (name, drawn_from) and, if it is there, inputs/<round>_expected.csv
(place,field,value; `act` is compared by claimant and year, `decision` by what process/4-decide.py makes of the facts).
Writes outputs/<round>_differences.csv and outputs/<round>_summary.json. Agreement comes with Cohen's kappa, which takes away
what chance alone would give.
"""
import argparse
import collections
import csv
import importlib.util
import itertools
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("decide", HERE.parents[1] / "process" / "4-decide.py")
step = importlib.util.module_from_spec(spec)
spec.loader.exec_module(step)
FIELDS = ["civilians", "holder", "claimants", "front", "unsettled", "stated", "owner", "zone", "rule", "who", "in_force", "since", "unit",
          "people"]


def value(facts: dict, field: str, year: int) -> str | None:
    """One comparable answer, or None if the reader was not asked."""
    if field == "decision":
        return step.decide(facts, year)[0] if facts else None
    if field == "act":                                # the claimants and the years in which they spoke, not the days
        return " ".join(sorted({f"{a.rsplit(' ', 1)[0]}:{a.rsplit(' ', 1)[1][:4]}" for a in facts.get("act", [])})) if "holder" in facts else None
    if field == "upheld":                             # who has acts in two years of the last ten: all that rule 5 looks at
        if "holder" not in facts:
            return None
        years = collections.defaultdict(set)
        for act in facts.get("act", []):
            who, day = act.rsplit(" ", 1)
            if year - step.YEARS < int(day[:4]) <= year:
                years[who].add(day[:4])
        return " ".join(sorted(w for w, y in years.items() if len(y) >= step.ACTS))
    return " ".join(sorted(facts[field][0].split())) if field in facts else None


def kappa(pairs: list[tuple[str, str]]) -> float | None:
    n = len(pairs)
    if not n:
        return None
    one, two = (collections.Counter(p[i] for p in pairs) for i in (0, 1))
    chance = sum(one[k] * two[k] for k in one) / n / n
    return None if chance == 1 else round((sum(a == b for a, b in pairs) / n - chance) / (1 - chance), 2)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("round")
    ap.add_argument("--readers", nargs="+", required=True)
    ap.add_argument("--day", required=True)
    args = ap.parse_args()
    year = int(args.day[:4])
    with (HERE / "inputs" / f"{args.round}_places.csv").open(encoding="utf-8") as handle:
        places = {r["name"]: r["drawn_from"] for r in csv.DictReader(handle)}
    facts = {}
    for x in args.readers:
        facts[x], errors = step.load(str(HERE / "answers" / f"{args.round}_{x}.csv"))
        missing = [p for p in places if p not in facts[x]]
        print(f"reader {x}: {len(facts[x])} places, {len(errors)} errors, missing: {missing}", *errors[:5], sep="\n  ")
    expected = collections.defaultdict(dict)
    path = HERE / "inputs" / f"{args.round}_expected.csv"
    if path.exists():
        with path.open(encoding="utf-8") as handle:
            for r in csv.DictReader(handle):
                expected[r["place"]][r["field"]] = " ".join(sorted(r["value"].split()))
    summary, rows = {"pairs": {}, "expected": {}}, []
    for field in FIELDS + ["upheld", "decision"]:
        got = {x: {p: value(facts[x].get(p, {}), field, year) for p in places} for x in args.readers}
        line = []
        for x, y in itertools.combinations(args.readers, 2):
            real = [(got[x][p] or "-", got[y][p] or "-") for p, k in places.items() if k != "invented" and (got[x][p] is not None or got[y][p] is not None)]
            same = sum(a == b for a, b in real)
            summary["pairs"].setdefault(f"{x}{y}", {})[field] = {"compared": len(real), "agree": same, "kappa": kappa(real)}
            line.append(f"{x}{y} {same:2}/{len(real):2} k={kappa(real)}")
        for x in args.readers:
            asked = [p for p in expected if field in expected[p]]
            right = sum((got[x].get(p) or "") == expected[p][field] for p in asked)
            if asked:
                summary["expected"].setdefault(x, {})[field] = {"asked": len(asked), "right": right}
                line.append(f"{x}:{right}/{len(asked)}")
        print(f"{field:10}", "  ".join(line))
        for p, kind in places.items():
            answers = {x: got[x][p] for x in args.readers}
            want = expected.get(p, {}).get(field)
            if len(set(answers.values())) > 1 or (want is not None and any((v or "") != want for v in answers.values())):
                rows.append({"field": field, "place": p, "drawn_from": kind, **{f"reader_{x}": v if v is not None else "" for x, v in answers.items()},
                             "expected": want or ""})
    out = HERE / "outputs"
    with (out / f"{args.round}_differences.csv").open("w", encoding="utf-8", newline="") as handle:
        w = csv.DictWriter(handle, ["field", "place", "drawn_from", *(f"reader_{x}" for x in args.readers), "expected"], lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    (out / f"{args.round}_summary.json").write_text(json.dumps(summary, indent=1) + "\n", encoding="utf-8")
    for r in rows:
        print("  ", " | ".join(r.values()))


if __name__ == "__main__":
    main()
