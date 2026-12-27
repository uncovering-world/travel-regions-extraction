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
UNKNOWN = {"civilians": 2, "in_force": 2}     # for people who live there, and for a rule: before `unknown` is an answer
EDGE = ("front", "unsettled", "stated")     # tables from before the split have one field `line` in their place
A = {"civilians": {"yes", "no", "unknown"}, **{k: {"yes", "no", "unknown"} for k in EDGE}, "zone": {"yes", "no", "unknown"},
     "holder": None, "claimants": None, "owner": None}
B = {"rule": {"visa", "permit", "visa_free", "stay_limit", "check", "closed", "none", "unknown"}, "in_force": {"yes", "no", "unknown", "-"},
     "since": None, "who": None, "unit": {"top", "detached", "other", "unknown", "-"}, "people": {"yes", "no", "unknown", "-"}}


def load(path: str) -> tuple[dict, list[str]]:
    facts, errors = defaultdict(lambda: defaultdict(list)), []
    with open(path, encoding="utf-8", newline="") as handle:
        for r in csv.DictReader(handle):
            field, value = r["field"].strip(), r["value"].strip()
            facts[r["place"]][field].append(value)
            allowed = {**A, **B, "line": A["stated"], "drawn": {"yes", "no"}}.get(field, set() if field not in ("act", "area_km2") else None)
            if allowed is not None and value not in allowed:
                errors.append(f"{r['place']}: {field} = {value!r}")
            if field == "who" and not re.fullmatch(r"all|own|\d+|unknown|-", value):
                errors.append(f"{r['place']}: who = {value!r}")
            if field == "act" and not re.fullmatch(r"\S.* \d{4}(-\d\d){0,2}", value):
                errors.append(f"{r['place']}: act = {value!r}")
    for place, f in facts.items():
        old = "line" in f
        if old and any(k in f for k in EDGE):
            errors.append(f"{place}: line is there beside {', '.join(k for k in EDGE if k in f)}")
        for part in ([k for k in A if not (old and k in EDGE)], B):
            have = [k for k in part if k in f] or (old and part is not B)
            if have:
                errors += [f"{place}: {k} is missing" for k in part if k not in f]
        errors += [f"{place}: {k} is there {len(v)} times" for k, v in f.items() if k != "act" and len(v) > 1]
    return facts, errors


def unsearched(facts: dict, path: str) -> list[str]:
    """Answers "not found" (acts of a claimant, residents, a rule in force) for which not all searches of 3-facts.md were made: no answers yet."""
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


def one_piece(facts: dict) -> list[str]:
    """Rows with the same holder, claimants, zone and owner but other answers: if their land hangs together, one of them is wrong."""
    groups, out = defaultdict(list), []
    for place, f in facts.items():
        holder, claimants = (f.get("holder") or [""])[0], (f.get("claimants") or [""])[0]
        if holder not in ("", "none", "split", "unknown") and set(claimants.split()) - {holder, "none", "unknown"}:
            groups[holder, claimants, *((f.get(k) or [""])[0] for k in ("zone", "owner"))].append(place)
    for (holder, claimants, *_), places in groups.items():
        for field in ("civilians", "line", *EDGE):
            answers = defaultdict(list)
            for p in places:
                answers[(facts[p].get(field) or [""])[0]].append(p)
            if len(answers) > 1:
                told = "; ".join(f"{v}: {', '.join(ps)}" for v, ps in sorted(answers.items()))
                out.append(f"held by {holder}, claimed by {claimants}, `{field}` differs. {told}")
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
    for note in one_piece(facts):
        print(f"look: does land of these hang together? {note}", file=sys.stderr)
    print(f"{len(facts)} places, {len(errors)} errors", file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
