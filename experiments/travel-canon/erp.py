#!/usr/bin/env python3
"""ERP as specified (#39), with every part that open data allow: Italy and Thailand.

    GADM_GPKG=<gadm_410.gpkg> python3 experiments/travel-canon/erp.py [it|th]

Specification: docs/local/research/erp/erp-algorithm-spec.md in the repository of Track Your Regions (numbers in brackets are its
sections). One pass merges neighbours, least effort first, while four limits hold: days, reach from a hub, culture, variety.
The passes over trip, transport and weight of culture give each border its steadiness, and that gives the regions (7.5).

Where this departs from the text, because the data are not there:
  places     Wikidata only, ten or more language links; ranks by fixed numbers of links (80, 40, 20), World Heritage and national
             parks at least "national". The text wants shares of a continent, which needs the whole continent.
  transport  driving and hiking over the friction surfaces 2020 of the Malaria Atlas Project, the sea closed but for the ferries of
             OpenStreetMap; no timetables, so no public transport
  hubs       3: airport tagged international, 2: airport with an IATA code, 1: station, bus station or ferry terminal
  culture    the language of most places to eat and to pray by the Asher & Moseley polygons, religion by the places of worship of OpenStreetMap; script is the
             same inside either country; no open data on peoples were good enough (README)
  vibe       ranks among the areas of the country, not of the continent; photographs are not used
"""
import csv
import hashlib
import heapq
import json
import math
import os
import pickle
import re
import sqlite3
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
import shapely
from PIL import Image
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra

import bases
import culture
import first_look
import measure
import tree

HERE = Path(__file__).resolve().parent
LEVEL = {"it": ("ITA", 2), "th": ("THA", 1)}                                   # 3.1: 10 to 100 units per country
PLAIN = {"factor": 1.5, "gap": 0.5, "variety": 0.5, "vibe": 6.0}
TIMES = {3: 10, 2: 3, 1: 1.5, 0: 1}                                            # 4.2
PULL = {3: 0.5, 2: 0.8}                                                        # 4.5
RELAX = {3: 0.2, 2: 0.6}                                                       # 4.4
REACH = {2: 2.5, 7: 4.5, 21: 9, 90: 24}                                        # 5.3, middle of the ranges given
ALPHA = (3, 4, 5)
VIBE = {"food": 0.3, "night": 0.2, "beach": 0.2, "view": 0.2, "beds": 0.1}     # 6.2.2
KINDS = {"museum": ("Q33506", 2.5), "worship": ("Q1370598", 0.75), "archaeology": ("Q839954", 1.5), "castle": ("Q23413 Q16560", 2.5),
         "monument": ("Q4989906", 0.75), "protected": ("Q473972", 6), "nature": ("", 4), "other": ("", 2)}     # 6.1.4, hours
WCS = ("https://data.malariaatlas.org/geoserver/ows?service=WCS&version=2.0.1&request=GetCoverage"
       "&coverageId=Explorer__2020_walking_only_friction_surface&format=image/geotiff&subset=Long({},{})&subset=Lat({},{})")
SEA = 0.00316                                                                  # minutes per metre, the speed of a ship


def nodes(name):
    code, level = LEVEL[name]
    store = HERE / f"cache/nodes_{code}_{level}.pickle"
    if not store.exists():
        db = sqlite3.connect(f"file:{os.environ['GADM_GPKG']}?mode=ro", uri=True)
        parts = defaultdict(list)
        for gid, first, own, blob in db.execute(f"select GID_{level}, NAME_1, NAME_{level}, geom from gadm_410 where GID_0=?", (code,)):
            parts[gid, first, own].append(shapely.make_valid(shapely.simplify(first_look.gpkg(blob), 0.001)))
        store.write_bytes(pickle.dumps([(*k, shapely.union_all(v)) for k, v in sorted(parts.items())]))
    return pickle.loads(store.read_bytes())


