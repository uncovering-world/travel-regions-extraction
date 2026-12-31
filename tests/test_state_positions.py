import csv
import importlib.util
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent / "data" / "state-positions"
spec = importlib.util.spec_from_file_location("state_positions_check", ROOT / "check.py")
check = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check)

ROW = {"region_id": "area/crimea", "state": "TR", "position": "belongs_to", "country": "UA",
       "speaker": "Ministry of Foreign Affairs", "voice": "own", "regime": "same", "stated_on": "2025-03-16",
       "source_url": "https://www.mfa.gov.tr/x", "quote": "the annexation of Ukraine's Autonomous Republic of Crimea",
       "evidence": "primary", "read_on": "2026-12-22", "note": ""}
NOT_FOUND = {**ROW, "position": "not_found", "country": "", "speaker": "", "voice": "", "regime": "", "stated_on": "", "source_url": "",
             "quote": "", "evidence": "", "note": "searched the foreign ministry site and the UN debate records"}
PAGE = "... on the annexation of Ukraine’s Autonomous Republic of Crimea by ..."


def why(**changes):
    return check.objection({**ROW, **changes})


def test_the_committed_file_is_valid():
    assert check.problems(check.read(ROOT / "positions.csv")) == []


def test_a_sourced_statement_is_accepted():
    assert why() is None


def test_every_statement_needs_its_proof():
    for field in ("source_url", "quote", "speaker", "voice", "regime", "evidence", "read_on"):
        assert why(**{field: ""}), field


def test_unknown_region_state_country_and_position_are_rejected():
    assert why(region_id="area/atlantis")
    assert why(state="ZZ")
    assert why(country="ZZ")
    assert why(position="probably")


def test_a_de_facto_state_can_be_named_as_the_country():
    assert why(region_id="area/abkhazia", state="NR", position="recognises", country="area/abkhazia") is None


def test_words_that_do_not_say_whose_it_is_name_no_country():
    assert why(position="unclear", country="") is None
    assert why(position="unclear")


def test_a_statement_of_a_fallen_regime_says_when_it_fell():
    assert why(regime="fallen")
    assert why(regime="fallen", note="government overthrown on 2024-12-08, https://example.org") is None


def test_a_party_speaking_for_the_state_is_marked():
    assert why(voice="relayed")
    assert why(voice="relayed", evidence="secondary") is None


def test_only_the_states_own_text_is_primary():
    assert why(voice="reported")
    assert why(voice="reported", evidence="secondary") is None


def test_wikipedia_needs_a_fixed_revision():
    assert why(source_url="https://en.wikipedia.org/wiki/Crimea", voice="reported", evidence="secondary")


def test_not_found_says_where_it_was_looked_for_and_claims_nothing():
    assert check.objection(NOT_FOUND) is None
    assert check.objection({**NOT_FOUND, "note": ""})
    assert check.objection({**NOT_FOUND, "country": "UA"})


def test_not_found_cannot_stand_beside_a_statement():
    assert check.problems([ROW, NOT_FOUND])


def test_not_found_can_stand_beside_a_fallen_regimes_words():
    old = {**ROW, "regime": "fallen", "note": "overthrown on 2024-12-08, https://example.org"}
    kept, left_out = check.add([old], [NOT_FOUND], {}.get)
    assert kept == [old, NOT_FOUND] and left_out == [] and check.problems(kept) == []


def test_statements_that_conflict_are_both_kept():
    other = {**ROW, "position": "rejects", "country": "RU"}
    assert check.problems(sorted([ROW, other], key=check.order)) == []


def test_add_takes_a_row_only_when_the_passage_is_on_the_page():
    pages = {ROW["source_url"]: PAGE}
    kept, left_out = check.add([], [ROW], pages.get)
    assert kept == [ROW] and left_out == []
    kept, left_out = check.add([], [{**ROW, "quote": "Crimea is part of Ukraine, says Ankara"}], pages.get)
    assert kept == [] and "not on the page" in left_out[0]
    kept, left_out = check.add([], [ROW], {}.get)
    assert kept == [] and "could not be read" in left_out[0]


def test_add_replaces_not_found_and_never_duplicates():
    kept, left_out = check.add([NOT_FOUND], [ROW, ROW], {ROW["source_url"]: PAGE}.get)
    assert kept == [ROW] and len(left_out) == 1


def test_add_does_not_replace_a_statement_with_not_found():
    kept, left_out = check.add([ROW], [NOT_FOUND], {}.get)
    assert kept == [ROW] and len(left_out) == 1


