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

YEARS, ACTS = 10, 2       # a claim counts if its claimant acted in this many different years of the last ten
SILENT = "the claim is not kept up"                       # 8-build.py asks for these two
EMPTY_ZONE = "a zone where nobody is known to live"
UNDISPUTED = "nobody disputes whose land it is; an entry rule makes no territory"
LEASED = "run by another state than its owner; nobody disputes whose land it is"
ONE_CLAIMS = "its holder does not claim it, and only one state does"
NO_OUTLINE = "a territory by whose land it is, but no source on the list has its outline"
TO_FIND = "a territory by whose land it is, and a place of the consumer lies there: it needs an outline"      # 8-build.py stops at these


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
        return claimants[0] if len(claimants) == 1 else ""
    owner = one("owner")
    if owner not in ("", "-", "unknown", holder):
        return owner
    if holder in claimants or not claimants:
        return holder
    return claimants[0] if len(claimants) == 1 else "the neighbour claimed by " + " ".join(sorted(claimants))


def decide(f: dict, year: int) -> tuple[str, str]:
    """(`territory` or `no`, the reason), by the rules 4 to 11. An entry rule makes no territory (rule 13)."""
    if "holder" not in f:
        return "no", UNDISPUTED
    one = lambda k: (f.get(k) or [""])[0]
    holder, claimants = one("holder"), set(one("claimants").split()) - {"none", "unknown"}
    others = claimants - {holder, one("owner")}
    acted = defaultdict(set)
    for a in f.get("act", []):
        who, day = a.rsplit(" ", 1)
        if year - YEARS < int(day[:4]) <= year:
            acted[who].add(day[:4])
    pressed = sorted(c for c in others if len(acted[c]) >= ACTS)
    if one("claimants") == "none":
        return "territory", "no state claims it"
    zone = one("zone") == "yes" and one("civilians") == "yes"
    if zone or pressed and len(claimants) > 1:
        if one("drawn") == "no":
            return "no", TO_FIND if one("places") == "yes" else NO_OUTLINE
        return "territory", "a zone of its own, and people live there" if zone else "claimed by " + " ".join(pressed)
    if one("zone") == "yes":
        return "no", EMPTY_ZONE
    if one("owner") not in ("", "-", "unknown", holder):
        return "no", LEASED
    if len(claimants) == 1 and holder not in claimants:
        return "no", ONE_CLAIMS
    return "no", SILENT if others else "nobody but the holder claims it"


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
