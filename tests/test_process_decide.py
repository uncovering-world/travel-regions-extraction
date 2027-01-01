"""Step 4 of the process, on invented places."""
import importlib.util
from pathlib import Path

import pytest

SPEC = importlib.util.spec_from_file_location("decide", Path(__file__).resolve().parents[1] / "process" / "4-decide.py")
step = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(step)
CLAIMED = {"holder": "XA", "claimants": "XA XB", "zone": "no", "owner": "-",
           "act": ["XB 2029-03-01", "XB 2024"]}
CHECK = importlib.util.spec_from_file_location("check", SPEC.origin.replace("4-decide", "3-check"))
check = importlib.util.module_from_spec(CHECK)
CHECK.loader.exec_module(check)
RULE = {"rule": "permit", "who": "all", "in_force": "yes", "since": "2010", "unit": "top", "people": "yes"}


def answer(base, **change):
    f = {k: v if isinstance(v, list) else [v] for k, v in {**base, **change}.items()}
    return step.decide(f, 2030)[0]


@pytest.mark.parametrize("change, expected", [
    ({}, "territory"),                                         # neither its size nor its people are asked
    ({"drawn": "yes"}, "territory"),
    ({"drawn": "no"}, "no"),
    ({"act": ["XB 2029-03-01", "XB 2029-08-01"]}, "no"),       # two acts in one year
    ({"act": ["XB 2029", "XB 2020"]}, "no"),                   # the older one is out of the ten years
    ({"act": ["XB 2029", "XB 2021"]}, "territory"),
    ({"act": ["XB 2029", "XC 2024"], "claimants": "XA XB XC"}, "no"),   # each claimant for itself
    ({"claimants": "XA", "act": []}, "no"),
    ({"claimants": "XB"}, "no"),                               # the holder does not claim it: nobody disputes whose it is
    ({"claimants": "XB XC"}, "territory"),                     # nor here, but two others do
    ({"claimants": "none", "holder": "none", "act": []}, "territory"),
    ({"zone": "yes", "holder": "none", "act": [], "civilians": "yes"}, "territory"),
    ({"zone": "yes", "holder": "none", "act": [], "civilians": "no"}, "no"),
    ({"zone": "yes", "holder": "none", "civilians": "no"}, "territory"),        # claimed by both
    ({"zone": "yes", "holder": "none", "act": [], "civilians": "yes", "drawn": "no"}, "no"),
    ({"holder": "split"}, "territory"),                        # a front inside it is no border of a territory
    ({"holder": "split", "claimants": "XB"}, "no"),
    ({"owner": "XC", "claimants": "XC", "act": []}, "no"),     # leased
    ({"owner": "XC", "claimants": "XC", "act": ["XC 2028", "XC 2029"]}, "no"),
    ({"owner": "XC", "claimants": "XB XC"}, "territory"),      # leased, and its owner is disputed
])
def test_whose(change, expected):
    assert answer(CLAIMED, **change) == expected


def test_a_place_of_the_consumer_without_an_outline_is_told_apart():
    f = {k: v if isinstance(v, list) else [v] for k, v in {**CLAIMED, "drawn": "no", "places": "yes"}.items()}
    assert step.decide(f, 2030) == ("no", step.TO_FIND)
    assert step.decide({**f, "places": ["no"]}, 2030) == ("no", step.NO_OUTLINE)


def test_an_entry_rule_makes_no_territory():
    assert answer(RULE) == "no"
    assert answer({**CLAIMED, **RULE}, act=[]) == "no"
    assert answer({**CLAIMED, **RULE}) == "territory"          # by the claim


def table(tmp_path, facts):
    path = tmp_path / "facts.csv"
    path.write_text("place,field,value\n" + "".join(f"P,{k},{v}\n" for k, vs in facts.items() for v in (vs if isinstance(vs, list) else [vs])))
    return check.load(str(path))[1]


def test_the_check_wants_every_fact_and_residents_of_a_zone_only(tmp_path):
    assert table(tmp_path, CLAIMED) == table(tmp_path, {**CLAIMED, "drawn": "no", "places": "no"}) == []
    assert table(tmp_path, {k: v for k, v in CLAIMED.items() if k != "owner"}) == ["P: owner is missing"]
    assert table(tmp_path, {**CLAIMED, "zone": "yes"}) == ["P: civilians is missing, and it is a zone"]
    assert table(tmp_path, {**CLAIMED, "zone": "maybe"}) == ["P: zone = 'maybe'"]


@pytest.mark.parametrize("holder,claimants,owner,expected", [
    ("AA", "AA BB", "-", "AA"),                                  # the holder says that it is its own
    ("AA", "AA", "-", "AA"),
    ("AA", "BB", "-", "BB"),                                     # the holder itself says that it is the other's
    ("AA", "BB CC", "-", "the neighbour claimed by BB CC"),      # the holder does not claim it, several others do
    ("AA", "none", "BB", "BB"),                                  # leased
    ("split", "AA BB", "-", ""),
    ("split", "BB", "-", "BB"),                                  # several hold it, one claims it
])
def test_whose_land_a_special_place_is_drawn_with(holder, claimants, owner, expected):
    assert step.drawn_with({"holder": [holder], "claimants": [claimants], "owner": [owner]}) == expected


@pytest.mark.parametrize("acts, made, missing", [
    (["XB 2029", "XB 2024"], 0, 0),       # two years found: no search is missing
    (["XB 2029"], 5, 0),                  # looked everywhere
    (["XB 2029"], 4, 1), ([], 0, 1)])
def test_a_claim_without_acts_needs_all_its_searches(tmp_path, acts, made, missing):
    table = tmp_path / "searches.csv"
    table.write_text("place,who,query,made\n" + "".join(f"P,XB,query {i},yes\n" for i in range(made)) + "P,XB,refused,no\n")
    facts = {"P": {"holder": ["XA"], "claimants": ["XA XB"], "act": acts}}
    assert len(check.unsearched(facts, str(table))) == missing


@pytest.mark.parametrize("answer, made, missing", [("unknown", 1, 1), ("unknown", 2, 0), ("no", 0, 0)])
def test_unknown_residents_need_two_searches(tmp_path, answer, made, missing):
    table = tmp_path / "searches.csv"
    table.write_text("place,who,query,made\n" + "".join(f"P,civilians,query {i},yes\n" for i in range(made)))
    assert len(check.unsearched({"P": {"holder": ["XA"], "claimants": ["XA"], "civilians": [answer]}}, str(table))) == missing
