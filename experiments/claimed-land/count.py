#!/usr/bin/env python3
"""How many places of Track Your Regions lie near each claimed land that is no territory yet?

Reads inputs/outlines.csv, the points of experiments/release-draft/inputs/place_points.csv, a tab-separated file "id, name,
lon, lat" of the catalogue's places (private, outside the repository; the query stands in release-draft/check_points.py) and
the lists of expected places of Track Your Regions, checked out beside this repository. Writes outputs/places.csv: counts
only. Run from the repository root (needs shapely; seconds):
    python experiments/claimed-land/count.py <points.tsv>
"""
import csv
import glob
import json
import sys
from math import cos, radians
from pathlib import Path

import shapely
from shapely.affinity import scale

HERE = Path(__file__).resolve().parent
KM = (2, 10, 30)


def around(lon, lat, km):
    return scale(shapely.Point(lon, lat).buffer(km / 111.2), 1 / max(0.05, cos(radians(lat))), 1, origin=(lon, lat))


places = [tuple(map(float, line.rstrip("\n").split("\t")[2:4])) for line in open(sys.argv[1])]
expected = []
for name in glob.glob("../track-your-regions/db/catalogue-coverage/expectations/*.jsonl"):
    for line in open(name):
        d = json.loads(line)
        if d["lat"] is not None:
            expected.append((d["lon"], d["lat"]))
trees = [shapely.STRtree(shapely.points(x)) for x in (places, expected)]
points = {r["id"].split("/")[-1]: (float(r["lon"]), float(r["lat"]))
          for r in csv.DictReader(open("experiments/release-draft/inputs/place_points.csv")) if r["lat"]}
with open(HERE / "outputs" / "places.csv", "w") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["land", *(f"places_{k}_km" for k in KM), *(f"expected_{k}_km" for k in KM)])
    for r in csv.DictReader(open(HERE / "inputs" / "outlines.csv")):
        p = points.get(r["land"])
        w.writerow([r["land"], *((len(t.query(around(*p, k), predicate="intersects")) if p else "") for t in trees for k in KM)])
print(len(places), "places,", len(expected), "expected")
