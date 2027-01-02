#!/usr/bin/env python3
"""A rough map of tree.py's regions: every small area takes the region of the destination nearest to it. For looking only."""
import math
import sys

import matplotlib
import numpy as np
import shapely

matplotlib.use("Agg")
from matplotlib import pyplot as plt  # noqa: E402
from matplotlib.collections import PolyCollection  # noqa: E402

import first_look  # noqa: E402
import tree  # noqa: E402

LEVEL = {"IT": ("ITA", 3), "TH": ("THA", 2), "JP": ("JPN", 2), "NP": ("NPL", 3), "GB": ("GBR", 2), "ID": ("IDN", 2)}


def main(path, least=10, share=0.8):
    t = tree.Tree("sights")
    fig, axes = plt.subplots(2, 3, figsize=(20, 14))
    for ax, (code, level) in zip(axes.flat, LEVEL.items()):
        cut = t.cut(tree.COUNTRY[code], least, share)
        spots = [(float(t.rows[p]["lon"]), float(t.rows[p]["lat"]), k) for k, v in cut.items() for p in v if t.rows[p]["lat"]]
        shape = np.array([r[3] for r in first_look.areas(*level)])
        c = shapely.point_on_surface(shape)
        x, y = shapely.get_x(c), shapely.get_y(c)
        a, b = np.array([s[0] for s in spots]), np.array([s[1] for s in spots])
        squeeze = math.cos(math.radians(float(y.mean())))
        of = np.array([spots[int(np.hypot((a - i) * squeeze, b - j).argmin())][2] for i, j in zip(x, y)])
        for k, name in enumerate(sorted(cut)):
            whole = [p for g in shape[of == name] for p in shapely.get_parts(g) if p.geom_type == "Polygon"]
            if not whole:
                continue
            ax.add_collection(PolyCollection([np.asarray(p.exterior.coords) for p in whole], facecolors=plt.cm.tab20((k * 7) % 20), edgecolors="none"))
            big = max(shapely.get_parts(shapely.union_all(np.array(whole))), key=lambda p: p.area).representative_point()
            ax.text(big.x, big.y, name.replace(" (prefecture)", "").replace(" (province)", ""), fontsize=7, ha="center")
        ax.autoscale()
        ax.set_aspect(1 / squeeze)
        ax.set_axis_off()
        ax.set_title(f"{tree.COUNTRY[code]}: {len(cut)}")
    fig.tight_layout()
    fig.savefig(path, dpi=75)


if __name__ == "__main__":
    main(sys.argv[1])