def one_way(row, col, t, n):
    """A matrix of hours; of two ways between the same cells the faster one."""
    order = np.lexsort((t, col, row))
    row, col, t = row[order], col[order], t[order]
    first = np.r_[True, (row[1:] != row[:-1]) | (col[1:] != col[:-1])]
    return coo_matrix((t[first], (row[first], col[first])), shape=(n, n)).tocsr()


def extra():
    """Classes of places of worship and castles, and items that are World Heritage or national parks."""
    store = HERE / "cache/erp_wikidata.json"
    if not store.exists():
        import sights
        out = {k: [r["c"].rsplit("/", 1)[1] for r in sights.ask("SELECT DISTINCT ?c WHERE { VALUES ?top { %s } ?c wdt:P279* ?top }" % " ".join(f"wd:{q}" for q in qs.split()))]
               for k, (qs, _) in KINDS.items() if k in ("worship", "castle")}
        out["national"] = [r["i"].rsplit("/", 1)[1] for r in sights.ask(
            "SELECT DISTINCT ?i WHERE { VALUES ?l { wd:Q38 wd:Q869 } ?i wdt:P17 ?l . { ?i wdt:P1435 wd:Q9259 } UNION { ?i wdt:P31 wd:Q9259 } UNION { ?i wdt:P31/wdt:P279* wd:Q46169 } }")]
        store.write_text(json.dumps(out))
    return {k: set(v) for k, v in json.loads(store.read_text()).items()}


def read_osm(name):
    """Points (kind, religion, denomination, cuisine, level, lon, lat) and ferries, as written by osm_points.py."""
    store = HERE / f"cache/osm_{name}.json"
    return json.loads(store.read_text()) if store.exists() else None


