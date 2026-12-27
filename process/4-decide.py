#!/usr/bin/env python3
"""Step 4: which places are territories of their own, by the rules 4 to 20 of rules.md.

    python3 4-decide.py facts.csv --day 2030-01-01 > decided.csv

Each place gets `territory` or `no`, the rule that decided it, and for a disputed place that is no territory: whose land
it is drawn with. Such a place is not lost: it stays in the list as a special place, with its holder and claimants.
The same facts always give the same answer.
"""
from __future__ import annotations

import argparse
import csv
import importlib.util
import re
import sys
from collections import defaultdict
from pathlib import Path

LARGE_KM2 = 2500          # an uninhabited piece of claimed land becomes a territory from this size
YEARS, ACTS = 10, 2       # a claim counts if its claimant acted in this many different years of the last ten
STATES = 20               # an entry rule for citizens of listed states counts from this many states
SILENT = "the claim is not kept up"                       # 8-build.py asks for these two
EMPTY_ZONE = "a zone where nobody is known to live"
LITTLE = "little information: it has an entry rule of its own, but nothing that holds from the last years says that it is still in force"
UNMEASURED = "claimed, but nobody is known to live there; not measured yet"      # step 5 measures it; 8-build.py stops at these


def load(path: str) -> tuple[dict, list[str]]:
    """The facts, read and checked by the script of step 3."""
    spec = importlib.util.spec_from_file_location("check", Path(__file__).with_name("3-check.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.load(path)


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


def has_edge(f: dict) -> bool:
    """Rule 4. Only a `yes` to `front` or `unsettled` takes the edge away; `stated` must be `yes`. A table from before the split
    has one answer, `line`, in place of the three."""
    one = lambda k: (f.get(k) or [""])[0]
    if one("drawn") == "no":
        return False
    if "line" in f:
        return one("line") == "yes"
    return one("front") != "yes" and (one("unsettled") != "yes" or one("zone") == "yes") and one("stated") == "yes"


def decide(f: dict, year: int) -> tuple[str, str]:
    """(`territory` or `no`, the reason). A place with both parts that neither makes a territory has both reasons."""
    place = whose(f, year) if "holder" in f else None
    if place and (place[0] == "territory" or "rule" not in f):
        return place
    entry = who_enters(f, year)
    return entry if entry[0] == "territory" or not place else ("no", f"{place[1]}; and {entry[1]}")


def whose(f: dict, year: int) -> tuple[str, str]:
    """The rules 4 to 12."""
    one = lambda k: (f.get(k) or [""])[0]
    lives = one("civilians") == "yes"
    others = set(one("claimants").split()) - {"none", "unknown", one("holder")}
    acted = defaultdict(set)
    for a in f.get("act", []):
        who, day = a.rsplit(" ", 1)
        if year - YEARS < int(day[:4]) <= year:
            acted[who].add(day[:4])
    pressed = sorted(c for c in others if len(acted[c]) >= ACTS)
    if not has_edge(f):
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
    elif pressed and not one("area_km2"):
        place = ("no", UNMEASURED)
    elif pressed:
        place = ("no", "claimed, but nobody is known to live there and it is small")
    elif others:
        place = ("no", SILENT)
    else:
        place = ("no", "nobody but the holder claims it")
    return place


def who_enters(f: dict, year: int) -> tuple[str, str]:
    """The rules 13 to 18."""
    one = lambda k: (f.get(k) or [""])[0]
    if one("rule") in ("", "none", "unknown") or one("in_force") not in ("yes", "unknown"):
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
    if one("in_force") == "unknown":
        return "no", LITTLE
    return "territory", "entry rule of its own"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("facts")
    ap.add_argument("--day", help="the day of the edition, YYYY-MM-DD")
    args = ap.parse_args()
    facts, errors = load(args.facts)
    for e in errors:
        print(e, file=sys.stderr)
    if errors:
        print(f"{len(facts)} places, {len(errors)} errors", file=sys.stderr)
        return 1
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