def test_files_are_written_and_read_back(tmp_path):
    path = tmp_path / "p.csv"
    check.write(path, [ROW])
    assert check.read(path) == [ROW]
    assert next(csv.reader(path.open())) == check.COLUMNS


spec = importlib.util.spec_from_file_location("state_positions_collect", ROOT / "collect.py")
collect = importlib.util.module_from_spec(spec)
spec.loader.exec_module(collect)


def test_a_cell_that_spans_rows_is_repeated():
    body = "<tr><td rowspan=\"2\">a</td><td>b</td></tr><tr><td>c</td></tr><tr><td>d</td><td>e</td></tr>"
    assert [[collect.bare(c) for c in cells] for _, cells in collect.grid(body)] == [["a", "b"], ["a", "c"], ["d", "e"]]


def test_the_last_date_of_a_cell_is_taken_at_its_own_precision():
    assert collect.dates("1 March 1976 16 June 2008") == "2008-06-16"
    assert collect.dates("April 1998") == "1998-04"
    assert collect.dates("1989") == "1989"
    assert collect.dates("unclear") == ""


def test_the_collected_files_are_whole():
    recognition, votes = check.read(ROOT / "recognition.csv"), check.read(ROOT / "votes.csv")
    assert {r["status"] for r in recognition} == {"recognises", "withdrew", "not_recognised"}
    assert {v["vote"] for v in votes} == {"yes", "no", "abstain", "absent"}
    for rows, key in ((recognition, "entity"), (votes, "region_id")):
        pairs = [(r[key], r["state"]) for r in rows]
        assert len(pairs) == len(set(pairs))
        assert {k for k, _ in pairs} <= check.REGIONS | {"XK"} and {s for _, s in pairs} <= check.STATES
        assert all(r["source_url"] and r["read_on"] for r in rows)
    for region in {v["region_id"] for v in votes}:
        rows = [v for v in votes if v["region_id"] == region]
        fewer = {"A/RES/62/243": 192, "A/RES/49/18": 183, "A/RES/35/20": 150}     # the members of that day that are states today
        assert len(rows) == len({v["state"] for v in rows}) == fewer.get(rows[0]["resolution"], 193)
    assert all(r["quote"] and (r["listed_under"] or len(r["quote"]) >= check.MIN_QUOTE) for r in recognition)


HEADING = "<tr><th>{}</th><th>{} UN member states</th></tr>"


def test_a_list_in_groups_is_read_whole_or_not_at_all():
    page = "<table>" + HEADING.format("One", 2) + "<tr><td>A</td><td>B</td></tr>" + HEADING.format("Two", 1) + "<tr><td>C</td><td></td></tr></table>"
    assert collect.grouped(page, {"name": "x", "groups": {"One": 2, "Two": 1}}) == {"A": "One", "B": "One", "C": "Two"}
    with pytest.raises(SystemExit):
        collect.grouped(page.replace("<td>B</td>", ""), {"name": "x", "groups": {"One": 2, "Two": 1}})


def test_no_state_both_recognises_an_entity_and_gives_its_land_to_another():
    stated = check.read(ROOT / "stated.csv")
    assert len(stated) == len({(r["region_id"], r["state"]) for r in stated}) and all(r["quote"] and r["group"] for r in stated)
    assert {r["region_id"] for r in stated} <= check.REGIONS and {r["state"] for r in stated} <= check.STATES
    recognises = {(r["entity"], r["state"]) for r in check.read(ROOT / "recognition.csv") if r["status"] == "recognises"}
    assert not recognises & {(r["region_id"], r["state"]) for r in stated}


def test_a_resolution_with_a_neutral_title_carries_the_sentence_that_names_the_owner():
    votes = json.loads((ROOT / "lists.json").read_text(encoding="utf-8"))["votes"]
    belize = next(v for v in votes if v["resolution"] == "A/RES/35/20")
    assert "Guatemala" in belize["text"] and "territorial integrity" in belize["text"] and belize["text_url"].startswith("https://")
    with (ROOT / "votes.csv").open(encoding="utf-8", newline="") as f:
        rows = [r for r in csv.DictReader(f) if r["region_id"] == "area/belize-guatemala-claim"]
    assert {r["owner"] for r in rows} == {"BZ"} and {r["voted_on"] for r in rows} == {"1980-11-11"}
    assert not {r["state"] for r in rows if r["vote"] == "yes"} & {"GT", "BO", "SV", "HN", "IL", "MA", "PY", "UY"}
    assert {r["state"]: r["vote"] for r in rows if r["state"] in ("DE", "RU", "CZ", "SK", "RS")} == {"DE": "yes", "RU": "yes"}
