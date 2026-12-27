#!/usr/bin/env python3
"""The two pictures of the release page (docs/releases/): a world map of the territories that have no ISO 3166-1 entry
of their own, and how many territories stand on each ground.

The background is Natural Earth (public domain), so no shape of GADM is shown. A dot stands inside the largest part of
its territory in tools/map-viewer/public/data/regions.geojson (from export_viewer_data.py). Needs shapely, pyproj and
matplotlib. Run from the repository root after make.py:
    python experiments/release-draft/pictures.py docs/releases/2026
"""
import csv
import json
import sys
from collections import Counter
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import shapely  # noqa: E402
from matplotlib.collections import PolyCollection  # noqa: E402
from pyproj import Transformer  # noqa: E402
from shapely.geometry import shape  # noqa: E402

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[1]
INK, MUTED, LAND, BORDER = "#191919", "#666666", "#e6e6e3", "#ffffff"
ISO = "ISO 3166-1 entry"
GROUPS = {      # ground in regions.csv -> group
    "residents": "view", "registry": "view", "large uninhabited claim": "view", "entry rule": "entry",
    "leased area held by the lessee": "none", "unclaimed land": "none"}
LOOK = {"view": ("States disagree whose it is", "#257de0", "o"),
        "entry": ("Has an entry rule of its own", "#f47230", "D"),
        "none": ("No single holder, unclaimed or leased", "#00b894", "s")}
LABELS = {      # region -> offset of its label from the dot, in points
    "area/crimea": (8, 5), "area/kosovo": (-8, -9), "area/western-sahara-moroccan-controlled": (-8, 0),
    "area/essequibo": (8, 3), "area/kuril-islands": (8, 0), "area/paracel-islands": (8, 0), "area/bir-tawil": (-8, 0),
    "area/somaliland": (8, -8), "area/guantanamo-bay": (8, 0), "area/baikonur": (0, 7), "area/korean-dmz": (8, -2),
    "rule/fm-yap": (8, 5), "rule/tg-savanes": (-8, -3),
    "rule/ec-galapagos": (0, 7), "rule/kp-pyongyang": (-8, 0), "rule/tz-zanzibar": (8, 0),
    "rule/cn-tibet": (8, 3), "rule/co-san-andres": (-8, -3), "rule/cl-rapa-nui": (8, 0), "rule/ru-chukotka": (-8, 0),
    "rule/sh-tristan-da-cunha": (8, 0)}
to_map = Transformer.from_crs(4326, "+proj=eqearth +lon_0=11", always_xy=True)


def group(r) -> str:
    return "none" if r["rule"] == "R052" else GROUPS[r["basis"]]


def flat(ring):
    return np.column_stack(to_map.transform(*np.array(ring.coords)[:, :2].T))


def world_map(regions, path: Path) -> None:
    fig, ax = plt.subplots(figsize=(14, 6.9), dpi=150)
    world = json.loads((REPO / "experiments/stage1-world-draft/cache/ne_10m_admin_0_countries.geojson").read_text())
    rings = []
    cut = shapely.box(-168.99, -60, 180, 85)     # the map is centred on 11 E: its edge is at 169 W
    for f in world["features"]:
        g = shapely.make_valid(shapely.simplify(shape(f["geometry"]), 0.05))
        g = shapely.union_all([shapely.intersection(g, cut),
                               shapely.intersection(g, shapely.box(-180, -60, -169.01, 85))])
        rings += [flat(p.exterior) for p in shapely.get_parts(g) if p.geom_type == "Polygon"]
    ax.add_collection(PolyCollection(rings, facecolor=LAND, edgecolor=BORDER, linewidth=0.5))
    shapes = {f["properties"]["id"]: f["geometry"] for f in json.loads(
        (REPO / "tools/map-viewer/public/data/regions.geojson").read_text())["features"]}
    mine = [r for r in regions if r["basis"] != ISO]
    for key, (label, colour, marker) in LOOK.items():
        rows = [r for r in mine if group(r) == key]
        dots = {}
        for r in rows:
            part = max(shapely.get_parts(shape(shapes[r["region_id"]])), key=lambda p: p.area)
            p = shapely.make_valid(part).representative_point()
            dots[r["region_id"]] = to_map.transform(p.x, p.y)
        ax.scatter(*np.array(list(dots.values())).T, s=62 if marker == "o" else 50, c=colour, marker=marker,
                   edgecolors="white", linewidths=1.2, zorder=3, label=f"{label} ({len(rows)})")
        for r in rows:
            if r["region_id"] in LABELS:
                dx, dy = LABELS[r["region_id"]]
                ax.annotate(r["common_name"].split(" (")[0], dots[r["region_id"]], (dx, dy), textcoords="offset points",
                            fontsize=9, color=INK, zorder=4, ha="left" if dx > 0 else "right" if dx < 0 else "center",
                            va="center" if dx else "bottom")
    ax.set_aspect("equal")
    ax.set_xlim(-1.62e7, 1.62e7)
    ax.set_ylim(-7.0e6, 8.3e6)
    ax.axis("off")
    ax.legend(loc="lower left", frameon=False, fontsize=11, labelcolor=INK, handletextpad=0.4)
    ax.set_title(f"{len(mine)} political territories without an ISO 3166-1 entry of their own", loc="left", fontsize=16,
                 color=INK, pad=10)
    fig.text(0.99, 0.015, "Background: Natural Earth. The borders drawn there are not a position of this project.",
             ha="right", fontsize=8.5, color=MUTED)
    fig.subplots_adjust(0.01, 0.03, 0.99, 0.93)
    fig.savefig(path, facecolor="white", metadata={"Software": None})
    plt.close(fig)


def grounds(regions, path: Path) -> None:
    n = Counter("iso" if r["basis"] == ISO else group(r) for r in regions)
    names = {"iso": "Has an ISO 3166-1 entry", **{k: v[0] for k, v in LOOK.items()}}
    order = ["iso", *sorted(LOOK, key=lambda k: -n[k])][::-1]
    fig, ax = plt.subplots(figsize=(9, 2.9), dpi=150)
    ax.barh([names[k] for k in order], [n[k] for k in order], height=0.56, color="#257de0")
    for i, k in enumerate(order):
        ax.annotate(str(n[k]), (n[k], i), (6, 0), textcoords="offset points", va="center", fontsize=11, color=INK)
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0, labelsize=11, labelcolor=INK)
    ax.set_xticks([])
    ax.set_xlim(0, max(n.values()) * 1.08)
    ax.set_title(f"Why each of the {len(regions)} territories is in the set", loc="left", fontsize=14, color=INK,
                 pad=10)
    fig.tight_layout()
    fig.savefig(path, facecolor="white", metadata={"Software": None})
    plt.close(fig)


def main() -> None:
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    with (ROOT / "release" / "regions.csv").open(encoding="utf-8") as h:
        regions = list(csv.DictReader(h))
    unknown = [i for i in LABELS if i not in {r["region_id"] for r in regions}]
    if unknown:
        print("labels without a territory:", unknown)
    world_map(regions, out / "map.png")
    grounds(regions, out / "grounds.png")


if __name__ == "__main__":
    main()
