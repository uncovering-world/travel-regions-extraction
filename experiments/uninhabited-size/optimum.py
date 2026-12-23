#!/usr/bin/env python3
"""Which size threshold makes the fewest mistakes on the maps people see?

A mistake is a miss (the place is legible on a claimant's map, so the map is visibly wrong, but the threshold leaves the
place out) or a needless territory (the threshold takes a place that is not legible on any claimant's map).
Framing as in Track Your Regions (`smartFitBounds`): the claimant's country fitted with 50 px of padding, Web Mercator.
Legible: a published minimum legible area, 0.25 cm2 (Vink) or 0.4 cm2 (Cornell), at 96 CSS px to the inch.
Run from the repository root; needs shapely and pyproj; reads TYR's GADM copy next to this repository.
"""
import csv, json, math, sqlite3, statistics, struct, sys
from collections import defaultdict
from pathlib import Path
import shapely
from pyproj import Geod

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[1]
GEOD = Geod(ellps="WGS84")
PX_PER_CM = 96 / 2.54
LEGIBLE = {"Vink 0.25 cm2": math.sqrt(0.25) * PX_PER_CM, "Cornell 0.4 cm2": math.sqrt(0.4) * PX_PER_CM}
SCREENS = {"laptop 1200x800": (1200, 800), "large 1600x1000": (1600, 1000), "phone 390x650": (390, 650)}
merc = lambda la: 6378137 * math.log(math.tan(math.pi / 4 + math.radians(la) / 2))

sys.path.insert(0, str(REPO / "data" / "names"))
import lists  # noqa: E402
iso3 = {r["alpha_2"]: r["alpha_3"] for r in lists.iso()}
db = sqlite3.connect(f"file:{REPO.parent}/track-your-regions/deployment/gadm_410.gpkg?mode=ro", uri=True)


def frame(code: str) -> tuple | None:
    """Box of the country's level-1 units that hold its mainland: units chained by boxes less than 5 degrees apart."""
    units = defaultdict(lambda: [999, -999, 999, -999])
    for gid, head in db.execute("select GID_1, substr(geom,1,40) from gadm_410 where GID_0=?", (iso3.get(code, "?"),)):
        head = bytes(head)
        if (head[3] >> 1) & 7:
            x0, x1, y0, y1 = struct.unpack("<4d", head[8:40]); u = units[gid]
            u[0], u[1], u[2], u[3] = min(u[0], x0), max(u[1], x1), min(u[2], y0), max(u[3], y1)
    boxes = sorted(units.values(), key=lambda b: -(b[1] - b[0]) * (b[3] - b[2]))
    if not boxes:
        return None
    box, rest, grown = list(boxes[0]), boxes[1:], True
    while grown:
        grown = False
        for b in rest[:]:
            if b[0] < box[1] + 5 and b[1] > box[0] - 5 and b[2] < box[3] + 5 and b[3] > box[2] - 5:
                box = [min(box[0], b[0]), max(box[1], b[1]), min(box[2], b[2]), max(box[3], b[3])]; rest.remove(b); grown = True
    return tuple(box)


def km_per_px(box: tuple, lat: float, screen: tuple) -> float:
    w, h = screen[0] - 100, screen[1] - 100
    metres = max((box[1] - box[0]) * 111319.49 / w, (merc(min(box[3], 84)) - merc(max(box[2], -84))) / h)
    return metres * math.cos(math.radians(lat)) / 1000


claims = {r["area_id"]: r for r in csv.DictReader(open(REPO / "experiments/stage1-list/inputs/claims.csv"))}
LAT = {"shaksgam": 36, "southern-patagonian-ice-field": -49.5, "india-china-middle-sector": 31.3}
places = [r for r in csv.DictReader(open(ROOT / "outputs/places.csv"))
          if r["claimed"] == "yes" and r["residents"] != "yes" and r["area_id"] != "siachen"]   # shown already by a larger territory
frames = {}
for r in places:
    for c in claims[r["area_id"]]["claimants"].split():
        frames.setdefault(c, frame(c))
missing = sorted(c for c, b in frames.items() if b is None)
frames = {c: b for c, b in frames.items() if b}

