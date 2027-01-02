#!/usr/bin/env python3
"""A first look at ERP (#39) on Italy and Thailand: is the idea sound before its full data are collected?

    GADM_GPKG=<gadm_410.gpkg> python3 experiments/travel-canon/first_look.py

Crude on purpose. Small areas: GADM's communes (Italy) and districts (Thailand). Things to do: Wikidata items with ten or more
language links that are sights or nature by Wikidata's own classes (cache/, fetched 2027-01-02). Travel time: the straight line
times 1.3 at 60 km/h, so mountains and water do not count yet. No culture, no gravity, no variety.

  written   ERP as specified, trip of 7 days: the nearest pair merges first, while the whole is at most 10.5 days of things to
            do and its farthest place at most 4.5 hours from the base
  lower     no upper limit: the region with least to do is given to its nearest neighbour until every one has 3 days
  bases     places with most to do around them become bases, no two closer than 2 hours, each with 3 days within an hour;
            all other land goes to the base it is reached from soonest
"""
import csv
import heapq
import json
import math
import os
import pickle
import sqlite3
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
import shapely

HERE = Path(__file__).resolve().parent
COUNTRIES = {"it": ("ITA", 3), "th": ("THA", 2)}
SIGHT = {"Q811979", "Q33506", "Q473972", "Q839954", "Q358", "Q9259", "Q570116", "Q4989906"}
NATURE = {"Q35145263", "Q8502", "Q23442", "Q40080", "Q34038", "Q35509", "Q23397", "Q46831", "Q4022"}
NOT = {"Q55488", "Q1248784", "Q483110", "Q34442", "Q15893266", "Q1190554", "Q728937", "Q928830"}
PLACE = {"Q486972", "Q56061"}
SPEED, DETOUR = 60, 1.3


def gpkg(blob):
    return shapely.from_wkb(blob[8 + {0: 0, 1: 32, 2: 48, 3: 48, 4: 64}[(blob[3] >> 1) & 7]:])


def areas(code, level):
    store = HERE / "cache" / f"areas_{code}.pickle"
    if not store.exists():
        db = sqlite3.connect(f"file:{os.environ['GADM_GPKG']}?mode=ro", uri=True)
        parts = defaultdict(list)
        for gid, first, name, blob in db.execute(f"select GID_{level}, NAME_1, NAME_{level}, geom from gadm_410 where GID_0=?", (code,)):
            parts[gid, first, name].append(shapely.make_valid(shapely.simplify(gpkg(blob), 0.001)))
        rows = [(*k, shapely.union_all(v)) for k, v in sorted(parts.items())]
        store.write_bytes(pickle.dumps(rows))
    return pickle.loads(store.read_bytes())


def sights(name):
    kinds, out = json.loads((HERE / "cache/class_kinds.json").read_text()), {}
    for r in csv.DictReader((HERE / f"cache/wd_{name}.csv").open()):
        k = set().union(*[set(kinds.get(c, ())) for c in r["classes"].split()])
        if k & NOT or not k & (SIGHT | NATURE) or (k & PLACE and not k & SIGHT):
            continue
        n = int(r["links"])
        times = 10 if n >= 80 else 3 if n >= 40 else 1.5 if n >= 20 else 1
        x, y = map(float, r["coord"][6:-1].split())
        out[r["item"]] = (x, y, times * (4 if k & NATURE and not k & SIGHT else 2) / 9)     # days
    return list(out.values())


class Land:
    def __init__(self, name):
        self.rows = areas(*COUNTRIES[name])
        self.shape = np.array([r[3] for r in self.rows])
        c = shapely.point_on_surface(self.shape)
        self.x, self.y = shapely.get_x(c), shapely.get_y(c)
        self.days = np.zeros(len(self.rows))
        tree = shapely.STRtree(self.shape)
        got = sights(name)
        where = tree.query_nearest(shapely.points([(a, b) for a, b, _ in got]), max_distance=0.1, all_matches=False)
        for i, j in where.T:
            self.days[j] += got[i][2]
        self.sights = len(where.T)
        a, b = tree.query(self.shape, predicate="dwithin", distance=0.002)
        self.near = defaultdict(set)
        for i, j in zip(a, b):
            if i != j:
                self.near[int(i)].add(int(j))
        self.by_land = {i: set(v) for i, v in self.near.items()}
        for i in range(len(self.rows)):
            self.by_land.setdefault(i, {i})
        self.join_islands()

    def hours(self, i, j):
        dy = (self.y[i] - self.y[j]) * 111.2
        dx = (self.x[i] - self.x[j]) * 111.3 * np.cos(np.radians((self.y[i] + self.y[j]) / 2))
        return np.hypot(dx, dy) * DETOUR / SPEED

    def join_islands(self):
        """An island is tied to the nearest land by one link, so that it can be joined to something."""
        left, parts = set(range(len(self.rows))), []
        while left:
            stack, part = [min(left)], set()
            while stack:
                i = stack.pop()
                if i not in part:
                    part.add(i)
                    stack += self.near[i] - part
            parts.append(part)
            left -= part
        parts.sort(key=lambda p: (-len(p), min(p)))
        main = np.array(sorted(parts[0]))
        for p in parts[1:]:
            _, i, j = min((float(self.hours(i, main).min()), i, int(main[self.hours(i, main).argmin()])) for i in p)
            self.near[i].add(j)
            self.near[j].add(i)


