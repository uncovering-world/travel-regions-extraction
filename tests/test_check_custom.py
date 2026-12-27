"""An outline must not lose its land to a territory that was cut out of the country it takes from."""
import importlib.util
import json
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]
pytest.importorskip("shapely")
pytest.importorskip("pyproj")
spec = importlib.util.spec_from_file_location("check_custom", REPO / "experiments/release-draft/check_custom.py")
check = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check)


def row(donors, taken):
    return {"region": "area/x", "unit": "x.geojson", "donors": donors, "taken_from": taken}


def test_land_lost_to_an_entry_rule_territory_of_a_donor_is_reported():
    assert check.swallowed([row(["EG", "SD"], {"clipped away: rule/sd-red-sea": 17799.25, "EG": 52.34})])


def test_the_territory_named_as_donor_is_no_loss():
    assert not check.swallowed([row(["EG", "SD", "rule/sd-red-sea"], {"rule/sd-red-sea": 17799.25, "EG": 52.34})])


def test_a_neighbour_beyond_the_border_is_no_loss():
    assert not check.swallowed([row(["IN", "NP"], {"IN": 331.96, "NP": 65.7, "clipped away: rule/cn-tibet": 12.84})])


def test_an_outline_that_takes_nothing_is_reported():
    assert check.swallowed([row(["SD"], {"clipped away: ET": 5.0})])


def test_no_outline_of_the_package_loses_land():
    report = json.loads((REPO / "experiments/release-draft/release/custom_check.json").read_text(encoding="utf-8"))
    assert check.swallowed(report["custom_geometries"]) == []
