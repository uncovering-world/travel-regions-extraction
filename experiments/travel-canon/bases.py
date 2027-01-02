#!/usr/bin/env python3
"""ERP, variant "bases first" (#39): choose the places people stay at, then give all land to the base it is reached from soonest.

Travel time comes from the motorized friction surface 2020 of the Malaria Atlas Project (CC BY; minutes per metre, about 1 km;
the sea has the speed of a ship), cut out by cut_out() into cache/. Rules, in order:

  1. Things to do and beds are the listings of Wikivoyage's articles (destinations.py): a sight 1.5 hours, something to do 3,
     an article by itself 3, nine hours a day. What there is to do within `around` hours of a small area is its pull.
  2. Detached land with at least `least` days of things to do has bases of its own, and no region crosses the water to it.
     Other islands go with the land they are reached from soonest.
  3. Small areas are taken by the number of places to sleep listed in them, most first. One becomes a base if its pull is at
     least `least` days and no base on the same land is nearer than `apart` hours.
  4. Every small area goes to the base it is reached from soonest.
     Second variant, by_contents(): the distance is not fixed. A base holds as many hours around it as it takes to find `trip`
     days of things to do, at least `low` and at most `high` hours; no base stands inside the hours another one holds.
  5. First variant only: a region with less than `least` days is dissolved, weakest first, and its areas go to the next base.
"""
import csv
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
import shapely
from PIL import Image
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components, dijkstra

import first_look
import measure
import tree

HERE = Path(__file__).resolve().parent
WCS = ("https://data.malariaatlas.org/geoserver/ows?service=WCS&version=2.0.1&request=GetCoverage"
       "&coverageId=Explorer__2020_motorized_friction_surface&format=image/geotiff&subset=Long({},{})&subset=Lat({},{})")
# west, east, south, north, and how much coarser than 1 km the travel times are (a large country does not fit otherwise)
BOX = {"it": (6, 19, 35, 47.5, 1), "th": (97, 106, 5, 21, 1), "jp": (122, 154, 24, 46, 2), "np": (80, 88.5, 26, 31, 1),
       "tz": (29, 41, -12, 0, 1), "gb": (-9, 2, 49, 61, 1), "id": (95, 141.1, -11.1, 6.1, 2), "ru": (19, 180, 41, 82, 6)}
LEVEL = {"it": ("ITA", 3), "th": ("THA", 2), "jp": ("JPN", 2), "np": ("NPL", 4), "tz": ("TZA", 2), "gb": ("GBR", 2), "id": ("IDN", 2), "ru": ("RUS", 2)}


def cut_out(name):
    path = HERE / f"cache/friction_{name}.tif"
    if not path.exists():
        subprocess.run(["curl", "-sf", "-m", "300", "-A", "territory-set-research/1.0", "-o", path, WCS.format(*BOX[name][:4]) + (f"&scalefactor={1 / BOX[name][4]}" if BOX[name][4] > 1 else "")], check=True)
    return np.array(Image.open(path), dtype=float)


class Country(first_look.Land):
    """Small areas with what there is to do in them (days) and where to sleep (beds)."""

    def __init__(self, name):
        self.rows = first_look.areas(*LEVEL[name])
        self.shape = np.array([r[3] for r in self.rows])
        c = shapely.point_on_surface(self.shape)
        self.x, self.y = shapely.get_x(c), shapely.get_y(c)
        tree = shapely.STRtree(self.shape)
        west, east, south, north, _ = BOX[name]
        got = [r for r in csv.DictReader((HERE / "cache/destinations.csv").open()) if r["lat"] and r["kind"] in ("city", "park", "district", "airport", "")
               and west <= float(r["lon"]) <= east and south <= float(r["lat"]) <= north]
        points = shapely.points([(float(r["lon"]), float(r["lat"])) for r in got])
        self.days, self.beds, self.chief = np.zeros(len(self.rows)), np.zeros(len(self.rows)), {}
        # half a km lets in a town on a roughly drawn shore, not the one across the border river
        for i, j in tree.query_nearest(points, max_distance=0.005, all_matches=False).T:
            r = got[i]
            self.days[j] += (3 + 1.5 * int(r["see"]) + 3 * int(r["do"])) / 9
            beds = int(r["sleep"])
            self.beds[j] += beds
            if beds >= self.chief.get(j, (-1,))[0]:
                self.chief[j] = (beds, r["title"], float(r["lon"]), float(r["lat"]))
        for j, (_, _, x, y) in self.chief.items():             # travel starts at the town, not in the middle of its area
            self.x[j], self.y[j] = x, y
        self.sights = len(got)
        a, b = tree.query(self.shape, predicate="dwithin", distance=0.002)
        self.near = {i: set() for i in range(len(self.rows))}
        for i, j in zip(a, b):
            if i != j:
                self.near[int(i)].add(int(j))
        self.by_land = {i: v | {i} for i, v in self.near.items()}

    def name(self, i):
        return self.chief[i][1] if i in self.chief else self.rows[i][2]