class Land(bases.Country):
    def __init__(self, name):
        self.code = name
        self.rows = nodes(name)
        self.shape = np.array([r[3] for r in self.rows])
        n = len(self.rows)
        store = shapely.STRtree(self.shape)

        def place(lon, lat, far=0.05):
            out = np.full(len(lon), -1)
            i, j = store.query_nearest(shapely.points(lon, lat), max_distance=far, all_matches=False)
            out[i] = j
            return out

        c = shapely.point_on_surface(self.shape)
        self.x, self.y = shapely.get_x(c), shapely.get_y(c)
        # the town with most beds listed is where the area is entered
        got = [r for r in csv.DictReader((HERE / "cache/destinations.csv").open()) if r["lat"] and r["kind"] in ("city", "")]
        lon, lat = np.array([float(r["lon"]) for r in got]), np.array([float(r["lat"]) for r in got])
        chief = {}
        for r, j in zip(got, place(lon, lat, 0.005)):
            if j >= 0 and int(r["sleep"]) > chief.get(j, (-1,))[0]:
                chief[j] = (int(r["sleep"]), r["title"], float(r["lon"]), float(r["lat"]))
        self.chief = chief
        for j, (_, _, x, y) in chief.items():
            self.x[j], self.y[j] = x, y
        self.beds = np.array([chief.get(j, (0,))[0] for j in range(n)])
        self.known(place)
        self.osm = read_osm(name)
        self.hub, self.vibe, self.faith = np.zeros(n, int), np.zeros((n, len(VIBE))), None
        if self.osm:
            self.from_osm(place)
        a, b = store.query(self.shape, predicate="dwithin", distance=0.002)
        self.near = {i: set() for i in range(n)}
        for i, j in zip(a, b):
            if i != j:
                self.near[int(i)].add(int(j))
        self.ferries = (self.osm or {}).get("ferries")
        if self.ferries and self.ferries["ways"]:              # areas with a direct ferry between them are neighbours
            f, n_ = np.array(self.ferries["ways"]), len(self.ferries["at"])
            ends = np.array(self.ferries["ends"])
            at = place(*np.array(self.ferries["at"])[ends].T, 0.03)
            ends, at = ends[at >= 0], at[at >= 0]
            far = dijkstra(one_way(f[:, 0].astype(int), f[:, 1].astype(int), f[:, 2] + 1e-6, n_), directed=False, indices=ends, limit=30)[:, ends]
            for i, j in zip(*np.nonzero(np.isfinite(far))):
                if at[i] != at[j]:
                    self.near[int(at[i])].add(int(at[j]))
        self.speech(name)
        self.days = self.poi

    def known(self, place):
        more, kinds = extra(), json.loads((HERE / "cache/sights_kinds.json").read_text())
        rows = [r for r in csv.DictReader((HERE / "cache/sights.csv").open()) if r["country"] == self.code.upper()]
        raw = {r["item"].rsplit("/", 1)[1]: r["classes"].split() for k, v in json.loads((HERE / "cache/sights_raw.json").read_text()).items() if k.startswith(self.code.upper()) for r in v}
        at = place([float(r["lon"]) for r in rows], [float(r["lat"]) for r in rows])
        n = len(self.rows)
        self.poi, self.tops, self.count = np.zeros(n), defaultdict(int), np.zeros((n, len(KINDS)))
        for r, j in zip(rows, at):
            if j < 0:
                continue
            own = set(raw.get(r["item"], ()))
            wide = own | {x for c in own for x in kinds.get(c, ())}
            kind = next((k for k in ("museum", "worship", "castle", "archaeology", "monument", "protected") if own & more.get(k, set()) or wide & set(KINDS[k][0].split())),
                        "nature" if r["kind"] == "nature" else "other")
            links = int(r["links"])
            rank = 3 if links >= 80 else 2 if links >= 40 or r["item"] in more["national"] else 1 if links >= 20 else 0
            self.poi[j] += TIMES[rank] * KINDS[kind][1] / 9
            self.count[j, list(KINDS).index(kind)] += 1
            self.tops[int(j)] = max(self.tops[int(j)], rank)

    def from_osm(self, place):
        points = self.osm["points"]                            # kind, tag, level, lon, lat
        at = place([p[3] for p in points], [p[4] for p in points])
        size = shapely.area(shapely.transform(self.shape, lambda c: np.column_stack([c[:, 0] * 111.3 * np.cos(np.radians(c[:, 1])), c[:, 1] * 111.2])))
        dense, faith, dishes = np.zeros((len(self.rows), len(VIBE))), defaultdict(lambda: np.zeros(len(self.rows))), defaultdict(set)
        for (kind, tag, level, _, _), j in zip(points, at):
            if j < 0:
                continue
            if kind == "worship":
                if tag:
                    faith[tag][j] += 1
            elif kind == "hub":
                self.hub[j] = max(self.hub[j], level)
            else:
                dense[j, list(VIBE).index(kind)] += 1
                if kind == "food" and tag:
                    dishes[j] |= set(re.split(r"[;,]\s*", tag))
        dense /= size[:, None]
        food = list(VIBE).index("food")
        ranks = lambda v: np.array([(v < x).mean() for x in v])
        self.vibe = np.column_stack([ranks(dense[:, k]) for k in range(len(VIBE))])
        self.vibe[:, food] = (self.vibe[:, food] + ranks(np.array([len(dishes[j]) for j in range(len(self.rows))]))) / 2
        table = np.column_stack([faith[k] for k in sorted(faith)])
        self.faiths, self.worship = sorted(faith), table.sum(axis=1)
        self.faith = table / np.maximum(1, self.worship)[:, None]

    def speech(self, name):
        """The language most of an area's people speak: of its places to eat and to pray, or of its towns in Wikivoyage."""
        store = HERE / f"cache/speech_{name}{'_osm' if self.osm else ''}.json"
        if not store.exists():
            full = culture.Speech(tree.Tree("sights"))
            features = json.loads((HERE / "cache/asher_traditional.geojson").read_text())["features"]
            shapes = shapely.STRtree(shapely.make_valid(shapely.from_geojson([json.dumps(f["geometry"]) for f in features])))
            people = np.array([(p[3], p[4]) for p in self.osm["points"] if p[0] in ("food", "worship")] if self.osm else
                              [(float(r["lon"]), float(r["lat"])) for r in csv.DictReader((HERE / "cache/destinations.csv").open()) if r["lat"] and r["kind"] in ("city", "")])
            points, tongues = shapely.points(people), defaultdict(set)
            for i, j in shapes.query(points, predicate="intersects").T:
                tongues[i].add(full.key(int(j)))
            share = [defaultdict(float) for _ in self.rows]
            for i, j in shapely.STRtree(self.shape).query(points, predicate="intersects").T:
                for k in tongues[i]:
                    share[j][k] += 1 / len(tongues[i])
            store.write_text(json.dumps(share))
        self.parent = {r["id"]: r["parent_id"] for r in csv.DictReader((HERE / "cache/glottolog_languoid.csv").open())}
        self.tongue = [max(sorted(v), key=v.get) if v else None for v in json.loads(store.read_text())]

    way, near_speech = culture.Speech.way, culture.Speech.near

    def apart(self):
        """3.2.3 for every pair of neighbours: each side of culture counts as much as it varies within two steps."""
        pairs = sorted({(min(i, j), max(i, j)) for i in self.near for j in self.near[i]})
        sides = [[1 - self.near_speech(self.tongue[i], self.tongue[j]) if self.tongue[i] and self.tongue[j] else 0 for i, j in pairs]]
        fallback = [0.4]
        if self.faith is not None:
            sides.append([float(((self.faith[i] - self.faith[j]) ** 2).sum()) / 2 if min(self.worship[i], self.worship[j]) >= 5 else 0 for i, j in pairs])
            fallback.append(0.25)
        sides, out = np.array(sides), {}
        two = {i: {i} | self.near[i] | {k for j in self.near[i] for k in self.near[j]} for i in self.near}
        for k, (i, j) in enumerate(pairs):
            around = two[i] | two[j]
            some = [m for m, (a, b) in enumerate(pairs) if a in around and b in around]
            spread = sides[:, some].var(axis=1)
            weight = np.array(fallback) if len(some) < 2 else spread / spread.sum() if spread.sum() > 1e-4 else 0 * spread
            out[i, j] = float(weight @ sides[:, k])
        return out


