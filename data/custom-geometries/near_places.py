#!/usr/bin/env python3
"""Where the border between two countries is exact because a place stands near it (D106, spec R060): writes near_places.json.

GADM draws many borders some hundred metres off. Near a place of the consumer the border has to follow a source that
draws it. For every place within 1 km of a border that both sides agree on (LSIB 11.4, rank 1), in GADM or in LSIB, this
takes the square of 1 km each way, widened to whole hundredths of a degree. Where GADM gives land in it to another
country than World Polygons 11.4, the square is listed for the country that World Polygons names. build.py then cuts that
country's polygon to its squares: an own outline like the others, which takes land only from the neighbours named in
donors. Land only changes hands, so neither a gap nor an overlap can arise where a square ends.

Left out, and reported: squares that touch disputed land (its line is no agreed border), and the places of
near_places_left_out.csv, each with its reason.

The places are the consumer's and are not in this repository; near_places.json holds squares without names.
    python data/custom-geometries/near_places.py <points.tsv>      # id, name, lon, lat; about a minute
"""
from __future__ import annotations

import csv
import json
import os
import sqlite3
import sys
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from math import ceil, cos, floor, radians
from pathlib import Path

import shapely

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(REPO / "data" / "names"))
import lists  # noqa: E402

GADM = Path(os.environ.get("GADM_GPKG", REPO.parent / "track-your-regions" / "deployment" / "gadm_410.gpkg"))
WP = HERE / "cache" / "WorldPolygons11_4.gpkg"
REGIONS = REPO / "experiments" / "release-draft" / "release"
METRES = 1000
LEAST_KM2 = 0.0001          # 100 m²: less is one line drawn with other vertices
NO_CODE = {"Spain": "ESP"}  # World Polygons gives Spain no code


def geometry(blob: bytes):
    return shapely.make_valid(shapely.from_wkb(blob[8 + {0: 0, 1: 32, 2: 48, 3: 48, 4: 64}[(blob[3] >> 1) & 7]:]))


def land(g):
    return shapely.union_all([p for p in shapely.get_parts(shapely.get_parts(g)) if p.geom_type == "Polygon"])


def reach(y: float) -> tuple[float, float]:
    return METRES / (111_320 * cos(radians(y))), METRES / 110_574


def square(x: float, y: float) -> tuple:
    dx, dy = reach(y)
    down, up = (lambda v: floor(round(v * 100, 6)) / 100), (lambda v: ceil(round(v * 100, 6)) / 100)
    return down(x - dx), down(y - dy), up(x + dx), up(y + dy)


def rows_near(db, box: tuple) -> list:
    x0, y0, x1, y1 = box
    return db.execute("select f.fid, f.GID_0, f.GID_1, f.GID_2, f.geom from gadm_410 f join rtree_gadm_410_geom r on f.fid = r.id "
                      "where r.minx <= ? and r.maxx >= ? and r.miny <= ? and r.maxy >= ?", (x1, x0, y1, y0)).fetchall()


def near_a_border(points: list) -> list:
    """The points within 1 km of an agreed border, by LSIB, or by GADM where LSIB draws an agreed one within 5 km."""
    wp = sqlite3.connect(f"file:{WP}?mode=ro", uri=True)
    lines, ranks = [], []
    for blob, rank in wp.execute("select geom, RANK from DoS_LSIB_11_4"):
        for part in shapely.get_parts(shapely.from_wkb(blob[8 + {0: 0, 1: 32, 2: 48, 3: 48, 4: 64}[(blob[3] >> 1) & 7]:])):
            xy = shapely.get_coordinates(part)
            for k in range(0, len(xy) - 1, 200):
                lines.append(shapely.linestrings(xy[k:k + 201]))
                ranks.append(str(rank))
    tree, out = shapely.STRtree(lines), []
    gadm = sqlite3.connect(f"file:{GADM}?mode=ro", uri=True)
    for pid, name, x, y in points:
        dx, dy = reach(y)
        best = (5000, "")
        for i in tree.query(shapely.box(x - 5 * dx, y - 5 * dy, x + 5 * dx, y + 5 * dy)):
            xy = (shapely.get_coordinates(lines[i]) - (x, y)) / (dx, dy) * METRES
            best = min(best, (float(shapely.distance(shapely.linestrings(xy), shapely.Point(0, 0))), ranks[i]))
        if best[1] != "1":
            continue
        if best[0] > METRES:
            disk = shapely.transform(shapely.Point(0, 0).buffer(1), lambda c: c * (dx, dy) + (x, y))
            rows = rows_near(gadm, disk.bounds)
            if len({r[1] for r in rows}) < 2 or len({r[1] for r in rows if geometry(r[4]).intersects(disk)}) < 2:
                continue
        out.append((pid, name, x, y))
    return out


