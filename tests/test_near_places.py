"""Borders near places (D106): many small squares of one country's outline, handled where they lie."""
import sys
from pathlib import Path

import pytest

shapely = pytest.importorskip("shapely")
pytest.importorskip("numpy")
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "experiments" / "release-draft"))
from clusters import clusters  # noqa: E402

box = shapely.box


def test_far_squares_are_handled_apart_and_near_ones_together():
    squares = shapely.MultiPolygon([box(0, 0, .02, .02), box(.1, 0, .12, .02), box(50, 10, 50.02, 10.02)])
    groups = clusters(squares)
    assert [len(shapely.get_parts(g)) for g in groups] == [2, 1]
    assert shapely.union_all(groups).equals(squares)


def test_one_polygon_stays_as_it_is():
    assert clusters(box(0, 0, 1, 1)) == [box(0, 0, 1, 1)]


def test_a_cut_leaves_the_other_islands_alone():
    from render_map import minus
    country = shapely.MultiPolygon([box(0, 0, 10, 10), box(20, 0, 21, 1)])
    left = minus(country, box(9, 4, 11, 6))
    assert left.is_valid and left.area == pytest.approx(country.area - 2)
    assert any(p.equals(box(20, 0, 21, 1)) for p in left.geoms)
    assert minus(country, box(15, 0, 16, 1)) is country


def test_a_stray_line_in_a_clipped_country_does_no_harm():
    from render_map import minus
    country = shapely.GeometryCollection([box(0, 0, 2, 2), box(5, 0, 6, 1), shapely.LineString([(8, 0), (9, 0)])])
    assert minus(country, box(1, 0, 2, 2)).area == pytest.approx(3)


def test_a_square_across_a_spit_moves_nothing_beyond_it(tmp_path, monkeypatch):
    """The Curonian Spit: a square on the border cuts each half off from its country's main land; both halves stay."""
    import json
    import render_map
    folder = tmp_path / "data" / "custom-geometries"
    folder.mkdir(parents=True)
    square = box(4.9, 0, 5.05, .01)                   # the border runs at 5.05 and not at 5
    (folder / "near-places-ru.geojson").write_text(json.dumps(
        {"features": [{"type": "Feature", "properties": {}, "geometry": shapely.geometry.mapping(square)}]}))
    monkeypatch.setattr(render_map, "REPO", tmp_path)
    monkeypatch.setattr(render_map, "OUT", tmp_path)
    # the detail layer: the spit round the square, and a piece of each main land that does not touch it there
    spit = {"RU": shapely.union_all([box(4, 0, 5, .01), box(0, 0, 1, 1)]), "LT": shapely.union_all([box(5, 0, 6, .01), box(9, 0, 10, 1)])}
    geoms = dict(spit)
    render_map.apply_own(geoms, [{"region_id": "RU", "source": "custom geometry", "unit": "near-places-ru.geojson", "clip_to": "LT"}],
                         {"RU": box(0, -5, 1, 5), "LT": box(9, -5, 10, 5)})
    assert geoms["RU"].area == pytest.approx(spit["RU"].area + .0005)
    assert geoms["LT"].area == pytest.approx(spit["LT"].area - .0005)
