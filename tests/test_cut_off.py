"""D073: which cut-off parts of a donor move to a neighbour (experiments/release-draft/render_map.py)."""
import sys
from pathlib import Path

import pytest

shapely = pytest.importorskip("shapely")
from shapely.geometry import Polygon, box  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "experiments" / "release-draft"))
render_map = pytest.importorskip("render_map")


def test_strip_touching_the_main_land_at_a_point_is_cut_off():
    main, strip = box(0, 1, 3, 2), Polygon([(1.5, 1), (1.505, 0), (1.495, 0)])
    outline = box(0.5, 0, 1.49, 1)
    start = {"EG": shapely.union_all([main, strip, box(1, 0.5, 1.5, 1)]), "SD": box(1.5, -1, 3, 0.99)}
    geoms = {"EG": shapely.MultiPolygon([main, strip]), "SD": shapely.difference(start["SD"], strip), "area/x": outline}
    moves, _ = render_map.cut_off(geoms, start, [("area/x", outline, ["EG"])])
    assert [(d, to) for d, to, *_ in moves] == [("EG", "SD")]


def test_land_an_outline_gave_to_a_region_stays_with_it():
    """Big Diomede: given to RU, which is also a donor of another outline; the rim is still US land."""
    island, rim = box(10, 0, 10.01, 0.01), box(9.999, -0.001, 10.011, 0.011)
    main, kuril = box(0, 0, 3, 3), box(3, 0, 4, 1)
    start = {"RU": shapely.union_all([main, kuril]), "US": rim}
    geoms = {"RU": shapely.MultiPolygon([main, island]), "US": shapely.difference(rim, island), "area/k": kuril}
    moves, _ = render_map.cut_off(geoms, start, [("RU", island, ["US"]), ("area/k", kuril, ["RU"])])
    assert not [m for m in moves if m[0] == "RU"]


def test_polygons_are_found_inside_a_nested_collection():
    a, b = box(0, 0, 1, 1), box(2, 0, 3, 1)
    nested = shapely.GeometryCollection([shapely.MultiPolygon([a, b]), shapely.LineString([(0, 0), (5, 5)])])
    assert len(render_map.polygons(nested)) == 2


def test_a_hand_decision_overrides_the_longest_border():
    main, strip = box(0, 2, 3, 3), box(0, 0.99, 3, 1)
    outline, below = box(0, 1, 3, 2), box(0, 0, 3, 0.99)
    start = {"GY": shapely.union_all([main, outline, strip]), "VE": below}
    outlines = [("area/e", outline, ["GY"])]
    def run(hand):
        geoms = {"GY": shapely.MultiPolygon([main, strip]), "VE": below, "area/e": outline, "BR": box(9, 9, 10, 10)}
        return [to for _, to, *_ in render_map.cut_off(geoms, start, outlines, None, hand)[0]]
    assert run([(shapely.Point(1.5, 0.995), "BR")]) == ["BR"]
    assert run([(shapely.Point(1.5, 0.5), "BR")]) != ["BR"]


def test_a_hand_decision_holds_for_a_wide_part():
    """Ilemi: a wide part cut off between two drawings of one line goes where the decision says; without one it stays."""
    main, wide = box(0, 0, 3, 1), box(0, 2, 3, 2.1)
    outline, above = box(0, 1, 3, 2), box(0, 2.1, 3, 3)
    start = {"KE": shapely.union_all([main, outline, wide]), "SS": above}
    outlines = [("area/i", outline, ["KE"])]
    def run(hand):
        geoms = {"KE": shapely.MultiPolygon([main, wide]), "SS": above, "area/i": outline}
        return [to for _, to, *_ in render_map.cut_off(geoms, start, outlines, None, hand)[0]]
    assert run([]) == []
    assert run([(shapely.Point(1.5, 2.05), "SS")]) == ["SS"]


def test_a_small_hole_is_closed_unless_somebody_holds_it():
    temple, pond = box(1, 1, 1.0005, 1.0005), box(2, 2, 2.0005, 2.0005)
    land = shapely.difference(box(0, 0, 3, 3), shapely.union(temple, pond))
    drawn = render_map.without_specks(land, render_map.tiny_land([land, temple]))
    assert not drawn.contains(temple.centroid) and drawn.contains(pond.centroid)