def merge(land, allowed):
    """The pair of neighbours whose bases are nearest merges first, if allowed(days, base, members)."""
    n = len(land.rows)
    member, days, base, near = {i: [i] for i in range(n)}, dict(enumerate(land.days)), {i: i for i in range(n)}, {i: set(land.near[i]) for i in range(n)}
    heap = [(float(land.hours(i, j)), i, j) for i in near for j in near[i] if i < j]
    heapq.heapify(heap)
    new = n
    while heap:
        _, a, b = heapq.heappop(heap)
        if a not in member or b not in member:
            continue
        both, total = member[a] + member[b], days[a] + days[b]
        first, second = sorted((a, b), key=lambda r: (-land.days[base[r]], r))
        hub = next((h for h in (base[first], base[second]) if allowed(total, h, both)), None)
        if hub is None:
            continue
        around = (near[a] | near[b]) - {a, b}
        for r in (a, b):
            del member[r], days[r]
        member[new], days[new], base[new], near[new] = both, total, hub, around
        for r in around:
            near[r] = near[r] - {a, b} | {new}
            heapq.heappush(heap, (float(land.hours(hub, base[r])), r, new))
        new += 1
    return list(member.values())


def written(land, trip=7, reach=4.5, factor=1.5):
    return merge(land, lambda d, h, m: d <= trip * factor and float(land.hours(h, np.array(m)).max()) <= reach)


def lower(land, least=3):
    member, days, near = {i: [i] for i in range(len(land.rows))}, dict(enumerate(land.days)), {i: set(land.near[i]) for i in range(len(land.rows))}
    base = {i: i for i in member}
    heap = [(d, i) for i, d in days.items() if d < least]
    heapq.heapify(heap)
    new = len(member)
    while heap:
        _, a = heapq.heappop(heap)
        if a not in member or not near[a]:
            continue
        b = min(near[a], key=lambda r: (float(land.hours(base[a], base[r])), r))
        member[new], days[new] = member.pop(a) + member.pop(b), days.pop(a) + days.pop(b)
        base[new] = max(base[a], base[b], key=lambda h: (land.days[h], -h))
        near[new] = (near[a] | near[b]) - {a, b}
        for r in near[new]:
            near[r] = near[r] - {a, b} | {new}
        if days[new] < least:
            heapq.heappush(heap, (days[new], new))
        new += 1
    return list(member.values())


def bases(land, apart=2, least=3, around=1):
    n, all_ = len(land.rows), np.arange(len(land.rows))
    reach = np.array([land.days[land.hours(i, all_) <= around].sum() for i in range(n)])
    chosen = []
    for i in sorted(range(n), key=lambda i: (-land.days[i], i)):
        if reach[i] >= least and land.days[i] > 0 and all(land.hours(i, j) >= apart for j in chosen):
            chosen.append(i)
    best = [(math.inf, -1)] * n                                # by land, neighbour to neighbour, so a region is one piece
    heap = [(0.0, k, i) for k, i in enumerate(chosen)]
    while heap:
        t, k, i = heapq.heappop(heap)
        if (t, k) < best[i]:
            best[i] = (t, k)
            for j in land.near[i]:
                heapq.heappush(heap, (t + float(land.hours(i, j)), k, j))
    out = defaultdict(list)
    for i, (_, k) in enumerate(best):
        out[k].append(i)
    return list(out.values())


def official(land):
    out = defaultdict(list)
    for i, r in enumerate(land.rows):
        out[r[1]].append(i)
    return list(out.values())


