import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "experiments" / "release-draft"))
import own_outlines  # noqa: E402

ATTRIBUTION = {"area/x": {"code": "AA"}}
CENSUS = {"y": {"iso_code": "BB"}}


def row(region, donors, remnants=""):
    return {"file": "f.geojson", "region": region, "donors": donors, "remnants_to": remnants}


def resolved(r, territories):
    return own_outlines.resolve([r], territories, ATTRIBUTION, CENSUS)


def test_an_outline_of_a_territory_stays_as_it_is():
    r = row("area/x", "AA;BB")
    assert resolved(r, {"area/x", "AA", "BB"}) == [r]


def test_an_outline_may_name_its_own_country_among_those_it_is_taken_from():
    r = row("AA", "AA;BB")
    assert resolved(r, {"AA", "BB"}) == [r]


def test_the_land_of_a_place_that_is_no_territory_goes_with_its_holder():
    assert resolved(row("area/x", "CC", "CC>area/x"), {"AA", "CC"}) == [row("AA", "CC", "CC>AA")]


def test_a_donor_that_is_no_territory_stands_for_its_country():
    assert resolved(row("CC", "rule/y", "rule/y>CC"), {"BB", "CC"}) == [row("CC", "BB", "BB>CC")]


def test_an_outline_inside_the_country_that_holds_it_is_left_out():
    assert resolved(row("area/x", "AA"), {"AA"}) == []


def test_a_place_without_a_country_stops_the_build():
    with pytest.raises(SystemExit):
        resolved(row("area/z", "AA"), {"AA"})
