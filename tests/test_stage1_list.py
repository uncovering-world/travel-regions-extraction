"""The edition's tables against the rules of process/rules.md."""
import csv
import importlib.util
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
LIST = REPO / "experiments" / "stage1-list"
spec = importlib.util.spec_from_file_location("to_facts", LIST / "to_facts.py")
to_facts = importlib.util.module_from_spec(spec)
spec.loader.exec_module(to_facts)

FACTS, INSIDE = to_facts.register()
LINKS = {r["area_id"]: r for r in to_facts.read("experiments/stage1-list/inputs/links.csv")}


def table(name):
    with (LIST / "inputs" / name).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def test_a_part_of_a_wider_place_has_the_same_holder_and_claimants():
    """Rule 12: only such a part is no territory of its own."""
    whole = {i: a for a, i in INSIDE.items() if LINKS[a]["basis"].startswith("own ISO entry")}      # entry -> its place in the register
    checked = 0
    for area, wider in INSIDE.items():
        other = FACTS.get(whole.get(wider, wider))
        if LINKS[area]["basis"].startswith("own ISO entry") or other is None or wider == "AQ":    # rule 3
            continue
        assert (FACTS[area]["holder"], FACTS[area]["claimants"]) == (other["holder"], other["claimants"]), area
        checked += 1
    assert checked >= 6


def test_an_edge_is_known_or_not_but_not_both_and_has_its_reason():
    edges, none = {r["area_id"]: r["edge"] for r in table("edges.csv")}, {r["area_id"]: r["basis"] for r in table("no_outline.csv")}
    assert not set(edges) & set(none)
    assert all(edges.values()) and all(none.values())