lines = [f"claimants framed: {len(frames)}; no frame: {missing}", ""]
sized = [r for r in places if r["area_km2"] and r["pressed"] != "no"]
known = [r for r in sized if r["outline"] == "yes"]
for sname, screen in SCREENS.items():
    px = {}
    for r in known:
        lat = LAT.get(r["area_id"])
        best = 0
        for c in claims[r["area_id"]]["claimants"].split():
            if c in frames:
                b = frames[c]; la = lat if lat is not None else (b[2] + b[3]) / 2
                best = max(best, math.sqrt(float(r["area_km2"])) / km_per_px(b, la, screen))
        px[(r["area_id"], r["part"])] = (float(r["area_km2"]), best)
    lines.append(f"## {sname}")
    for (i, p), (a, s) in sorted(px.items(), key=lambda t: -t[1][1])[:6]:
        lines.append(f"  {i} {p}: {a:g} km2, side {s:.1f} px on the claimant's map")
    for lname, need in LEGIBLE.items():
        cuts = sorted({0.0, *(a for a, _ in px.values())}) + [float("inf")]
        loss = []
        for lo, hi in zip(cuts, cuts[1:]):                    # any threshold in (lo, hi] takes the same places
            miss = sum(s >= need and a <= lo for a, s in px.values())
            extra = sum(s < need and a > lo for a, s in px.values())
            loss.append((miss + extra, miss, extra, lo, hi))
        best = min(l[0] for l in loss)
        lines.append(f"  {lname} = {need:.1f} px: fewest mistakes {best}, thresholds " +
                     "; ".join(f"({l[3]:g}, {l[4]:g}] miss {l[1]} needless {l[2]}" for l in loss if l[0] == best))
        t = {T: next((l[1], l[2]) for l in loss if l[3] < T <= l[4]) for T in (5, 50, 100, 250, 500, 1000, 1400, 1500, 2000, 2500, 3000, 4500, 5000)}
        lines.append("    miss/needless at " + ", ".join(f"{k}: {a}/{b}" for k, (a, b) in t.items()))
    lines.append("")
lines.append("## Every claimed place with a known area, outline checked or not, large screen: legible or nearest to it")
rank = []
for r in sized:
    for c in claims[r["area_id"]]["claimants"].split():
        b = frames[c]; la = LAT.get(r["area_id"], (b[2] + b[3]) / 2)
        rank.append((math.sqrt(float(r["area_km2"])) / km_per_px(b, la, SCREENS["large 1600x1000"]), r["area_id"], r["part"], c, r["area_km2"], r["outline"]))
for s, i, part, c, a, o in sorted(rank, reverse=True)[:9]:
    lines.append(f"  {i} {part} on the map of {c}: {a} km2, {s:.1f} px, outline {o}")
best_px = defaultdict(float)
for s, i, part, c, a, o in rank:
    best_px[(i, part, float(a))] = max(best_px[(i, part, float(a))], s)
need = LEGIBLE["Vink 0.25 cm2"]
lines.append(f"  mistakes over these {len(best_px)} places, if every outline were found: " + ", ".join(
    f"{T}: {sum(s >= need and k[2] < T for k, s in best_px.items())} missed + {sum(s < need and k[2] >= T for k, s in best_px.items())} needless"
    for T in (1, 5, 50, 100, 215, 250, 500, 1000, 1400, 2500, 4500, 5000)))
lo, hi = 1409, 4577                                          # the largest place that must stay out, the smallest that must come in
lines += ["", "## Within the interval: how wrong may an area be before the threshold sorts it wrongly?"]
for T in (1500, 2000, 2500, 3000, 4000):
    lines.append(f"  {T}: ice field x{T / lo:.2f}, Shaksgam x{hi / T:.2f}, the weaker side x{min(T / lo, hi / T):.2f}")
lines += [f"  the best is the geometric mean, {math.sqrt(lo * hi):.0f}", ""]
lines.append("## The area that becomes legible (0.25 cm2) on each claimant's own map, laptop screen")
need = LEGIBLE["Vink 0.25 cm2"]
v = {c: (need * km_per_px(b, (b[2] + b[3]) / 2, SCREENS["laptop 1200x800"])) ** 2 for c, b in frames.items()}
o = sorted(v.values())
lines.append("  quartiles, km2: " + ", ".join(f"{q:.0f}" for q in statistics.quantiles(o, n=4)) + f"; claimants {len(o)}")
lines.append("  " + ", ".join(f"{c} {a:.0f}" for c, a in sorted(v.items(), key=lambda t: t[1])))
(ROOT / "outputs/optimum.txt").write_text("\n".join(lines) + "\n")
print("\n".join(lines))
