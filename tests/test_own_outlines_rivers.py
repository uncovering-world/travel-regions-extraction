"""An outline closed by a river, and islands picked by a box (data/custom-geometries/build.py)."""
import importlib.util
import json
from pathlib import Path

import pytest

shapely = pytest.importorskip("shapely")
from shapely.geometry import Point, shape  # noqa: E402

BUILD = Path(__file__).resolve().parents[1] / "data" / "custom-geometries" / "build.py"
spec = importlib.util.spec_from_file_location("custom_geometries_build", BUILD)
build = importlib.util.module_from_spec(spec)
spec.loader.exec_module(build)


def rivers(tmp_path, second=((1, 1), (2, 0))):
    ways = [(1, ((0, 0), (1, 1))), (2, second)]
    path = tmp_path / "rivers.json"
    path.write_text(json.dumps({"elements": [{"type": "way", "id": i, "version": 4, "tags": {},
                    "geometry": [{"lon": x, "lat": y} for x, y in line]} for i, line in ways]}))
    return path


def selection(**changed):
    return {"elements": [["way", 1, 4], ["way", 2, 4]], "river_ring": {"prolong_deg": 0.1, "close_through": [[1, -2]]}, **changed}


def test_the_land_between_a_river_and_the_border_beyond_which_the_ring_closes(tmp_path):
    ring = shape(build.river_ring(rivers(tmp_path), selection())[0])
    assert ring.contains(Point(1, 0.9)) and not ring.contains(Point(1, 1.1)) and ring.contains(Point(-0.05, -0.06))


def test_a_gap_in_the_river_or_another_version_stops_the_build(tmp_path):
    with pytest.raises(SystemExit, match="do not join"):
        build.river_ring(rivers(tmp_path, ((1.2, 1), (2, 0))), selection())
    with pytest.raises(SystemExit, match="version 4 in the input, pinned 5"):
        build.river_ring(rivers(tmp_path), selection(elements=[["way", 1, 5], ["way", 2, 4]]))
