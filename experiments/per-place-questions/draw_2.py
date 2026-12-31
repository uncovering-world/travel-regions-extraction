#!/usr/bin/env python3
"""Draws the countries of the second trial. Prints both pools and the draw.

    python3 experiments/per-place-questions/draw_2.py <table place_id,territory of the consumer's places>

Members of the United Nations only. With a dispute: countries that hold or claim a disputed territory of our edition with a place in it; without: countries
with five places or more that no claim, no special place and no row of the register names. The countries of the first
trial are out, and so are those whose disputed land with places was all asked there.

A first draw, without the limit to members of the United Nations, gave KH YT AR RU TW CN and TN MK HK CZ CW. Mayotte, Taiwan,
Hong Kong and Curacao are not what the page calls a country, so the limit was added and the draw made again, same seed.
"""
import csv
import random
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SEED = 20261231
FIRST = set("MA BZ CY IL PS UA AZ IN KR SN DO".split())


def rows(path):
    with open(ROOT / path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def main():
    with open(sys.argv[1], encoding="utf-8", newline="") as f:
        places = Counter(r["territory"] for r in csv.DictReader(f))
    regions = {r["region_id"]: r for r in rows("experiments/release-draft/release/regions.csv")}
    members = {r["state"] for r in rows("data/state-positions/votes.csv") if r["region_id"] == "area/crimea"}
    lands = defaultdict(set)                               # country -> disputed territories with a place
    parties = {}
    for k, r in regions.items():
        if r["claimants"] and places[k]:
            parties[k] = {x for x in [r["controller"], *r["claimants"].split()] if re.fullmatch("[A-Z]{2}", x)}
            for c in parties[k]:
                lands[c].add(k)
    asked = {k for k, p in parties.items() if p & FIRST}
    disputed = sorted(c for c, ks in lands.items() if c in members - FIRST and ks - asked and places[c])
    named = set()
    for r in rows("experiments/stage1-list/inputs/claims.csv"):
        for f in ("holder", "claimants", "other_actors", "renounced"):
            named |= set(re.findall(r"\b[A-Z]{2}\b", r[f] or ""))
    named |= {r["drawn_with"] for r in rows("experiments/stage1-list/outputs/special_places.csv")}
    text = " ".join(r["parties"] + " " + r["name"] for r in rows("data/disputed-areas/registry.csv"))
    free = sorted(k for k, r in regions.items() if k in members and places[k] >= 5 and not r["claimants"]
                  and k not in named | FIRST and r["common_name"] not in text and r["name"] not in text)
    draw = random.Random(SEED)
    print(len(disputed), "with a dispute:", *disputed)
    print(len(free), "without:", *free)
    print("drawn with a dispute:", *draw.sample(disputed, 6))
    print("drawn without:", *draw.sample(free, 5))


if __name__ == "__main__":
    main()
