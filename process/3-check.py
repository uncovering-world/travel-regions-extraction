#!/usr/bin/env python3
"""Step 3: is every fact there, and was every search made? It says nothing about what the facts lead to.

    python3 3-check.py facts.csv --searches searches.csv
"""
from __future__ import annotations

import argparse
import csv
import re
import sys
from collections import defaultdict

ACTS = 2                  # acts of a claimant in this many different years: no more searches are needed
SEARCHES = 5              # for the acts of a claimant, before "not found" is an answer
UNKNOWN = {"civilians": 2}     # for people who live in a zone: before `unknown` is an answer
A = {"zone": {"yes", "no", "unknown"}, "holder": None, "claimants": None, "owner": None}
LATER = {"civilians": {"yes", "no", "unknown"}, "drawn": {"yes", "no"}, "places": {"yes", "no"}}     # asked of zones; written by step 5


def load(path: str) -> tuple[dict, list[str]]:
    facts, errors = defaultdict(lambda: defaultdict(list)), []
    with open(path, encoding="utf-8", newline="") as handle:
        for r in csv.DictReader(handle):
            field, value = r["field"].strip(), r["value"].strip()
            facts[r["place"]][field].append(value)
            allowed = {**A, **LATER}.get(field, set() if field != "act" else None)
            if allowed is not None and value not in allowed:
                errors.append(f"{r['place']}: {field} = {value!r}")
            if field == "act" and not re.fullmatch(r"\S.* \d{4}(-\d\d){0,2}", value):
                errors.append(f"{r['place']}: act = {value!r}")
    for place, f in facts.items():
        errors += [f"{place}: {k} is missing" for k in A if k not in f]
        if f.get("zone") == ["yes"] and "civilians" not in f:
            errors.append(f"{place}: civilians is missing, and it is a zone")
        errors += [f"{place}: {k} is there {len(v)} times" for k, v in f.items() if k != "act" and len(v) > 1]
    return facts, errors


def unsearched(facts: dict, path: str) -> list[str]:
    """Answers "not found" (acts of a claimant, residents) for which not all searches of 3-facts.md were made: no answers yet."""
    made = defaultdict(set)
    with open(path, encoding="utf-8", newline="") as handle:
        for r in csv.DictReader(handle):
            if r["made"].strip() == "yes":
                made[r["place"], r["who"].strip()].add(r["query"].strip())
    out = []
    for place, f in facts.items():
        for field, least in UNKNOWN.items():
            if f.get(field) == ["unknown"] and len(made[place, field]) < least:
                out.append(f"{place}: `{field}` is unknown and {len(made[place, field])} of {least} searches made")
        holder = (f.get("holder") or [""])[0]
        for who in (f.get("claimants") or [""])[0].split():
            years = {a.rsplit(" ", 1)[1][:4] for a in f.get("act", []) if a.rsplit(" ", 1)[0] == who}
            if who not in ("none", "unknown", holder) and len(years) < ACTS and len(made[place, who]) < SEARCHES:
                out.append(f"{place}: {who} has acts of {len(years)} years and {len(made[place, who])} of {SEARCHES} searches made")
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("facts")
    ap.add_argument("--searches", help="the table of the searches made for acts")
    args = ap.parse_args()
    facts, errors = load(args.facts)
    if args.searches:
        errors += unsearched(facts, args.searches)
    for e in errors:
        print(e, file=sys.stderr)
    print(f"{len(facts)} places, {len(errors)} errors", file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
