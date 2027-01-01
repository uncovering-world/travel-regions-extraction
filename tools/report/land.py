#!/usr/bin/env python3
"""The land of the political territories for the report, from open sources only.

The edition's own map is made of GADM, whose terms forbid to pass it on, so the report, which is meant to be passed on, draws
the same territories from what may be: the set made from nothing (World Polygons of the US State Department, Natural
Earth, OpenStreetMap), the project's own outlines (release/geometry) and, for the lands named in land.csv, Natural Earth.
It is a picture: borders are simplified to about a kilometre, and islets that are neither disputed nor the largest of
their territory are left out.

    python tools/report/land.py SET        SET is the folder set/ of a run from nothing (docs/release-process.md)
    python tools/report/land.py --check    how far land.json agrees with the edition's map (needs the drawn map)

Writes tools/report/land.json: {territory: [[ring, ...], ...]}, each ring a string of zigzag varints in base64, the steps
from point to point in 1e-5 degrees. Needs shapely 2.1 and about 8 GB of memory.
"""
import base64
import csv
import json
import pickle
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
import shapely
from shapely.geometry import Polygon
from shapely.ops import split

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
RELEASE = REPO / "experiments/release-draft/release"
DRAWN = REPO / "tools/map-viewer/public/data/regions.geojson"
TOLERANCE, SMALLEST = 0.01, 5e-5         # degrees; square degrees, about half a square kilometre


