#!/usr/bin/env python3
"""Which of TYR's catalogue points fall in another country in the release than in World Polygons 11.4?

These are the places where the precision of a border matters to a traveller (R060 (3)). A row is a question, not an
error: a bridge or a tunnel stands on the line by nature, and the point itself may be off by hundreds of metres.

The points are read from a tab-separated file "id, name, lon, lat" outside the repository. It was written on 2026-12-22
from TYR's development database, read only:
    select id, name, st_x(g), st_y(g) from (select id, name, st_pointonsurface(coalesce(pin, location)) g
      from experiences where coalesce(pin, location) is not null and not coalesce(gone, false) and merged_into_id is null) t

Writes cache/points_check.csv: it names places of a catalogue that is not public, so it stays out of git and out of the
package; publish its counts only. Run from the repository root (about 10 seconds; needs shapely, pyproj):
    python experiments/release-draft/check_points.py <points.tsv> [placed.csv]
With a second file it also writes there which territory every place stands in, at full precision: GADM's units, the own
outlines and the added land, not the simplified map; what D073 moved is read off the drawn map (run render_map.py and
export_viewer_data.py first). That list is the consumer's and stays outside the repository. "how" is
"nearest" for a point on no land at all (a bridge, a wreck, an islet below the floor of D083): the nearest territory within
5 km; empty: none is that near.
"""
from __future__ import annotations

import csv
import json
import math
import sqlite3
import sys
from concurrent.futures import ProcessPoolExecutor
from multiprocessing import get_context
from pathlib import Path

import shapely

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "data" / "names"))
import lists  # noqa: E402
from added_land_D081 import GADM, ROOT, WP, gpkg_geometry, own_geometries, regions_of_rows  # noqa: E402

MAP = ROOT.parents[1] / "tools" / "map-viewer" / "public" / "data" / "regions.geojson"
TREE = None                # the points; the workers get them by fork


def rows_over_points(span: tuple[int, int]) -> list:
    db = sqlite3.connect(f"file:{GADM}?mode=ro", uri=True)
    out = []
    for fid, blob in db.execute("select fid, geom from gadm_410 where fid > ? and fid <= ?", span):
        geometry = gpkg_geometry(blob)
        if len(TREE.query(geometry)):
            out += [(int(i), fid) for i in TREE.query(geometry, predicate="contains")]
    return out


def added_land(held: dict, how: dict, points) -> None:
    """The points on land GADM lacks: the own land files, then the pieces of D081, one feature on each line."""
    free = [i for i in range(len(points)) if not held.get(i)]
    tree = shapely.STRtree(points[free])
    sources = {r["file"]: r["region"] for r in csv.DictReader((ROOT / "release" / "geometry" / "sources.csv").open(encoding="utf-8"))}
    for path in sorted((ROOT / "release" / "geometry" / "land").glob("*.geojson")):
        for f in json.loads(path.read_text(encoding="utf-8"))["features"]:
            for k in tree.query(shapely.from_geojson(json.dumps(f["geometry"])), predicate="covers"):
                held[free[k]], how[free[k]] = sources[path.name], "land"
    with (ROOT / "release" / "added_land_D081.geojson").open(encoding="utf-8") as lines:
        for line in lines:
            line = line.strip().strip(",")
            if line.startswith('{"type":"Feature"'):
                g = shapely.from_geojson(line)
                hits = tree.query(g, predicate="covers")
                if len(hits):
                    region = json.loads(line)["properties"]["region_id"]
                    for k in hits:
                        held[free[k]], how[free[k]] = region, "land"


def moved_with_a_rim(held: dict, how: dict, points) -> None:
    """The points on a strip that an outline cut off and D073 gave to a neighbour: only the drawn map knows its shape."""
    pairs = {(r["donor"], r["receiver"]) for r in csv.DictReader((ROOT / "release" / "cut_off_D073.csv").open(encoding="utf-8"))
             if r["outcome"] == "moved"}
    drawn = {f["properties"]["id"]: f["geometry"] for f in json.loads(MAP.read_text(encoding="utf-8"))["features"]}
    for receiver in sorted({to for _, to in pairs} & set(drawn)):
        for part in shapely.get_parts(shapely.from_geojson(json.dumps(drawn[receiver]))):
            for i in map(int, TREE.query(part, predicate="contains")):
                if (held.get(i), receiver) in pairs:
                    held[i], how[i] = receiver, "land"


