"""Step 4 of the process, on invented places."""
import importlib.util
from pathlib import Path

import pytest

SPEC = importlib.util.spec_from_file_location("decide", Path(__file__).resolve().parents[1] / "process" / "4-decide.py")
step = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(step)
CLAIMED = {"civilians": "yes", "holder": "XA", "claimants": "XA XB", "line": "yes", "zone": "no", "owner": "-",
           "act": ["XB 2029-03-01", "XB 2024"]}
CHECK = importlib.util.spec_from_file_location("check", SPEC.origin.replace("4-decide", "3-check"))
check = importlib.util.module_from_spec(CHECK)
CHECK.loader.exec_module(check)
RULE = {"rule": "permit", "who": "all", "in_force": "yes", "since": "2010", "unit": "top", "people": "yes"}


def answer(base, **change):
    f = {k: v if isinstance(v, list) else [v] for k, v in {**base, **change}.items()}
    return step.decide(f, 2030)[0]


@pytest.mark.parametrize("change, expected", [
    ({}, "territory"),
    ({"civilians": "no"}, "no"),
    ({"civilians": "unknown"}, "no"),
    ({"civilians": "no", "area_km2": "2500"}, "territory"),
    ({"line": "no"}, "no"),
    ({"act": ["XB 2029-03-01", "XB 2029-08-01"]}, "no"),       # two acts in one year
    ({"act": ["XB 2029", "XB 2020"]}, "no"),                   # the older one is out of the ten years
    ({"act": ["XB 2029", "XB 2021"]}, "territory"),
    ({"act": ["XB 2029", "XC 2024"], "claimants": "XA XB XC"}, "no"),   # each claimant for itself
    ({"claimants": "XA", "act": []}, "no"),
    ({"claimants": "none", "holder": "none", "civilians": "no", "act": []}, "territory"),
    ({"zone": "yes", "holder": "none", "act": []}, "territory"),
    ({"zone": "yes", "holder": "none", "civilians": "no"}, "no"),
    ({"holder": "split", "act": ["XA 2028", "XA 2029", "XB 2028", "XB 2029"]}, "no"),    # no line between the parts is known
    ({"holder": "split", "zone": "yes", "act": []}, "territory"),
    ({"owner": "XC", "claimants": "XC", "act": []}, "territory"),
    ({"owner": "XC", "claimants": "XC", "act": [], "civilians": "no"}, "no"),
])
def test_whose(change, expected):
    assert answer(CLAIMED, **change) == expected


def test_an_entry_rule_makes_no_territory():
    assert answer(RULE) == "no"
    assert answer({**CLAIMED, **RULE}, act=[]) == "no"
    assert answer({**CLAIMED, **RULE}) == "territory"          # by the claim


SPLIT = {**{k: v for k, v in CLAIMED.items() if k != "line"}, "front": "no", "unsettled": "no", "stated": "yes"}


@pytest.mark.parametrize("change, expected", [
    ({}, "territory"),
    ({"front": "yes"}, "no"),
    ({"unsettled": "yes"}, "no"),
    ({"stated": "no"}, "no"),
    ({"stated": "unknown"}, "no"),
    ({"front": "unknown", "unsettled": "unknown"}, "territory"),               # only a "yes" takes the edge away
    ({"zone": "yes", "unsettled": "yes", "act": []}, "territory"),             # the two have agreed about the land itself
    ({"zone": "yes", "front": "yes", "act": []}, "no"),
    ({"zone": "yes", "unsettled": "yes", "stated": "no", "act": []}, "no"),
    ({"drawn": "no"}, "no"),
    ({"drawn": "yes"}, "territory"),
])
def test_the_edge_follows_from_three_questions_and_the_search_for_an_outline(change, expected):
    assert answer(SPLIT, **change) == expected


def test_a_place_without_an_edge_has_the_same_reason_whichever_question_took_it():
    told = {step.decide({k: v if isinstance(v, list) else [v] for k, v in f.items()}, 2030) for f in (
        {**CLAIMED, "line": "no"}, {**CLAIMED, "drawn": "no"}, {**SPLIT, "front": "yes"}, {**SPLIT, "unsettled": "yes"},
        {**SPLIT, "stated": "no"}, {**SPLIT, "drawn": "no"})}
    assert told == {("no", "nobody can draw its edge; the land stays with its holder")}


def table(tmp_path, facts):
    path = tmp_path / "facts.csv"
    path.write_text("place,field,value\n" + "".join(f"P,{k},{v}\n" for k, vs in facts.items() for v in (vs if isinstance(vs, list) else [vs])))
    return check.load(str(path))[1]


def test_the_check_takes_the_three_questions_or_the_one_of_old_tables(tmp_path):
    assert table(tmp_path, CLAIMED) == table(tmp_path, SPLIT) == table(tmp_path, {**SPLIT, "drawn": "no"}) == []
    assert table(tmp_path, {k: v for k, v in SPLIT.items() if k != "unsettled"}) == ["P: unsettled is missing"]
    assert table(tmp_path, {k: v for k, v in CLAIMED.items() if k != "line"}) == [f"P: {k} is missing" for k in ("front", "unsettled", "stated")]
    assert table(tmp_path, {**SPLIT, "line": "yes"}) == ["P: line is there beside front, unsettled, stated"]
    assert table(tmp_path, {**SPLIT, "stated": "maybe"}) == ["P: stated = 'maybe'"]


@pytest.mark.parametrize("holder,claimants,owner,expected", [
    ("AA", "AA BB", "-", "AA"),                                  # the holder says that it is its own
    ("AA", "AA", "-", "AA"),
    ("AA", "BB", "-", "BB"),                                     # the holder itself says that it is the other's
    ("AA", "BB CC", "-", "the neighbour claimed by BB CC"),      # the holder does not claim it, several others do
    ("AA", "none", "BB", "BB"),                                  # leased
    ("split", "AA BB", "-", ""),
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


def test_the_check_names_rows_of_one_holder_with_different_answers():
    valley = {"holder": ["XA"], "claimants": ["XA XB"], "civilians": ["yes"], "line": ["yes"]}
    glacier = {**valley, "civilians": ["no"]}
    other = {**glacier, "claimants": ["XA XC"]}
    assert check.one_piece({"Valley": valley, "Glacier": glacier, "Other": other}) == [
        "held by XA, claimed by XA XB, `civilians` differs. no: Glacier; yes: Valley"]
    assert check.one_piece({"Valley": valley, "Other": other}) == []


def test_the_check_names_a_front_that_only_one_row_of_a_piece_has():
    east = {"holder": ["XA"], "claimants": ["XA XB"], "civilians": ["yes"], "front": ["yes"], "unsettled": ["no"], "stated": ["yes"]}
    assert check.one_piece({"East": east, "West": {**east, "front": ["no"]}}) == [
        "held by XA, claimed by XA XB, `front` differs. no: West; yes: East"]
