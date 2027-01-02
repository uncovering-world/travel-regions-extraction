"""Measure 1 of the yardstick: agreement with independent guides, by pairs of destinations.

The guides' rows are in cache/guide_places.csv (not in git: two of the guides are commercial works). Of each guide its finest
level counts. A pair counts when at least two guides have both destinations, and all guides that have both agree."""
import csv
from collections import defaultdict
from itertools import combinations
from pathlib import Path

import numpy as np
import shapely

HERE = Path(__file__).resolve().parent


def pairs(country):
    """({pairs all guides put together}, {pairs all keep apart}, {id: (lon, lat)})"""
    rows = [r for r in csv.DictReader((HERE / "cache/guide_places.csv").open()) if r["country"] == country and r["wikidata_id"] and r["lat"]]
    finest = defaultdict(str)
    for r in rows:
        finest[r["guide"]] = max(finest[r["guide"]], r["level"])
    at, where = {}, defaultdict(lambda: defaultdict(set))
    for r in rows:
        if r["level"] == finest[r["guide"]]:
            at[r["wikidata_id"]] = (float(r["lon"]), float(r["lat"]))
            where[r["guide"]][r["wikidata_id"]].add(r["region"])
    votes = defaultdict(list)
    for guide in where.values():
        for a, b in combinations(sorted(i for i, v in guide.items() if len(v) == 1), 2):    # listed twice: says nothing
            votes[a, b].append(guide[a] == guide[b])
    sure = {p: v[0] for p, v in votes.items() if len(v) >= 2 and len(set(v)) == 1}
    return {p for p, v in sure.items() if v}, {p for p, v in sure.items() if not v}, at


def agreement(land, regions, country):
    together, apart, at = pairs(country)
    ids = sorted({i for p in together | apart for i in p})
    label = np.zeros(len(land.rows), int)
    for k, m in enumerate(regions):
        label[m] = k
    near = shapely.STRtree(land.shape).query_nearest(shapely.points([at[i] for i in ids]), all_matches=False)
    of = {ids[i]: label[j] for i, j in near.T}
    return {"kept together": round(sum(of[a] == of[b] for a, b in together) / max(1, len(together)), 2), "of": len(together),
            "kept apart": round(sum(of[a] != of[b] for a, b in apart) / max(1, len(apart)), 2), "of ": len(apart)}