def moves(task: tuple) -> list:
    """(square, donor territory, km², whether the place itself lies on the land) for one World Polygons country."""
    fid, code, places, owner = task
    wp, gadm = (sqlite3.connect(f"file:{p}?mode=ro", uri=True) for p in (WP, GADM))
    blob, = wp.execute("select geom from DoS_WP_11_4 where fid = ?", (fid,)).fetchone()
    whole, out = shapely.from_wkb(blob[8 + {0: 0, 1: 32, 2: 48, 3: 48, 4: 64}[(blob[3] >> 1) & 7]:]), []
    for pid, name, x, y in places:
        box = square(x, y)
        here = shapely.clip_by_rect(whole, *box)
        if here.is_empty:
            continue
        here, taken = land(shapely.make_valid(here)), defaultdict(list)
        for _, g0, g1, g2, b in rows_near(gadm, box):
            if g0 != code:
                part = land(shapely.clip_by_rect(geometry(b), *box).intersection(here))
                if not part.is_empty:
                    taken[owner.get(g2) or owner.get(g1) or owner.get(g0) or ""].append(part)
        for donor, parts in taken.items():
            g = shapely.union_all(parts)
            out.append((fid, pid, name, box, donor, g.area * 111.32 * 110.574 * cos(radians(y)), g.covers(shapely.Point(x, y))))
    return out


def main() -> None:
    rows = csv.reader(open(sys.argv[1], encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE)
    points = sorted(((r[0], r[1], float(r[2]), float(r[3])) for r in rows), key=lambda r: (round(r[2]), r[3], r[0]))
    left_out = {r["place_id"]: r["reason"] for r in csv.DictReader((HERE / "near_places_left_out.csv").open(encoding="utf-8"))}
    owner = {m["unit"]: m["region_id"] for m in csv.DictReader((REGIONS / "membership.csv").open(encoding="utf-8"))
             if m["source"] == "GADM 4.1" and m["role"] == "include"}
    alpha2 = {c["alpha_3"]: c["alpha_2"] for c in lists.iso()}
    outlines = [shapely.union_all([shapely.from_geojson(json.dumps(f["geometry"])) for f in json.loads(
        (HERE / r["file"]).read_text())["features"]]) for r in csv.DictReader((HERE / "sources.csv").open(encoding="utf-8"))
        if r["region"].startswith("area/")]
    disputed = shapely.STRtree(outlines)
    with ProcessPoolExecutor(3) as pool:
        n = len(points) // 24 + 1
        near = [p for part in pool.map(near_a_border, [points[i:i + n] for i in range(0, len(points), n)]) for p in part]
        gadm = sqlite3.connect(f"file:{GADM}?mode=ro", uri=True)
        kept, beside = [], []
        for p in near:
            box = square(p[2], p[3])
            units = {owner.get(g2) or owner.get(g1) or owner.get(g0) or "" for _, g0, g1, g2, b in rows_near(gadm, box)
                     if geometry(b).intersects(shapely.box(*box))}
            touches = any(u.startswith("area/") for u in units) or len(disputed.query(shapely.box(*box), predicate="intersects"))
            (beside if touches else kept).append(p)
        kept = [p for p in kept if p[0] not in left_out]
        wp = sqlite3.connect(f"file:{WP}?mode=ro", uri=True)
        tasks = []
        for fid, name, code, x0, x1, y0, y1 in wp.execute(
                "select f.fid, f.WP_Name, f.GENC_3, r.minx, r.maxx, r.miny, r.maxy from DoS_WP_11_4 f "
                "join rtree_DoS_WP_11_4_geom r on r.id = f.fid order by f.fid"):
            code = NO_CODE.get((name or "").strip(), code)
            hits = [p for p in kept if x0 <= square(p[2], p[3])[2] and x1 >= square(p[2], p[3])[0]
                    and y0 <= square(p[2], p[3])[3] and y1 >= square(p[2], p[3])[1]]
            if code in alpha2 and hits:                    # not a condominium or a zone: they are nobody's to give land to
                tasks.append((fid, code, hits, owner))
        found = [m for part in pool.map(moves, tasks) for m in part]
    code_of = {t[0]: t[1] for t in tasks}
    by_fid = defaultdict(list)
    for m in found:
        if m[5] >= LEAST_KM2 and m[4]:
            by_fid[m[0]].append(m)
    out = []
    for fid, ms in sorted(by_fid.items(), key=lambda kv: alpha2[code_of[kv[0]]]):
        out.append({"region": alpha2[code_of[fid]], "fid": fid, "donors": sorted({m[4] for m in ms}),
                    "squares": sorted({tuple(m[3]) for m in ms})})
    body = ",\n".join("  " + json.dumps(o, ensure_ascii=False) for o in out)
    (HERE / "near_places.json").write_text(
        '{\n "description": "Squares near places of the consumer in which the border follows World Polygons 11.4 (D106); written by near_places.py",\n'
        f' "places_near_a_border": {len(near)},\n "beside_disputed_land": {len(beside)},\n "left_out": {len(left_out)},\n'
        f' "countries": [\n{body}\n ]\n}}\n', encoding="utf-8")
    print(f"{len(near)} places within {METRES} m of an agreed border; {len(out)} countries gain land in "
          f"{len({s for o in out for s in o['squares']})} squares, {sum(m[5] for m in found):.1f} km² (squares may overlap)")
    print("beside disputed land, left to its outlines:", "; ".join(f"{p[0]} {p[1]}" for p in beside))
    for m in found:
        if m[6]:
            print(f"changes country: {m[1]} {m[2]}: {m[4]} > {alpha2[code_of[m[0]]]}")


if __name__ == "__main__":
    main()
