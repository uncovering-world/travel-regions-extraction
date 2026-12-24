#!/usr/bin/env python3
"""The area of every political territory as this build makes it: release/areas.csv, and the size distribution.

area = its GADM rows, unsimplified, on the WGS 84 ellipsoid
     + what the own outlines and the cut-off parts (D059-D073) moved, measured on the rendered map (GADM rows simplified
       at 0.001 degrees, about 100 m), so this part is good to a few per cent of the moved land
     + the added land (D081).
The rows' own areas do not depend on the membership and are cached (reading GADM takes minutes).

Run after render_map.py: python3 experiments/release-draft/areas.py   (needs shapely and pyproj)
"""
from __future__ import annotations

import csv
import json
import pickle
import sqlite3
import statistics
from collections import Counter, defaultdict
from pathlib import Path

import pyproj
import shapely

import added_land_D081 as added
import render_map

ROOT = Path(__file__).resolve().parent
RELEASE, CACHE = ROOT / "release", ROOT / "cache"
GEOD = pyproj.Geod(ellps="WGS84")
STEPS = (1, 10, 100, 1_000, 10_000, 100_000, 1_000_000)


def km2(g) -> float:
    return sum(abs(GEOD.geometry_area_perimeter(p)[0]) for p in render_map.polygons(g)) / 1e6


def row_areas(db) -> dict[int, float]:
    store = CACHE / "gadm_row_areas.pickle"
    size = Path(added.GADM).stat().st_size
    if store.exists():
        saved = pickle.loads(store.read_bytes())
        if saved["bytes"] == size:
            return saved["areas"]
    areas = {fid: km2(render_map.gpkg_geometry(blob)) for fid, blob in db.execute("select fid, geom from gadm_410")}
    store.write_bytes(pickle.dumps({"bytes": size, "areas": areas}))
    return areas


def water_rows(db) -> set[int]:
    """Rows GADM's own type calls a water body; it counts them to the countries on the shore like any other unit."""
    kinds = [c[1] for c in db.execute("pragma table_info(gadm_410)") if c[1].startswith("ENGTYPE_")]
    test = " or ".join(f"lower(replace({k}, ' ', '')) = 'waterbody'" for k in kinds)
    return {fid for fid, in db.execute(f"select fid from gadm_410 where {test}")}


def main() -> None:
    regions = {r["region_id"]: r for r in csv.DictReader((RELEASE / "regions.csv").open(encoding="utf-8"))}
    db = sqlite3.connect(f"file:{added.GADM}?mode=ro", uri=True)
    region_of, *_ = added.regions_of_rows(db)
    gadm, new, water = defaultdict(float), defaultdict(float), defaultdict(float)
    wet = water_rows(db)
    for fid, a in row_areas(db).items():
        gadm[region_of.get(fid, "")] += a
        water[region_of.get(fid, "")] += a if fid in wet else 0
    for p in csv.DictReader((RELEASE / "added_land_D081.csv").open(encoding="utf-8")):
        new[p["region_id"]] += float(p["area_km2"])
    drawn = [pickle.loads((ROOT / "cache" / "map" / f"{n}-0.01.pickle").read_bytes())["geoms"] for n in ("united", "final")]
    rows = []
    for rid in sorted(regions):
        before, after = (km2(shapely.from_wkb(d[rid])) if rid in d else 0.0 for d in drawn)
        moved = 0.0 if drawn[0].get(rid) == drawn[1].get(rid) else after - before
        rows.append({"region_id": rid, "area_km2": gadm[rid] + moved + new[rid], "gadm_km2": gadm[rid],
                     "gadm_water_km2": water[rid], "moved_km2": moved, "added_km2": new[rid]})
    if bad := [r["region_id"] for r in rows if r["area_km2"] <= 0]:
        raise SystemExit(f"no area: {bad}")
    with (RELEASE / "areas.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(rows[0])
        writer.writerows([r["region_id"], *(f"{r[k]:.3f}".replace("-0.000", "0.000") for k in list(r)[1:])] for r in rows)
    sizes = [r["area_km2"] for r in rows]
    classes = Counter(sum(s >= x for x in STEPS) for s in sizes)
    names = [f"under {STEPS[0]:,}", *(f"{a:,} to {b:,}" for a, b in zip(STEPS, STEPS[1:])), f"{STEPS[-1]:,} and more"]
    held = Counter(r["controller"] or r["country_code"] or "none" for r in regions.values())
    summary = {"territories": len(rows), "total_km2": round(sum(sizes)), "of_it_gadm_water_km2": round(sum(r["gadm_water_km2"] for r in rows)),
               "gadm_rows_in_no_territory_km2": round(gadm[""], 1),
               "median_km2": round(statistics.median(sizes)), "by_size_km2": {n: classes[i] for i, n in enumerate(names)},
               "smallest": [[r["region_id"], round(r["area_km2"], 2)] for r in sorted(rows, key=lambda r: r["area_km2"])[:10]],
               "largest": [[r["region_id"], round(r["area_km2"])] for r in sorted(rows, key=lambda r: -r["area_km2"])[:5]],
               "countries_with_several": dict((k, n) for k, n in held.most_common() if n > 1)}
    (RELEASE / "areas.json").write_text(json.dumps(summary, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