def read(path):
    with open(path, encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def features(path):
    """One feature on a line, as the set is written; else the whole file."""
    with open(path, encoding="utf-8") as handle:
        for line in handle:
            line = line.strip().rstrip(",")
            if line.startswith('{"type": "Feature", '):
                f = json.loads(line)
                yield f["properties"], shapely.from_geojson(json.dumps(f["geometry"]))


def whole(path):
    return [(f["properties"], shapely.make_valid(shapely.from_geojson(json.dumps(f["geometry"]))))
            for f in json.loads(Path(path).read_text(encoding="utf-8"))["features"] if f["geometry"]]


def polygons(g):
    return shapely.multipolygons([p for p in shapely.get_parts(shapely.make_valid(g)) for p in shapely.get_parts(p)
                                  if p.geom_type == "Polygon"])


def km2(g):
    y = shapely.get_coordinates(shapely.centroid(g))
    return 0.0 if g.is_empty else float(g.area * np.cos(np.radians(y[0][1])) * 12364)


def natural_earth(name):
    found = list((REPO / "experiments").glob(f"*/cache/{name}.geojson"))
    if not found:
        sys.exit(f"{name}.geojson is in no cache: run make package first")
    return whole(found[0])


def encode(ring):
    steps = np.diff(np.rint(np.asarray(ring) * 1e5).astype(np.int64), axis=0, prepend=[[0, 0]]).ravel()
    out = bytearray()
    for v in ((steps << 1) ^ (steps >> 63)).tolist():
        while v > 127:
            out.append(v & 127 | 128)
            v >>= 7
        out.append(v)
    return base64.b64encode(bytes(out)).decode()


def decode(text):
    values, n, shift = [], 0, 0
    for b in base64.b64decode(text):
        n |= (b & 127) << shift
        shift += 7
        if b < 128:
            values.append((n >> 1) ^ -(n & 1))
            n = shift = 0
    return np.cumsum(np.array(values).reshape(-1, 2), axis=0) / 1e5


def simplified(path, used):
    """The set with neighbours simplified together, so that no gaps open between them, and the lands of `used` as they are.
    Two minutes; kept in out/ until the set or land.csv changes."""
    key = (str(path), path.stat().st_mtime, TOLERANCE, sorted(used))
    kept = HERE / "out" / "simplified.pickle"
    if kept.exists():
        was, theirs, simple = pickle.loads(kept.read_bytes())
        if was == key:
            return theirs, simple
    names, raw = [], []
    for p, g in features(path):
        names.append(p["territory"])
        raw.append(g)
    print(len(names), "territories of the set,", sum(map(shapely.get_num_coordinates, raw)), "points", flush=True)
    tree = shapely.STRtree(raw)
    alone = {names[i] for i, g in enumerate(raw) if km2(g) < 2000 and len(tree.query(g, predicate="intersects")) == 1}
    theirs = {n: g for n, g in zip(names, raw) if n in used}
    simple = dict(zip(names, shapely.coverage_simplify(raw, TOLERANCE)))
    simple.update({n: shapely.simplify(g, TOLERANCE / 10) for n, g in zip(names, raw) if n in alone})    # atolls
    kept.parent.mkdir(exist_ok=True)
    kept.write_bytes(pickle.dumps((key, theirs, simple)))
    return theirs, simple


def make(folder):
    regions = {r["region_id"]: r for r in read(RELEASE / "regions.csv")}
    picked = defaultdict(list)
    for r in read(HERE / "land.csv"):
        picked[r["region"]].append((r["source"], r["feature"]))
    used = {n for rows in picked.values() for s, n in rows if s == "set"}
    theirs, simple = simplified(folder / "territories.geojson", used)

    ne = {"ne_disputed": {f"{p['NAME']}|{p['BRK_NAME']}": g for p, g in natural_earth("ne_10m_admin_0_disputed_areas")},
          "ne_admin1": {}}
    for p, g in natural_earth("ne_10m_admin_1_states_provinces"):
        if p["admin"] in ("Ukraine", "Russia"):
            ne["ne_admin1"][p["name"]] = g

    rows = read(folder / "territories.csv")
    base = defaultdict(list)                 # the land a country has or claims in the set
    for r in rows:
        for c in {r["territory"], r["country"], r["holder"], *r["claimants"].split()}:
            base[c].append(simple[r["territory"]])
    base = {c: shapely.union_all(g) for c, g in base.items() if c in regions}
    own = defaultdict(list)
    for r in read(RELEASE / "membership.csv"):
        if r["source"] == "custom geometry":
            own[r["region_id"]].append((RELEASE / "geometry" / r["unit"], r["clip_to"].split()))

    out = {i: polygons(shapely.union_all([shapely.make_valid(theirs[n] if s == "set" else ne[s][n]) for s, n in v]))
           for i, v in picked.items()}
    later = [i for i in regions if i not in simple and (i not in picked or i == "area/golan-heights")]
    for i in sorted(later, key=lambda i: any("/" in d for _, clip in own[i] for d in clip)):
        shapes = [out[i]] if i in out else []
        for path, clip in own[i]:
            land = shapely.union_all([base[d] if d in base else out[d] for d in clip if d in base or d in out]) if clip else None
            f = json.loads(path.read_text(encoding="utf-8"))["features"]
            g = shapely.union_all([shapely.make_valid(shapely.from_geojson(json.dumps(x["geometry"]))) for x in f])
            if g.geom_type == "LineString":  # a dividing line stands for the donors' land on the side of its point (D066)
                point = shapely.Point(f[0]["properties"]["holder_point"]["lonlat"])
                g = shapely.union_all([p for p in split(polygons(land), g).geoms if p.contains(point)])
            # an islet that the coarse coast has lost stays as it is
            shapes += [p if land is None or not shapely.intersects(p, land) else shapely.intersection(p, land)
                       for p in shapely.get_parts(polygons(g))]
        if not shapes:
            sys.exit(f"{i}: no outline; give it a row in land.csv")
        out[i] = polygons(shapely.union_all(shapes))
    taken = []
    for i in sorted(out, key=lambda i: out[i].area):      # a small land inside a large one stays whole
        g = shapely.simplify(out[i], min(TOLERANCE, max(out[i].area, 1e-9) ** 0.5 / 120))
        out[i] = polygons(shapely.difference(g, shapely.union_all(taken)) if taken else g)
        taken.append(out[i])

    # what the set cuts out and the edition does not goes back to the country it lies in
    back, above = defaultdict(list), shapely.union_all(taken)
    placed = {**{r["place"]: r["drawn_with"] for r in read(folder.parent / "decided.csv")},
              **{r["territory"]: r["country"] if r["country"] != "none" else r["holder"] for r in rows}}
    for n, g in simple.items():
        if n in regions or n in used or shapely.intersection(g, above).area > 0.8 * g.area:
            continue
        home = placed.get(n, "")
        if home not in regions:
            beside = {i: shapely.intersection(shapely.boundary(g), simple[i]).length for i in regions if i in simple
                      and shapely.box(*shapely.bounds(simple[i])).intersects(g)}
            home = max(beside, key=beside.get, default="")
            if not home or not beside[home]:
                print(f"{n}: left out of the picture")
                continue
            print(f"{n}: in the picture with {home}, its longest neighbour")
        back[home].append(g)
    for i in regions:
        if i not in out:
            parts = shapely.get_parts(polygons(shapely.difference(shapely.union_all([simple[i], *back[i]]), above)))
            size = shapely.area(parts)
            out[i] = shapely.multipolygons(parts[(size > SMALLEST) | (size == size.max()) | (size.sum() < 0.3)])
    write = {i: [[encode(shapely.get_coordinates(r)[:-1]) for r in (p.exterior, *p.interiors)]
                 for p in shapely.get_parts(out[i]) if not p.is_empty] for i in regions}
    empty = [i for i, p in write.items() if not p]
    if empty:
        sys.exit(f"no land left: {empty}")
    path = HERE / "land.json"
    path.write_text("{\n" + ",\n".join(f"{json.dumps(i)}:{json.dumps(p, separators=(',', ':'))}" for i, p in write.items()) + "\n}\n",
                    encoding="utf-8")
    print(f"{len(write)} territories, {path.stat().st_size / 1e6:.1f} MB")


def check():
    """Which territories of the picture are somewhere else than on the edition's map."""
    ours = {p["id"]: g for p, g in whole(DRAWN)}
    land = json.loads((HERE / "land.json").read_text(encoding="utf-8"))
    rows = []
    for i, parts in land.items():
        g = shapely.make_valid(shapely.multipolygons([Polygon(decode(p[0]), [decode(h) for h in p[1:]]) for p in parts]))
        both = shapely.intersection(g, ours[i]).area
        rows.append((both / (g.area + ours[i].area - both), i, km2(ours[i]), km2(g), shapely.distance(g, ours[i])))
    for same, i, a, b, far in sorted(rows)[:60]:
        if same < 0.9:
            print(f"{same:.2f}  {i:42} edition {a:10.1f} km2, picture {b:10.1f} km2, apart {far:.3f} deg")
    lost = [r for r in rows if r[4] > 0]
    print(len(rows), "territories;", sum(r[0] >= 0.9 for r in rows), "share nine tenths of their land or more;", len(lost), "do not touch")
    return 1 if lost else 0


if __name__ == "__main__":
    sys.exit(check() if sys.argv[1:] == ["--check"] else make(Path(sys.argv[1]).resolve()))