def travel(land, mode):
    """Hours between all areas: over land, and by ferry (30 km/h unless its duration is known, times 1.2)."""
    key = hashlib.sha256(json.dumps([land.x.tolist(), land.y.tolist(), land.ferries]).encode()).hexdigest()[:12]
    done = HERE / f"cache/hours_{land.code}_{mode}_{key}.npy"
    if done.exists():
        return np.load(done)
    store = HERE / f"cache/friction_{land.code}{'' if mode == 'driving' else '_walk'}.tif"
    if not store.exists():
        subprocess.run(["curl", "-sf", "-m", "300", "-A", "territory-set-research/1.0", "-o", store, WCS.format(*bases.BOX[land.code][:4])], check=True)
    grid = np.array(Image.open(store), dtype=float)
    sea = np.isclose(np.array(Image.open(HERE / f"cache/friction_{land.code}.tif"), dtype=float), SEA, atol=5e-6)
    high, wide = grid.shape
    assert sea.shape == grid.shape
    west, east, south, north, _ = bases.BOX[land.code]
    step = (east - west) / wide
    grid[(grid <= 0) | sea] = np.nan
    lat = north - (np.arange(high) + 0.5) * step
    down, right = 111200 * step, 111300 * step * np.cos(np.radians(lat))
    number, n = np.arange(high * wide).reshape(high, wide), high * wide
    rows, cols, hours = [], [], []
    for dy, dx in ((0, 1), (1, 0), (1, 1), (1, -1)):
        a = (slice(0, high - dy), slice(max(0, -dx), wide - max(0, dx)))
        b = (slice(dy, high), slice(max(0, dx), wide - max(0, -dx)))
        t = (grid[a] + grid[b]) / 2 * np.hypot(dy * down, dx * right[a[0]])[:, None] / 60
        ok = np.isfinite(t)
        rows.append(number[a][ok]), cols.append(number[b][ok]), hours.append(t[ok])
    dry = np.flatnonzero(np.isfinite(grid.ravel()))
    dry_points = shapely.STRtree(shapely.points(west + (dry % wide + 0.5) * step, north - (dry // wide + 0.5) * step))

    def cell(x, y):                                            # the nearest cell of land
        return dry[dry_points.query_nearest(shapely.points(x, y), all_matches=False)[1]]

    if land.ferries and land.ferries["ways"]:                  # the turning points of the lines are cells of their own
        f, ends, where = np.array(land.ferries["ways"]), np.array(land.ferries["ends"]), np.array(land.ferries["at"])
        shore, far = dry_points.query_nearest(shapely.points(where[ends]), max_distance=0.03, all_matches=False, return_distance=True)
        rows += [n + f[:, 0].astype(int), n + ends[shore[0]]]
        cols += [n + f[:, 1].astype(int), dry[shore[1]]]
        hours += [f[:, 2] * 1.2 + 1e-6, np.full(len(far), 1e-6)]
        n += len(where)
    graph = one_way(np.concatenate(rows), np.concatenate(cols), np.concatenate(hours), n)
    at = cell(land.x, land.y)
    np.save(done, dijkstra(graph, directed=False, indices=at, limit=60)[:, at])
    return np.load(done)


def one_pass(land, hours, apart, days, alpha, factor, gap, variety, vibe):
    """5: merge the easiest pair of neighbours while all four limits hold."""
    n = len(land.rows)
    reach, least = REACH[days], variety * math.log(len(KINDS) + len(VIBE))
    weight = {i: land.poi[i] + vibe * float(land.vibe[i] @ np.array(list(VIBE.values()))) for i in range(n)}
    table = {i: np.r_[land.count[i], land.vibe[i]] for i in range(n)}
    member, near = {i: [i] for i in range(n)}, {i: set(land.near[i]) for i in range(n)}
    top = {i: land.tops.get(i, 0) for i in range(n)}
    edge = {}
    for (i, j), c in apart.items():
        edge[i, j] = edge[j, i] = (hours[i, j] + alpha * c, c, i, j)

    def effort(a, b):
        e, c, i, j = min(edge[x, y] for x in member[a] for y in member[b] if (x, y) in edge)
        pull = 1.0
        for r in (a, b):
            for p in member[r]:
                if land.tops.get(p, 0) in PULL:
                    d = (hours[p, i] + hours[p, j]) / 2
                    pull = min(pull, 1 - (1 - PULL[land.tops[p]]) * max(0, 1 - d / reach))
        return e * pull, c

    def allowed(a, b, c):
        both, w = member[a] + member[b], weight[a] + weight[b]
        if c > gap or w > days * factor:
            return False
        m = np.array(both)
        need = 0 if w < 2 else 1 if w < 7 else 2 if w < 21 else 3
        hubs = m[land.hub[m] >= max(1, need)]
        if land.osm is None:
            hubs = m
        if len(hubs):
            if hours[np.ix_(hubs, m)].max(axis=1).min() > reach:
                return False
        elif need or hours[np.ix_(m, m)].max() > 2 * reach:
            return False
        v = table[a] + table[b]
        if v[:len(KINDS)].sum() > 5:
            p = v[v > 0] / v.sum()
            if -(p * np.log(p)).sum() < least * RELAX.get(max(top[a], top[b]), 1):
                return False
        return True

    heap = [(effort(i, j)[0], i, j) for i in near for j in near[i] if i < j]
    heapq.heapify(heap)
    new = n
    while heap:
        e, a, b = heapq.heappop(heap)
        if a not in member or b not in member or not math.isfinite(e) or not allowed(a, b, effort(a, b)[1]):
            continue
        around = (near[a] | near[b]) - {a, b}
        weight[new], table[new], top[new] = weight[a] + weight[b], table[a] + table[b], max(top[a], top[b])
        member[new], near[new] = member.pop(a) + member.pop(b), around
        for r in around:
            near[r] = near[r] - {a, b} | {new}
            heapq.heappush(heap, (effort(r, new)[0], r, new))
        new += 1
    return list(member.values())


def label(land, regions):
    out = np.zeros(len(land.rows), int)
    for k, m in enumerate(regions):
        out[m] = k
    return out


def passes(land, hours, apart, **numbers):
    """7: the share of passes in which two neighbours stay apart."""
    runs = {(d, mode, a): one_pass(land, hours[mode], apart, d, a, **numbers) for d in REACH for mode in hours for a in ALPHA if not (d == 90 and mode == "hiking")}
    labels = np.array([label(land, r) for r in runs.values()])
    return {(i, j): float((labels[:, i] != labels[:, j]).mean()) for i, j in apart}, runs


def level(land, steady, over):
    """7.5: only borders steadier than `over` remain."""
    up = list(range(len(land.rows)))

    def root(i):
        while up[i] != i:
            i = up[i]
        return i

    for (i, j), s in steady.items():
        if s <= over:
            up[root(i)] = root(j)
    out = defaultdict(list)
    for i in range(len(up)):
        out[root(i)].append(i)
    return list(out.values())


def say(land, regions, weight):
    rows = []
    for m in sorted(regions, key=lambda m: -weight[m].sum()):
        rows.append(f"{' + '.join(land.rows[i][2] for i in sorted(m, key=lambda i: -weight[i]))} ({weight[m].sum():.0f} days)")
    return rows


def main(name):
    land = Land(name)
    hours = {mode: travel(land, mode) for mode in ("driving", "hiking")}
    apart = land.apart()
    weight = land.poi + PLAIN["vibe"] * land.vibe @ np.array(list(VIBE.values()))
    steady, runs = passes(land, hours, apart, **PLAIN)
    results = {"ERP, trip of 7 days": runs[7, "driving", 4], "ERP, trip of 21 days": runs[21, "driving", 4],
               "ERP, all passes, macro-regions": level(land, steady, 0.9), "ERP, all passes, regions": level(land, steady, 0.6), "official": first_look.official(land) if LEVEL[name][1] > 1 else [[i] for i in range(len(land.rows))]}
    out = {"areas": len(land.rows), "with data of OpenStreetMap": land.osm is not None, "days in the median area, in the fullest": [round(float(np.median(weight)), 1), round(float(weight.max()), 1)],
           "areas over 10.5 days by themselves": int((weight > 10.5).sum()), "borders over 0.5 in culture": [[land.rows[i][2], land.rows[j][2], round(c, 2)] for (i, j), c in sorted(apart.items(), key=lambda x: -x[1]) if c > 0.5]}
    for how, regions in results.items():
        assert sorted(i for m in regions for i in m) == list(range(len(land.rows)))
        out[how] = {"regions": len(regions), "of one area": sum(len(m) == 1 for m in regions), "guides": measure.agreement(land, regions, name.upper())}
    out["by guides other than Wikivoyage: kept together, apart"] = bases.like_tree(land, results, name.upper())
    out["moved by a quarter: pairs kept"] = {}
    for key, value in PLAIN.items():
        for times in (0.75, 1.25):
            moved, one = passes(land, hours, apart, **{**PLAIN, key: value * times})
            out["moved by a quarter: pairs kept"][f"{key} {value * times:g}"] = [first_look.kept(land, results[how], r) for how, r in (
                ("ERP, trip of 7 days", one[7, "driving", 4]), ("ERP, trip of 21 days", one[21, "driving", 4]), ("ERP, all passes, regions", level(land, moved, 0.6)))]
    for how in list(results)[:4]:
        out[f"list: {how}"] = say(land, results[how], weight)
    first_look.draw(land, results, HERE / "cache" / f"erp_{name}.png")
    return land, out


if __name__ == "__main__":
    for name in sys.argv[1:] or LEVEL:
        land, out = main(name)
        (HERE / "outputs" / f"erp_{name}.json").write_text(json.dumps(out, indent=1, ensure_ascii=False, default=float) + "\n")
        print(name, json.dumps(out, indent=1, ensure_ascii=False, default=float))
