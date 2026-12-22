#!/usr/bin/env python3
"""Is every separate piece of land in the right country? GADM 4.1 against World Polygons 11.4, over the whole world.

GADM files some islands under the wrong country (St. Martin's Island under Myanmar, Big Diomede under the United States).
No check of ids sees that, and the map check sees only pieces that touch another region. This one takes every polygon of
every GADM row, one point inside it, the region that point ends up in (own outlines first, then membership.csv), and the
World Polygons country under it. It reports a piece when more than half of its land lies in another country there.

A finding is a question, not an error: two sources may draw one land border differently, and World Polygons follows the
US position on disputed land. inputs/known_countries.csv lists the pieces that were looked at and left, each with the reason.
Water bodies GADM draws as units are skipped.

Writes release/countries_check.csv; exit code 1 if a finding of at least 0.5 km² is not in the list of known ones.
Run from the repository root (about a minute; needs shapely, pyproj):
    python experiments/release-draft/check_countries.py
"""
from __future__ import annotations

import csv
import json
import sqlite3
import sys
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import shapely

sys.path.insert(0, str(Path(__file__).resolve().parent))
from added_land_D081 import GADM, ROOT, WP, gpkg_geometry, km2, own_geometries, regions_of_rows  # noqa: E402

FLOOR_KM2 = 0.05           # smaller pieces are not reported ...
MUST_EXPLAIN_KM2 = 0.5     # ... and from this size on a finding needs a row in known_countries.csv
WORKERS = 4                # a shared machine: not every core
COLUMNS = ["region", "world_polygons", "share", "km2", "lon", "lat", "gadm_unit", "name", "known"]


def inner_points(span: tuple[int, int]) -> list:
    db = sqlite3.connect(f"file:{GADM}?mode=ro", uri=True)
    out = []
    for fid, unit, name, kind, blob in db.execute(
            "select fid, coalesce(nullif(GID_2, ''), nullif(GID_1, ''), GID_0), coalesce(nullif(NAME_2, ''), NAME_1), "
            "ENGTYPE_1 || ENGTYPE_2, geom from gadm_410 where fid > ? and fid <= ?", span):
        if "Water" in (kind or ""):
            continue
        for k, part in enumerate(gpkg_geometry(blob).geoms):
            x0, y0, x1, y1 = part.bounds
            if (x1 - x0) * (y1 - y0) < 3e-6:
                continue
            area = km2(part)
            if area >= FLOOR_KM2:
                p = shapely.point_on_surface(shapely.make_valid(part))
                out.append((fid, k, unit, name, area, p.x, p.y))
    return out


def main() -> int:
    gadm = sqlite3.connect(f"file:{GADM}?mode=ro", uri=True)
    top = gadm.execute("select max(fid) from gadm_410").fetchone()[0]
    step = top // 24 + 1
    with ProcessPoolExecutor(WORKERS) as pool:
        parts = [p for chunk in pool.map(inner_points, [(i, i + step) for i in range(0, top, step)]) for p in chunk]
    points = shapely.points([p[5] for p in parts], [p[6] for p in parts])
    tree = shapely.STRtree(points)
    region_of, _ = regions_of_rows(gadm)
    own = {}
    for outline, region in own_geometries()[0]:
        for i in tree.query(outline, predicate="contains"):
            own[i] = region
    alpha2 = {c["alpha_3"]: c["alpha_2"] for c in
              json.loads(Path("/usr/share/iso-codes/json/iso_3166-1.json").read_text())["3166-1"]}
    country = {}               # the region's country; for a disputed area also the claimants: another source may side with them
    for r in csv.DictReader((ROOT / "release" / "regions.csv").open(encoding="utf-8")):
        country[r["region_id"]] = {r["controller"], r["country_code"]}
        if r["region_id"].startswith("area/"):
            country[r["region_id"]] |= set(r["claimants"].split())
    # a territory World Polygons draws as a part of its state (Åland in Finland) is the same country
    state = {"AX": "FI", "EH": "MA", "PS": "PS", "SJ": "NO"}

    wp = sqlite3.connect(f"file:{WP}?mode=ro", uri=True)
    land, under = [], defaultdict(set)
    for code, blob in wp.execute("select GENC_3, geom from DoS_WP_11_4"):
        for part in gpkg_geometry(blob).geoms:
            land.append((alpha2.get(code, ""), part))
            for i in tree.query(part, predicate="contains"):
                under[i].add(alpha2.get(code, ""))
    land_tree = shapely.STRtree([g for _, g in land])

    known = list(csv.DictReader((ROOT / "inputs" / "known_countries.csv").open(encoding="utf-8")))
    findings = []
    for i, codes in under.items():
        fid, k, unit, name, area, x, y = parts[i]
        region = own.get(i, region_of.get(fid, ""))
        mine = ({region, state.get(region, "")} | country.get(region, set())) - {""}
        if codes & mine or codes == {""} or not region:
            continue
        blob = gadm.execute("select geom from gadm_410 where fid = ?", (fid,)).fetchone()[0]
        part = shapely.make_valid(gpkg_geometry(blob).geoms[k])
        shares = Counter()
        for j in land_tree.query(part):
            near = shapely.make_valid(shapely.clip_by_rect(land[j][1], *part.bounds))
            shares[land[j][0]] += shapely.intersection(near, part).area / part.area
        other = [(v, c) for c, v in shares.items() if c and c not in mine]
        if not other or max(other)[0] < 0.5:
            continue
        why = next((r["why"] for r in known if r["region"] == region and r["world_polygons"] == max(other)[1]
                    and part.distance(shapely.Point(float(r["lon"]), float(r["lat"]))) < 1e-3), "")
        findings.append([region, max(other)[1], round(max(other)[0], 2), round(area, 3), round(x, 4), round(y, 4), unit,
                         name, why])
    findings.sort(key=lambda f: (-f[3], f[0], f[4]))
    with (ROOT / "release" / "countries_check.csv").open("w", encoding="utf-8", newline="") as handle:
        out = csv.writer(handle, lineterminator="\n")
        out.writerows([COLUMNS, *findings])
    open_ = [f for f in findings if not f[-1] and f[3] >= MUST_EXPLAIN_KM2]
    for f in open_:
        print("UNEXPLAINED", *f[:-1])
    print(json.dumps({"parts": len(parts), "findings": len(findings), "unexplained": len(open_)}))
    return 1 if open_ else 0


if __name__ == "__main__":
    sys.exit(main())