class Travel:
    """Hours between the small areas of a country over the friction surface."""

    def __init__(self, name, land, limit=12):
        grid = cut_out(name)
        high, wide = grid.shape
        west, east, south, north, _ = BOX[name]
        step = (east - west) / wide
        grid[grid <= 0] = np.nan
        lat = north - (np.arange(high) + 0.5) * step
        down, right = 111200 * step, 111300 * step * np.cos(np.radians(lat))
        number = np.arange(high * wide).reshape(high, wide)
        rows, cols, hours = [], [], []
        for dy, dx in ((0, 1), (1, 0), (1, 1), (1, -1)):
            a = (slice(0, high - dy), slice(max(0, -dx), wide - max(0, dx)))
            b = (slice(dy, high), slice(max(0, dx), wide - max(0, -dx)))
            far = np.hypot(dy * down, dx * right[a[0]])[:, None]
            t = (grid[a] + grid[b]) / 2 * far / 60
            ok = np.isfinite(t)
            rows.append(number[a][ok]), cols.append(number[b][ok]), hours.append(t[ok])
        n = high * wide
        graph = coo_matrix((np.concatenate(hours), (np.concatenate(rows), np.concatenate(cols))), shape=(n, n)).tocsr()
        y = np.clip(((north - land.y) / step).astype(int), 0, high - 1)
        x = np.clip(((land.x - west) / step).astype(int), 0, wide - 1)
        self.at, self.graph, self.limit, self.known = number[y, x], graph, limit, {}

    def hours(self, i):
        if i not in self.known:
            self.known[i] = dijkstra(self.graph, directed=False, indices=int(self.at[i]), limit=self.limit)[self.at].astype(np.float32)
        return self.known[i]


def pieces(land):
    """Number of the piece of connected land each small area is on. Areas of several islands count by their neighbours on land."""
    links = [(i, j) for i, near in land.by_land.items() for j in near]
    a, b = np.array(links).T
    return connected_components(coo_matrix((np.ones(len(a)), (a, b)), shape=(len(land.rows),) * 2), directed=False)[1]


def bases(land, travel, apart=3, least=3, around=1):
    n, piece = len(land.rows), pieces(land)
    worth = np.bincount(piece, land.days)
    own = worth >= least                                                       # rule 2
    home = np.where(own[piece], piece, -1)
    chosen = []
    for i in sorted(np.flatnonzero(land.beds > 0), key=lambda i: (-land.beds[i], -land.days[i], i)):
        if home[i] < 0 or any(home[j] == home[i] and travel.hours(j)[i] < apart for j in chosen):
            continue
        first = not any(home[j] == home[i] for j in chosen)
        if first or land.days[(travel.hours(i) <= around) & (home == home[i])].sum() >= least:
            chosen.append(int(i))
    while True:
        t = np.array([np.where((home == home[b]) | (home < 0), travel.hours(b), np.inf) for b in chosen])
        lost = ~np.isfinite(t.min(axis=0))
        for i in np.flatnonzero(lost):                                         # no way within the limit: by the straight line
            t[:, i] = [1000 + land.hours(i, b) if home[i] in (-1, home[b]) else np.inf for b in chosen]
        of = t.argmin(axis=0)
        got = np.bincount(of, land.days, len(chosen))
        alone = [sum(home[c] == home[b] for c in chosen) == 1 for b in chosen]
        weak = [(got[k], k) for k in range(len(chosen)) if got[k] < least and not alone[k]]
        if not weak:
            return [np.flatnonzero(of == k).tolist() for k in range(len(chosen))], chosen
        chosen.pop(min(weak)[1])


