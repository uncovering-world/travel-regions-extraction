#!/usr/bin/env python3
"""Rough maps and lists of spoken.py's regions for readers: one picture and one text per country.

    GADM_GPKG=<gadm_410.gpkg> python3 draw_tree.py <folder> [code ...]

IT-decoy is a bad division on purpose (20 random towns, every destination to the nearest): readers who approve of it read nothing.
IT-guide and so on is the division of a published guide, by the destinations it lists (cache/guide_places.csv): the mark a good division gets
from these readers. Its pictures and texts are not published: the guides are commercial works.

On the map every small area takes the region of the destination nearest to it: for looking only, the borders are not exact."""
import csv
import math
import random
import sys
from pathlib import Path

import matplotlib
import numpy as np
import shapely

matplotlib.use("Agg")
from matplotlib import pyplot as plt  # noqa: E402
from matplotlib.collections import PolyCollection  # noqa: E402

import first_look  # noqa: E402
import spoken  # noqa: E402
import tree  # noqa: E402
import typical  # noqa: E402

GUIDE = {"IT": "Rough Guides", "TH": "Rough Guides", "JP": "japan-guide", "NP": "Rough Guides", "GB": "Rough Guides", "ID": "Lonely Planet"}


def main(folder, codes):
    t, seen = tree.Tree("sights"), spoken.views()
    for code in codes:
        out, code = code, code[:2]
        if out == "IT-decoy":
            places = [p for p in t.places("Italy") if t.rows[p]["lat"] and t.rows[p]["kind"] == "city"]
            seats = random.Random(1).sample(sorted(places), 20)
            cut = {c: [p for p in places if min(seats, key=lambda q: tree.km(t.middle([p]), t.middle([q]))) == c] for c in seats}
        elif out.endswith("-guide"):
            spots, cut = [(p, t.middle([p])) for p in t.places(tree.COUNTRY[code]) if t.rows[p]["lat"]], {}
            for r in csv.DictReader((typical.HERE / "cache/guide_places.csv").open()):
                if (r["country"], r["guide"], r["level"]) == (code, GUIDE[code], "1") and r["lat"]:
                    at = (float(r["lon"]), float(r["lat"]))
                    p = min(spots, key=lambda s: (tree.km(at, s[1]), s[0]))
                    if tree.km(at, p[1]) <= 5 and not any(p[0] in v for v in cut.values()):
                        cut.setdefault(r["region"], []).append(p[0])
        else:
            cut = {" + ".join(k): v for k, v in spoken.cut(t, seen, tree.COUNTRY[code], **spoken.PLAIN).items()}
        lines = [f"{tree.COUNTRY[code]}: {len(cut)} regions", ""]
        for k, (name, places) in enumerate(sorted(cut.items()), 1):
            best = sorted(places, key=lambda p: (-t.worth[p], p))[:10]
            lines.append(f"{k}. {name} ({len(places)} destinations). Most to see: {', '.join(best)}")
        (Path(folder) / f"{out}.txt").write_text("\n".join(lines) + "\n")
        spots = [(float(t.rows[p]["lon"]), float(t.rows[p]["lat"]), k) for k, v in cut.items() for p in v if t.rows[p]["lat"]]
        shape = np.array([r[3] for r in first_look.areas(*typical.AREAS[code])])
        c = shapely.point_on_surface(shape)
        x, y = shapely.get_x(c), shapely.get_y(c)
        a, b = np.array([s[0] for s in spots]), np.array([s[1] for s in spots])
        of = np.array([spots[int(np.hypot((a - i) * math.cos(math.radians(j)), b - j).argmin())][2] for i, j in zip(x, y)])
        fig, ax = plt.subplots(figsize=(14, 12))
        for k, name in enumerate(sorted(cut), 1):
            whole = [p for g in shape[of == name] for p in shapely.get_parts(g) if p.geom_type == "Polygon"]
            if whole:
                ax.add_collection(PolyCollection([np.asarray(p.exterior.coords) for p in whole], facecolors=plt.cm.tab20((k * 7) % 20), edgecolors="none"))
                one = shapely.get_parts(shapely.union_all(np.array(whole)))
                for p in one:
                    ax.plot(*np.asarray(p.exterior.coords).T, color="black", lw=0.8)
                big = max(one, key=lambda p: p.area).representative_point()
                ax.text(big.x, big.y, str(k), fontsize=12, ha="center", va="center", weight="bold")
        ax.autoscale()
        if code == "RU":
            ax.set_xlim(19, 181)
        ax.set_aspect(1 / math.cos(math.radians(float(y.mean()))))
        ax.set_axis_off()
        ax.set_title(f"{tree.COUNTRY[code]}: {len(cut)}")
        fig.tight_layout()
        fig.savefig(Path(folder) / f"{out}.png", dpi=70)
        plt.close(fig)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:] or list(tree.COUNTRY))
