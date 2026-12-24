#!/usr/bin/env python3
"""Step 4: which places are territories of their own. The rules are here and nowhere else in the process.

    python3 4-decide.py facts.csv --day 2030-01-01 > decided.csv
    python3 4-decide.py --check facts.csv --searches searches.csv

Each place gets `territory` or `no`, the rule that decided it, and for a disputed place that is no territory: whose land
it is drawn with. Such a place is not lost: it stays in the list as a special place, with its holder and claimants.
The same facts always give the same answer.
"""
from __future__ import annotations

import argparse
import csv
import re
import sys
from collections import defaultdict

LARGE_KM2 = 2500          # an uninhabited piece of claimed land becomes a territory from this size
YEARS, ACTS = 10, 2       # a claim counts if its claimant acted in this many different years of the last ten
STATES = 20               # an entry rule for citizens of listed states counts from this many states
SILENT = "the claim is not kept up"                       # 8-build.py asks for these two
EMPTY_ZONE = "a zone where nobody is known to live"
SEARCHES = 3              # for the acts of a claimant, before "not found" is an answer
A = {"civilians": {"yes", "no", "unknown"}, "line": {"yes", "no", "unknown"}, "zone": {"yes", "no", "unknown"},
     "holder": None, "claimants": None, "owner": None}
B = {"rule": {"visa", "permit", "visa_free", "stay_limit", "check", "closed", "none", "unknown"}, "in_force": {"yes", "no", "unknown", "-"},
     "since": None, "who": None, "unit": {"top", "detached", "other", "unknown", "-"}, "people": {"yes", "no", "unknown", "-"}}


def load(path: str) -> tuple[dict, list[str]]:
    facts, errors = defaultdict(lambda: defaultdict(list)), []
    with open(path, encoding="utf-8", newline="") as handle:
        for r in csv.DictReader(handle):
            field, value = r["field"].strip(), r["value"].strip()
            facts[r["place"]][field].append(value)
            allowed = {**A, **B}.get(field, set() if field not in ("act", "area_km2") else None)
            if allowed is not None and value not in allowed:
                errors.append(f"{r['place']}: {field} = {value!r}")
            if field == "who" and not re.fullmatch(r"all|own|\d+|unknown|-", value):
                errors.append(f"{r['place']}: who = {value!r}")
            if field == "act" and not re.fullmatch(r"\S.* \d{4}(-\d\d){0,2}", value):
                errors.append(f"{r['place']}: act = {value!r}")
    for place, f in facts.items():
        for part in (A, B):
            have = [k for k in part if k in f]
            if have:
                errors += [f"{place}: {k} is missing" for k in part if k not in f]
        errors += [f"{place}: {k} is there {len(v)} times" for k, v in f.items() if k != "act" and len(v) > 1]
    return facts, errors


def unsearched(facts: dict, path: str) -> list[str]:
    """Claimants who lack acts and for whom not all searches of 3-facts.md were made: "not found" is no answer yet."""
    made = defaultdict(set)
    with open(path, encoding="utf-8", newline="") as handle:
        for r in csv.DictReader(handle):
            if r["made"].strip() == "yes":
                made[r["place"], r["who"].strip()].add(r["query"].strip())
    out = []
    for place, f in facts.items():
        holder = (f.get("holder") or [""])[0]
        for who in (f.get("claimants") or [""])[0].split():
            years = {a.rsplit(" ", 1)[1][:4] for a in f.get("act", []) if a.rsplit(" ", 1)[0] == who}
            if who not in ("none", "unknown", holder) and len(years) < ACTS and len(made[place, who]) < SEARCHES:
                out.append(f"{place}: {who} has acts of {len(years)} years and {len(made[place, who])} of {SEARCHES} searches made")
    return out