def by_contents(land, travel, trip=40, low=1, high=6, least=3):
    piece = pieces(land)
    own = np.bincount(piece, land.days) >= least
    home, held, chosen = np.where(own[piece], piece, -1), {}, []

    def holds(i):
        if i not in held:
            t = np.where(home == home[i], travel.hours(i), np.inf)
            order = np.argsort(t, kind="stable")
            k = int(np.searchsorted(np.cumsum(land.days[order]), trip))
            held[i] = float(np.clip(t[order[k]] if k < len(order) else high, low, high))
        return held[i]

    for i in sorted(np.flatnonzero(land.beds > 0), key=lambda i: (-land.beds[i], -land.days[i], i)):
        same = [j for j in chosen if home[j] == home[i]]
        if home[i] >= 0 and all(travel.hours(j)[i] >= holds(j) for j in same) and all(travel.hours(j)[i] >= holds(int(i)) for j in same):
            chosen.append(int(i))
    t = np.array([np.where((home == home[b]) | (home < 0), travel.hours(b), np.inf) for b in chosen])
    for i in np.flatnonzero(~np.isfinite(t.min(axis=0))):
        t[:, i] = [1000 + land.hours(i, b) if home[i] in (-1, home[b]) else np.inf for b in chosen]
    of = t.argmin(axis=0)
    return [np.flatnonzero(of == k).tolist() for k in range(len(chosen)) if (of == k).any()], chosen


def like_tree(land, results, code):
    """The same pairs of destinations as tree.py measures by: guides other than Wikivoyage."""
    t = tree.Tree()
    places = [p for p in t.places(tree.COUNTRY[code]) if t.rows[p]["lat"]]
    pairs = tree.guide_pairs(code, t, places)
    points = shapely.points([(float(t.rows[p]["lon"]), float(t.rows[p]["lat"])) for p in places])
    near = shapely.STRtree(land.shape).query_nearest(points, all_matches=False)
    area = {places[i]: int(j) for i, j in near.T}
    out = {"pairs together, apart": [len(p) for p in pairs]}
    for how, regions in results.items():
        of = {a: k for k, m in enumerate(regions) for a in m}
        cut = {}
        for p, a in area.items():
            cut.setdefault(of[a], []).append(p)
        out[how] = tree.measure(cut, pairs)
    return out


if __name__ == "__main__":
    name = sys.argv[1]
    land = Country(name)
    travel = Travel(name, land)
    plain, chosen = bases(land, travel)
    out = {"small areas": len(land.rows), "destinations": land.sights, "regions": len(plain), "bases": [land.name(b) for b in chosen],
           "guides": measure.agreement(land, plain, name.upper()), "moved by a quarter": {}}
    results = {"official": first_look.official(land), "bases, 3 h": plain}
    for key, value in {"apart": 3, "least": 3, "around": 1}.items():
        for times in (0.75, 1.25):
            moved, _ = bases(land, travel, **{key: value * times})
            out["moved by a quarter"][f"{key} {value * times:g}"] = [len(moved), first_look.kept(land, plain, moved)]
    spaced, chosen = by_contents(land, travel)
    results = {"official": results["official"], "bases, 3 h": plain, "bases by contents": spaced}
    out["by contents"] = {"regions": len(spaced), "bases": [land.name(b) for b in chosen], "guides": measure.agreement(land, spaced, name.upper()),
                          "moved by a quarter": {}}
    for key, value in {"trip": 40, "low": 1, "high": 6}.items():
        for times in (0.75, 1.25):
            moved, _ = by_contents(land, travel, **{key: value * times})
            out["by contents"]["moved by a quarter"][f"{key} {value * times:g}"] = [len(moved), first_look.kept(land, spaced, moved)]
    out["official"] = [len(results["official"]), measure.agreement(land, results["official"], name.upper())]
    out["by guides other than Wikivoyage: kept together, apart"] = like_tree(land, results, name.upper())
    (HERE / "outputs" / f"bases_{name}.json").write_text(json.dumps(out, indent=1, ensure_ascii=False, default=float) + "\n")
    first_look.draw(land, results, HERE / "cache" / f"bases_{name}.png")
    print(name, json.dumps(out, ensure_ascii=False, default=float))
