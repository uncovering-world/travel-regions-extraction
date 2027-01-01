#!/usr/bin/env python3
"""Which findings of the drawn map matter: those with a place of the consumer within a kilometre (D106).

    python experiments/release-draft/findings_near.py POINTS

Runs check_display.py and prints every finding whose piece of land is within a kilometre of a place, without naming the place
(the catalogue is not public). POINTS: id, name, longitude, latitude, tab-separated. Exit code 1 if there is one: look at it.
"""
import ast
import math
import subprocess
import sys
from pathlib import Path

import shapely

HERE = Path(__file__).resolve().parent


def main(points):
    told = subprocess.run([sys.executable, HERE / "check_display.py"], capture_output=True, text=True, check=True).stdout
    findings = [ast.literal_eval(x) for x in told.splitlines() if x.startswith("{'check'")]
    rows = [x.rstrip("\n").split("\t") for x in points.open(encoding="utf-8")]
    tree = shapely.STRtree(shapely.points([float(r[2]) for r in rows], [float(r[3]) for r in rows]))
    close = []
    for f in findings:
        lon, lat = f["where"]
        reach = 1 + math.sqrt(f["km2"] / math.pi)           # a kilometre from the edge of a round piece of this size
        flat = shapely.transform(tree.geometries[tree.query(shapely.Point(lon, lat).buffer(reach / 110 / math.cos(math.radians(lat))))],
                                 lambda c: (c - (lon, lat)) * (111.3 * math.cos(math.radians(lat)), 110.6))
        if len(flat) and shapely.distance(flat, shapely.Point(0, 0)).min() <= reach:
            close.append(f)
    for f in close:
        print({k: v for k, v in f.items()})
    print(f"{len(findings)} findings, {len(close)} with a place of the consumer within a kilometre")
    return 1 if close else 0


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1])))