def drawn_with(f: dict) -> str:
    """Whose land a disputed place without a territory of its own is drawn with; "" if the facts do not say.

    Its holder's, if the holder says that it is its own, or if nobody else says so. If the holder itself does not claim
    it: the only claimant's, or, if several claim it, the neighbouring territory that the same ones claim.
    """
    one = lambda k: (f.get(k) or [""])[0]
    holder, claimants = one("holder"), [c for c in one("claimants").split() if c not in ("none", "unknown")]
    if holder in ("", "none", "split", "unknown"):
        return ""
    owner = one("owner")
    if owner not in ("", "-", "unknown", holder):
        return owner
    if holder in claimants or not claimants:
        return holder
    return claimants[0] if len(claimants) == 1 else "the neighbour claimed by " + " ".join(sorted(claimants))


def decide(f: dict, year: int) -> tuple[str, str]:
    one = lambda k: (f.get(k) or [""])[0]
    lives = one("civilians") == "yes"
    if "holder" in f:
        others = set(one("claimants").split()) - {"none", "unknown", one("holder")}
        acted = defaultdict(set)
        for a in f.get("act", []):
            who, day = a.rsplit(" ", 1)
            if year - YEARS < int(day[:4]) <= year:
                acted[who].add(day[:4])
        pressed = sorted(c for c in others if len(acted[c]) >= ACTS)
        if one("line") != "yes":
            place = ("no", "nobody can draw its edge; the land stays with its holder")
        elif one("zone") == "yes":
            place = ("territory", "a zone of its own, and people live there") if lives else ("no", EMPTY_ZONE)
        elif one("claimants") == "none":
            place = ("territory", "no state claims it")
        elif one("owner") not in ("", "-", "unknown", one("holder")):
            place = ("territory", "run by another state than its owner, and people live there") if lives else ("no", "leased, and nobody is known to live there")
        elif one("holder") == "split":
            place = ("no", "each side holds a part, and no line between the parts is known")
        elif pressed and lives:
            place = ("territory", "claimed by " + " ".join(pressed) + ", and people live there")
        elif pressed and float(one("area_km2") or 0) >= LARGE_KM2:
            place = ("territory", "claimed by " + " ".join(pressed) + ", uninhabited but large")
        elif pressed:
            place = ("no", "claimed, but nobody is known to live there and it is small")
        elif others:
            place = ("no", SILENT)
        else:
            place = ("no", "nobody but the holder claims it")
        if place[0] == "territory" or "rule" not in f:
            return place
    if one("rule") in ("", "none", "unknown") or one("in_force") != "yes":
        return "no", "no entry rule of its own in force"
    who = one("who")
    if who not in ("all", "own") and not (who.isdigit() and int(who) >= STATES):
        return "no", "the entry rule concerns the citizens of a few states only, or whom it concerns is unknown"
    began = re.search(r"\d{4}", one("since"))
    if not began or int(began.group()) >= year:
        return "no", "the entry rule is younger than a year or its beginning is unknown"
    if one("unit") not in ("top", "detached"):
        return "no", "the entry rule does not cover a whole unit"
    if one("people") == "no":
        return "no", "it has an entry rule of its own, but nobody lives there"
    return "territory", "entry rule of its own"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("facts")
    ap.add_argument("--day", help="the day of the edition, YYYY-MM-DD")
    ap.add_argument("--check", action="store_true", help="only look for missing and unknown values")
    ap.add_argument("--searches", help="with --check: the table of the searches made for acts")
    args = ap.parse_args()
    facts, errors = load(args.facts)
    if args.check and args.searches:
        errors += unsearched(facts, args.searches)
    for e in errors:
        print(e, file=sys.stderr)
    if errors or args.check:
        print(f"{len(facts)} places, {len(errors)} errors", file=sys.stderr)
        return 1 if errors else 0
    if not args.day:
        ap.error("--day is needed")
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow(["place", "decision", "because", "drawn_with"])
    for place, f in facts.items():
        decision = decide(f, int(args.day[:4]))
        out.writerow([place, *decision, drawn_with(f) if decision[0] == "no" else ""])
    return 0


if __name__ == "__main__":
    sys.exit(main())
