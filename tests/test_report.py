"""The report: its land can be read back, every sentence has both languages, and the page asks for no sentence that is missing."""
import importlib.util
import json
import re
from pathlib import Path

import pytest

REPORT = Path(__file__).resolve().parents[1] / "tools/report"


def test_land_is_read_back_as_it_was_written():
    pytest.importorskip("shapely")
    spec = importlib.util.spec_from_file_location("report_land", REPORT / "land.py")
    land = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(land)
    ring = [[-179.99999, -84.0], [0.0, 0.00001], [179.5, 83.12345]]
    assert land.decode(land.encode(ring)).round(5).tolist() == ring


def test_every_territory_has_land():
    land = json.loads((REPORT / "land.json").read_text(encoding="utf-8"))
    rows = (REPORT.parents[1] / "experiments/release-draft/release/regions.csv").read_text(encoding="utf-8").splitlines()[1:]
    assert sorted(land) == sorted(r.split(",")[0] for r in rows)
    assert all(land.values())


def test_sentences():
    texts = json.loads((REPORT / "texts.json").read_text(encoding="utf-8"))
    for key, pair in texts.items():
        assert len(pair) == 2 and all(pair), key
        assert sorted(re.findall(r"\{\w+\}", pair[0])) == sorted(re.findall(r"\{\w+\}", pair[1])), key
        assert pair[0].count("\n") == pair[1].count("\n"), key
    page = (REPORT / "page.js").read_text(encoding="utf-8") + (REPORT / "page.html").read_text(encoding="utf-8")
    asked = set(re.findall(r"\bT\('(\w+)'", page)) | set(re.findall(r'data-t="(\w+)"', page))
    assert not {a for a in asked if a not in texts and not a.endswith("_")}


def test_no_place_of_the_consumer_in_the_package():
    """The consumer's catalogue is not public: no table of the package may have its places as rows."""
    for table in (REPORT.parents[1] / "experiments/release-draft/release").glob("*.csv"):
        if table.name != "added_land_D081.csv":
            with table.open(encoding="utf-8") as handle:
                assert not {"place_id", "location_id", "experience_id", "example_point"} & set(handle.readline().strip().split(",")), table.name
