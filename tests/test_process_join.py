"""Two readers of step 3 become one table (process/3-join.py), on invented places."""
import csv
import importlib.util
from pathlib import Path

SPEC = importlib.util.spec_from_file_location("join", Path(__file__).resolve().parents[1] / "process" / "3-join.py")
join = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(join)


def table(path, rows):
    with open(path, "w", encoding="utf-8", newline="") as handle:
        w = csv.writer(handle)
        w.writerow(join.COLUMNS)
        w.writerows([p, f, v, f"https://{path.stem}.example", "words", ""] for p, f, v in rows)
    return str(path)


def two(tmp_path, first, second):
    return join.compare(join.read(table(tmp_path / "one.csv", first)), join.read(table(tmp_path / "two.csv", second)), 2030)


def test_same_answers_are_taken_once_with_both_sources(tmp_path):
    agreed, left = two(tmp_path, [("Orsa", "claimants", "XA XB")], [("Orsa", "claimants", "XB XA")])
    assert left == []
    assert [r["value"] for r in agreed] == ["XA XB"]
    assert "https://two.example" in agreed[0]["doubt"]


def test_different_answers_are_left_to_the_third(tmp_path):
    agreed, left = two(tmp_path, [("Orsa", "civilians", "yes")], [("Orsa", "civilians", "unknown")])
    assert agreed == []
    assert [(r["place"], r["field"], r["first"], r["second"]) for r in left] == [("Orsa", "civilians", "yes", "unknown")]


def test_a_place_that_only_one_has_is_left_to_the_third(tmp_path):
    _, left = two(tmp_path, [("Orsa", "zone", "no")], [("Orsa", "zone", "no"), ("Orsa (XB)", "zone", "no")])
    assert [(r["place"], r["first"], r["second"]) for r in left] == [("Orsa (XB)", "", "no")]


def test_other_acts_with_the_same_outcome_are_all_kept(tmp_path):
    base = [("Orsa", "holder", "XA"), ("Orsa", "claimants", "XA XB")]
    agreed, left = two(tmp_path, base + [("Orsa", "act", "XB 2029-01"), ("Orsa", "act", "XB 2024")],
                       base + [("Orsa", "act", "XB 2028"), ("Orsa", "act", "XB 2024")])
    assert left == []
    assert sorted(r["value"] for r in agreed if r["field"] == "act") == ["XB 2024", "XB 2028", "XB 2029-01"]


def test_acts_are_left_to_the_third_if_only_one_reader_found_two_years(tmp_path):
    base = [("Orsa", "holder", "XA"), ("Orsa", "claimants", "XA XB")]
    agreed, left = two(tmp_path, base + [("Orsa", "act", "XB 2029"), ("Orsa", "act", "XB 2024")], base + [("Orsa", "act", "XB 2029")])
    assert [(r["field"], r["first"], r["second"]) for r in left] == [("act", "XB 2024, XB 2029", "XB 2029")]
    assert not [r for r in agreed if r["field"] == "act"]


def test_settled_rows_fill_the_open_ones_and_nothing_else(tmp_path):
    agreed, left = two(tmp_path, [("Orsa", "zone", "no"), ("Orsa", "civilians", "yes")], [("Orsa", "zone", "no"), ("Orsa", "civilians", "no")])
    done = join.read(table(tmp_path / "three.csv", [("Orsa", "civilians", "yes")]))
    rows, errors = join.settle(agreed, left, done)
    assert errors == []
    assert [(r["field"], r["value"]) for r in rows] == [("civilians", "yes"), ("zone", "no")]
    _, errors = join.settle(agreed, left, [])
    assert errors == ["Orsa: civilians is not settled"]
    _, errors = join.settle(agreed, left, done + join.read(table(tmp_path / "more.csv", [("Orsa", "zone", "yes")])))
    assert errors == ["Orsa: zone was not open"]


def test_a_row_may_be_dropped_by_the_third(tmp_path):
    agreed, left = two(tmp_path, [], [("Orsa (XB)", "zone", "no")])
    rows, errors = join.settle(agreed, left, join.read(table(tmp_path / "three.csv", [("Orsa (XB)", "zone", "drop")])))
    assert (rows, errors) == ([], [])


def test_that_nobody_acted_is_said_by_a_row_none(tmp_path):
    base = [("Orsa", "holder", "XA"), ("Orsa", "claimants", "XA XB")]
    agreed, left = two(tmp_path, base + [("Orsa", "act", "XB 2029"), ("Orsa", "act", "XB 2024")], base)
    rows, errors = join.settle(agreed, left, join.read(table(tmp_path / "three.csv", [("Orsa", "act", "none")])))
    assert errors == []
    assert not [r for r in rows if r["field"] == "act"]


def test_a_changed_rule_takes_its_companions_along(tmp_path):
    agreed, left = two(tmp_path, [("Orsa", "rule", "none"), ("Orsa", "since", "-")], [("Orsa", "rule", "check"), ("Orsa", "since", "-")])
    assert [r["field"] for r in left] == ["rule"]
    rows, errors = join.settle(agreed, left, join.read(table(tmp_path / "three.csv", [("Orsa", "rule", "check"), ("Orsa", "since", "2001")])))
    assert errors == []
    assert [(r["field"], r["value"]) for r in rows] == [("rule", "check"), ("since", "2001")]