def nearest(held: dict, how: dict, points, clip: dict) -> None:
    """A point on no land: the nearest GADM unit's region, or the region whose own outline takes land from it there, if the
    drawn map has that one nearer (an islet of a claimed group is not its donor's)."""
    drawn = {f["properties"]["id"]: f["geometry"] for f in json.loads(MAP.read_text(encoding="utf-8"))["features"]}
    shapes = {}

    def away(region, x, y, kx):
        if region not in drawn:
            return math.inf
        if region not in shapes:
            shapes[region] = shapely.from_geojson(json.dumps(drawn[region]))
        g = shapely.clip_by_rect(shapes[region], x - 0.06 / kx, y - 0.06, x + 0.06 / kx, y + 0.06)
        return math.inf if g.is_empty else shapely.distance(
            shapely.transform(g, lambda c: (c - (x, y)) * (111.32 * kx, 110.57)), shapely.Point(0, 0))

    gadm = sqlite3.connect(f"file:{GADM}?mode=ro", uri=True)
    region_of, *_ = regions_of_rows(gadm)
    for i in range(len(points)):
        if held.get(i):
            continue
        x, y = points[i].x, points[i].y
        kx = max(math.cos(math.radians(y)), 0.05)
        best = (5.0, "")
        for fid, blob in gadm.execute(
                "select f.fid, f.geom from gadm_410 f join rtree_gadm_410_geom r on f.fid = r.id where r.minx <= ? and r.maxx >= ? "
                "and r.miny <= ? and r.maxy >= ?", (x + 0.05 / kx, x - 0.05 / kx, y + 0.05, y - 0.05)):
            if region_of.get(fid):
                g = shapely.transform(shapely.clip_by_rect(gpkg_geometry(blob), x - 0.06 / kx, y - 0.06, x + 0.06 / kx, y + 0.06),
                                      lambda c: (c - (x, y)) * (111.32 * kx, 110.57))
                if not g.is_empty:
                    best = min(best, (shapely.distance(g, shapely.Point(0, 0)), region_of[fid]))
        if best[1]:
            takers = [(away(r, x, y, kx), r) for r, donors in clip.items() if best[1] in donors]
            if takers and min(takers)[0] < away(best[1], x, y, kx):
                best = min(takers)
            held[i], how[i] = best[1], "nearest"


def main() -> int:
    global TREE
    rows = [r for r in csv.reader(open(sys.argv[1], encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE) if len(r) == 4]
    points = shapely.points([[float(r[2]), float(r[3])] for r in rows])
    TREE = shapely.STRtree(points)
    gadm = sqlite3.connect(f"file:{GADM}?mode=ro", uri=True)
    region_of, *_ = regions_of_rows(gadm)
    top = gadm.execute("select max(fid) from gadm_410").fetchone()[0]
    step = top // 24 + 1
    with ProcessPoolExecutor(3, mp_context=get_context("fork")) as pool:
        held = {i: region_of.get(fid, "") for chunk in
                pool.map(rows_over_points, [(i, i + step) for i in range(0, top, step)]) for i, fid in chunk}
    clip = {}                  # an own outline wins only over the regions it may take land from
    for m in csv.DictReader((ROOT / "release" / "membership.csv").open(encoding="utf-8")):
        if m["source"] == "custom geometry":
            clip.setdefault(m["region_id"], set()).update(m["clip_to"].split())
    for outline, region in own_geometries(gadm, region_of)[0]:
        for i in TREE.query(outline, predicate="contains"):
            if held.get(int(i), "") in clip.get(region, set()) | {""}:
                held[int(i)] = region
    how = {i: "land" for i in held}
    if len(sys.argv) > 2:
        moved_with_a_rim(held, how, points)
        added_land(held, how, points)
        nearest(held, how, points, clip)
        with open(sys.argv[2], "w", encoding="utf-8", newline="") as handle:
            w = csv.writer(handle, lineterminator="\n")
            w.writerow(["place_id", "territory", "how"])
            w.writerows([r[0], held.get(i, ""), how.get(i, "")] for i, r in enumerate(rows))
        held = {i: t for i, t in held.items() if how[i] == "land"}
    alpha2 = {c["alpha_3"]: c["alpha_2"] for c in
              lists.iso()}
    country = {r["region_id"]: {r["controller"], r["country_code"], r["region_id"], *r["claimants"].split()}
               for r in csv.DictReader((ROOT / "release" / "regions.csv").open(encoding="utf-8"))}
    state = {"AX": "FI", "EH": "MA", "SJ": "NO"}   # drawn by World Polygons as a part of its state

    out = []
    wp = sqlite3.connect(f"file:{WP}?mode=ro", uri=True)
    for code, blob in wp.execute("select GENC_3, geom from DoS_WP_11_4"):
        code = alpha2.get(code, "")
        for part in gpkg_geometry(blob).geoms if code else []:
            for i in TREE.query(part, predicate="contains"):
                region = held.get(int(i), "")
                if region and code not in country.get(region, set()) | {state.get(region, "")}:
                    metres = round(part.exterior.distance(points[i]) * 111_000)     # rough: degrees, not projected
                    out.append([rows[i][0], rows[i][1], rows[i][2], rows[i][3], region, code, metres])
    out.sort(key=lambda r: (r[4], r[5], -r[6], r[0]))
    with (ROOT / "cache" / "points_check.csv").open("w", encoding="utf-8", newline="") as handle:
        w = csv.writer(handle, lineterminator="\n")
        w.writerow(["place_id", "name", "lon", "lat", "region", "world_polygons", "about_m_inside"])
        w.writerows(out)
    print(json.dumps({"points": len(rows), "in_a_region": len(held), "in_another_country": len(out)}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
