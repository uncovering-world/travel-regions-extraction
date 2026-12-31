"""An outline may lie in pieces all over a long border (near-places-us: a square here, a square there). Whatever works in the
box around an outline takes it cluster by cluster, or the box is a continent."""
from __future__ import annotations

import shapely

REACH = 0.25               # degrees: parts nearer than twice this are handled together


def clusters(geom) -> list:
    """The polygons of geom in groups that lie near each other, in a fixed order."""
    parts = [p for p in shapely.get_parts(shapely.get_parts([geom])) if p.geom_type == "Polygon" and not p.is_empty]
    if len(parts) < 2:
        return [geom]
    boxes = shapely.union_all([shapely.box(*p.bounds).buffer(REACH, join_style="mitre") for p in parts])
    groups = [[] for _ in shapely.get_parts(boxes)]
    tree = shapely.STRtree(shapely.get_parts(boxes))
    for p in parts:
        groups[tree.query(p.representative_point(), predicate="intersects")[0]].append(p)
    out = [shapely.MultiPolygon(g) if len(g) > 1 else g[0] for g in groups if g]
    return sorted(out, key=lambda g: g.bounds)
