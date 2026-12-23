#!/usr/bin/env python3
"""How much of the present list of territories does a list of places found from nothing hold?

    python3 experiments/rule-agreement/compare_places.py answers/places1_d_places.csv [more lists]

For each territory without an ISO 3166-1 entry of its own: the places of the list nearest to its point, or that share a
word of its name. It proposes; a person reads the lines marked "look" and records the match in inputs/place_matches.csv.
"""
import csv
import math
import re
import sys
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
COMMON = set("island islands area areas region the and of de la el al border province state republic zone north northern south "
             "southern east eastern west western special administrative autonomous county held side point line claim".split())


def read(path: Path) -> list[dict]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def words(name: str) -> set:
    flat = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode().lower()
    return {w for w in re.findall(r"[a-z]{4,}", flat)} - COMMON


def km(a, b) -> float:
    (y1, x1), (y2, x2) = a, b
    s = math.sin(math.radians(y2 - y1) / 2) ** 2 + math.cos(math.radians(y1)) * math.cos(math.radians(y2)) * math.sin(math.radians(x2 - x1) / 2) ** 2
    return 12742 * math.asin(min(1, math.sqrt(s)))


def main() -> None:
    points = {r["id"]: (float(r["lat"]), float(r["lon"])) for r in read(REPO / "experiments/release-draft/inputs/place_points.csv") if r["lat"]}
    regions = [r for r in read(REPO / "experiments/release-draft/release/regions.csv") if "/" in r["region_id"]]
    for path in sys.argv[1:]:
        places = read(HERE / path)
        found, look = 0, []
        for r in regions:
            i = r["region_id"].split("/", 1)[1]
            near = []
            for p in places:
                try:
                    at = (float(p["lat"]), float(p["lon"]))
                except (ValueError, KeyError):
                    continue
                d = km(points[i], at) if i in points else 9999
                w = words(p["name"]) & (words(r["name"]) | words(r["common_name"]))
                if w or d < 150:
                    near.append((not w, d, p["name"]))
            near.sort()
            if near and not near[0][0]:
                found += 1
            else:
                look.append((r["region_id"], r["common_name"], [f"{n} ({d:.0f} km)" for _, d, n in near[:4]]))
        print(f"{path}: {len(places)} places; {found} of {len(regions)} territories share a name with one of them; look at {len(look)}:")
        for l in look:
            print("  look", *l)


if __name__ == "__main__":
    main()