def kept(land, one, other):
    """Of the pairs of areas with something to do that are together in either result, the share together in both."""
    def label(regions):
        out = np.zeros(len(land.rows), int)
        for k, m in enumerate(regions):
            out[m] = k
        return out[land.days > 0]
    a, b = label(one), label(other)
    a, b = a[:, None] == a[None, :], b[:, None] == b[None, :]
    n = len(a)
    return round(float(((a & b).sum() - n) / max(1, (a | b).sum() - n)), 2)


STEPS = {written: {"trip": 7, "reach": 4.5}, lower: {"least": 3}, bases: {"apart": 2, "least": 3, "around": 1}}


def steadiness(land):
    """Each parameter a quarter down and up: number of regions and share of pairs kept."""
    out = {}
    for how, numbers in STEPS.items():
        plain = how(land)
        for key, value in numbers.items():
            for times in (0.75, 1.25):
                moved = how(land, **{key: value * times})
                out[f"{how.__name__}, {key} {value * times:g} for {value}"] = {"regions": len(moved), "pairs kept": kept(land, plain, moved)}
    return out


def describe(land, regions):
    """The regions with most to do: their chief place, and how much of which official region they hold."""
    rows = []
    for m in regions:
        m = np.array(m)
        top = m[np.argmax(land.days[m])]
        first = Counter(land.rows[i][1] for i in m).most_common(1)[0][0]
        whole = {i for i, r in enumerate(land.rows) if r[1] == first}
        rows.append({"chief place": land.rows[top][2], "days": round(float(land.days[m].sum()), 1), "areas": len(m), "mostly in": first,
                     "same as it": round(len(whole & set(m.tolist())) / len(whole | set(m.tolist())), 2)})
    return sorted(rows, key=lambda r: (-r["days"], r["chief place"], -r["areas"]))


def draw(land, results, path):
    import matplotlib
    matplotlib.use("Agg")
    from matplotlib import pyplot as plt
    from matplotlib.collections import PolyCollection
    fig, axes = plt.subplots(1, len(results), figsize=(5 * len(results), 7))
    for ax, (name, regions) in zip(axes, results.items()):
        for k, m in enumerate(sorted(regions, key=lambda m: -len(m))):
            polys = [np.asarray(p.exterior.coords) for g in land.shape[m] for p in shapely.get_parts(g) if p.geom_type == "Polygon"]
            ax.add_collection(PolyCollection(polys, facecolors=plt.cm.tab20((k * 7) % 20), edgecolors="none"))
            edge = shapely.union_all(land.shape[m])
            for p in shapely.get_parts(edge):
                if p.geom_type == "Polygon":
                    ax.plot(*np.asarray(p.exterior.coords).T, color="black", lw=0.5)
        ax.autoscale()
        ax.set_aspect(1 / math.cos(math.radians(float(land.y.mean()))))
        ax.set_axis_off()
        ax.set_title(f"{name}: {len(regions)}")
    fig.tight_layout()
    fig.savefig(path, dpi=110)


if __name__ == "__main__":
    summary = {}
    for name in COUNTRIES:
        land = Land(name)
        results = {"official": official(land), "written": written(land), "lower": lower(land), "bases": bases(land)}
        summary[name] = {"areas": len(land.rows), "sights": land.sights, "days": round(float(land.days.sum()), 1)}
        for how, regions in results.items():
            assert sorted(i for m in regions for i in m) == list(range(len(land.rows)))
            table = describe(land, regions)
            summary[name][how] = {"regions": len(regions), "of one area": sum(len(m) == 1 for m in regions),
                                  "over 10.5 days": sum(r["days"] > 10.5 for r in table), "under 1 day": sum(r["days"] < 1 for r in table), "most to do": table[:12]}
        summary[name]["steadiness"] = steadiness(land)
        draw(land, results, HERE / "cache" / f"first_look_{name}.png")
    (HERE / "outputs/first_look.json").write_text(json.dumps(summary, indent=1, ensure_ascii=False) + "\n")
    for name, s in summary.items():
        print(name, {k: v for k, v in s.items() if not isinstance(v, dict)})
        for how in ("official", "written", "lower", "bases"):
            print(" ", how, {k: v for k, v in s[how].items() if k != "most to do"})
            print("    ", "; ".join(f"{r['chief place']} {r['days']}d {r['areas']}a {r['mostly in']} {r['same as it']}" for r in s[how]["most to do"][:9]))
        for k, v in s["steadiness"].items():
            print("   ", k, v)
