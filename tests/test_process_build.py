"""Step 8 of process/ on a small world: two countries side by side, an enclave, a disputed strip, an islet the base map lacks."""
import csv
import json
import subprocess
import sys
from pathlib import Path

import pytest

pytest.importorskip("shapely")
SCRIPT = Path(__file__).resolve().parents[1] / "process" / "8-build.py"


def box(x0, y0, x1, y1):
    return {"type": "Polygon", "coordinates": [[[x0, y0], [x1, y0], [x1, y1], [x0, y1], [x0, y0]]]}


def table(path, head, *body):
    with path.open("w", newline="") as f:
        csv.writer(f).writerows([head.split(","), *body])


def world(d: Path):
    collection = lambda *fs: json.dumps({"type": "FeatureCollection", "features": [
        {"type": "Feature", "properties": {"feature": n}, "geometry": g} for n, g in fs]})
    (d / "outlines").mkdir()
    (d / "base.geojson").write_text(collection(("a", box(0, 0, 10, 10)), ("b", box(10, 0, 20, 10))))
    (d / "outlines" / "strip.geojson").write_text(collection(("x", box(8, 0, 12, 10))))
    (d / "outlines" / "town.geojson").write_text(collection(("x", box(9, 4, 9.5, 5))))
    (d / "outlines" / "islet.geojson").write_text(collection(("x", box(30, 0, 31, 1))))
    table(d / "countries.csv", "code,code3,name", ["AA", "AAA", "A"], ["BB", "BBB", "B"])
    table(d / "base.csv", "feature,name,to,why", ["a", "A", "AA", ""], ["b", "B", "BB", ""])
    table(d / "land.csv", "file,place,to,from,adds,source,url,version,whose_line,doubt",
          ["strip", "Strip", "Strip", "AA", "no", "s", "", "", "", ""], ["town", "Town", "Town", "AA", "no", "s", "", "", "", ""],
          ["islet", "Islet", "BB", "", "yes", "s", "", "", "", ""])
    fact = lambda place, **kv: [[place, k, v, "", "", ""] for k, v in kv.items()]
    table(d / "facts.csv", "place,field,value,source_url,quote,doubt",
          *fact("Strip", civilians="yes", holder="AA", claimants="AA BB", line="yes", owner="-", zone="no"),
          ["Strip", "act", "BB 2028", "", "", ""], ["Strip", "act", "BB 2029", "", "", ""],
          *fact("Town", rule="permit", who="all", in_force="yes", since="2001", unit="detached", people="yes"))
    table(d / "names.csv", "territory,name,country,source_url,doubt", ["AA", "A", "AA", "", ""], ["BB", "B", "BB", "", ""],
          ["Strip", "Strip", "none", "", ""], ["Town", "Town", "AA", "", ""])
    table(d / "votes.csv", "place,resolution,date,owner,state,vote,source_url", ["Strip", "1", "2020-01-01", "BB", "CC", "yes", ""],
          ["Strip", "2", "2025-01-01", "BB", "CC", "no", ""], ["Strip", "2", "2025-01-01", "BB", "DD", "yes", ""])
    table(d / "recognition.csv", "entity,state,answer,since,source_url,quote,doubt", ["ZZ", "CC", "no", "", "", "", ""], ["ZZ", "DD", "no", "", "", "", ""])


def run(d, *args):
    return subprocess.run([sys.executable, str(SCRIPT), *args, "--folder", str(d)], capture_output=True, text=True)


def test_small_world(tmp_path):
    world(tmp_path)
    r = run(tmp_path, "build", "--day", "2030-01-01")
    assert r.returncode == 0, r.stderr
    rows = {x["territory"]: x for x in csv.DictReader((tmp_path / "set" / "territories.csv").open())}
    assert set(rows) == {"AA", "BB", "Strip", "Town"}
    assert rows["Strip"]["country"] == "none" and rows["Strip"]["claimants"] == "AA BB"
    views = {(v["territory"], v["state"]): v["belongs_to"] for v in csv.DictReader((tmp_path / "set" / "views.csv").open())}
    assert views == {("Strip", "AA"): "AA", ("Strip", "BB"): "BB", ("Strip", "DD"): "BB"}      # CC voted yes once, not at the latest vote
    from shapely.geometry import shape
    land = {f["properties"]["territory"]: shape(f["geometry"]) for f in json.loads((tmp_path / "set" / "territories.geojson").read_text())["features"]}
    assert land["AA"].area == pytest.approx(80) and land["Strip"].area == pytest.approx(19.5) and land["Town"].area == pytest.approx(0.5)
    assert land["BB"].area == pytest.approx(101)                                             # not cut: it is not in `from`; the islet is added


def test_a_claim_to_a_whole_country_is_a_claim_to_its_parts(tmp_path):
    world(tmp_path)
    with (tmp_path / "facts.csv").open("a", newline="") as f:
        csv.writer(f).writerows([["AA", k, v, "", "", ""] for k, v in {
            "civilians": "yes", "holder": "AA", "claimants": "AA BB", "stated": "yes", "drawn": "yes", "front": "no",
            "unsettled": "no", "zone": "no", "owner": "-", "act": "BB 2028"}.items()] + [["AA", "act", "BB 2029", "", "", ""]])
    with (tmp_path / "recognition.csv").open("a", newline="") as f:
        csv.writer(f).writerow(["AA", "CC", "recognises", "", "", "", ""])
    r = run(tmp_path, "build", "--day", "2030-01-01")
    assert r.returncode == 0, r.stderr
    rows = {x["territory"]: x for x in csv.DictReader((tmp_path / "set" / "territories.csv").open())}
    views = {}
    for v in csv.DictReader((tmp_path / "set" / "views.csv").open()):
        views.setdefault(v["territory"], {})[v["state"]] = v["belongs_to"]
    assert views["AA"] == views["Town"] == {"AA": "AA", "BB": "BB", "CC": "AA"}
    assert (rows["Town"]["country"], rows["Town"]["holder"], rows["Town"]["claimants"]) == ("none", "AA", "AA BB")


def test_a_part_like_the_whole_is_no_place_of_its_own():
    side = lambda holder, claimants: {"holder": [holder], "claimants": [claimants]}
    facts = {"Whole": side("AA", "AA BB"), "Isle": side("AA", "BB"), "Shoal": side("AA", "AA BB CC"), "Zone": side("AA", "AA BB")}
    claimed = ("territory", "claimed by BB, and people live there")
    decided = {"Whole": claimed, "Isle": claimed, "Shoal": claimed, "Zone": ("territory", "a zone of its own, and people live there")}
    assert build_module().like_the_whole(facts, decided, {"Whole": "AA"}) == {"Isle": "Whole"}
    assert build_module().like_the_whole(facts, decided, {}) == {}


def test_measure(tmp_path):
    world(tmp_path)
    assert run(tmp_path, "measure").returncode == 0
    areas = {r["place"]: float(r["area_km2"]) for r in csv.DictReader((tmp_path / "areas.csv").open())}
    assert areas["Islet"] == pytest.approx(12364, rel=0.002)                                # one degree by one degree at the equator


@pytest.mark.parametrize("file,old,new,message", [
    ("base.csv", "b,B,BB,", "", "no row for feature 'b'"),
    ("names.csv", "Town,Town,AA", "Town,Strip,AA", "is there for"),
    ("names.csv", "Strip,Strip,none", "Strip,Strip,AA", "its country is none"),
    ("land.csv", "town,Town,Town", "town,Town,AA", "Town is a territory and has no land"),
    ("facts.csv", "Strip,act,BB 2029", "Strip,act,BB 2009", "Strip has land but is not a territory"),
])
def test_errors_are_named(tmp_path, file, old, new, message):
    world(tmp_path)
    text = (tmp_path / file).read_text()
    assert old in text
    (tmp_path / file).write_text(text.replace(old, new))
    r = run(tmp_path, "build", "--day", "2030-01-01")
    assert r.returncode == 1 and message in r.stderr, r.stderr
    assert not (tmp_path / "set").exists()


def build_module():
    import importlib.util
    spec = importlib.util.spec_from_file_location("build", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.mark.parametrize("holder,claimants,recognition,votes,expected", [
    ("Breakaway", ["AA", "Breakaway"], {("Breakaway", "CC"): "recognises"}, {}, ("Breakaway", "recognises")),
    ("Breakaway", ["AA", "Breakaway"], {("Breakaway", "CC"): "withdrew"}, {}, ("AA", "not recognised")),
    ("Breakaway", ["AA", "BB", "Breakaway"], {("Breakaway", "CC"): "no"}, {}, ("", "")),          # two others claim it
    ("AA", ["AA", "Breakaway"], {("Breakaway", "CC"): "no"}, {}, ("AA", "not recognised")),
    ("DD", ["AA", "DD"], {("DD", "CC"): "no"}, {}, ("", "")),                                    # DD has an entry of its own
    ("AA", ["AA", "DD"], {("DD", "CC"): "no"}, {}, ("", "")),
    ("AA", ["AA", "BB"], {}, {"CC": "BB"}, ("BB", "vote")),
])
def test_views(holder, claimants, recognition, votes, expected):
    assert build_module().view("CC", holder, claimants, "", recognition, votes, ["AA", "BB", "CC", "DD"]) == expected


def test_recognising_a_member_of_the_united_nations_says_nothing_about_its_borders():
    view, recognition = build_module().view, {("DD", "CC"): "recognises"}
    args = ["AA", "DD"], recognition, {"CC": "AA"}, ["AA", "CC", "DD"], {"AA", "CC", "DD"}
    assert view("CC", "DD", args[0], "", *args[1:]) == ("AA", "vote")
    assert view("CC", "DD", args[0], "DD", *args[1:]) == ("DD", "recognises")          # the whole entry is claimed


def test_leased_land_has_its_owner_s_country(tmp_path):
    world(tmp_path)
    edit = lambda file, *pairs: [(tmp_path / file).write_text((tmp_path / file).read_text().replace(a, b)) for a, b in pairs]
    edit("facts.csv", ("Strip,owner,-", "Strip,owner,BB"), ("Strip,claimants,AA BB", "Strip,claimants,BB"))
    edit("names.csv", ("Strip,Strip,none", "Strip,Strip,BB"))
    r = run(tmp_path, "build", "--day", "2030-01-01")
    assert r.returncode == 0, r.stderr
    rows = {x["territory"]: x for x in csv.DictReader((tmp_path / "set" / "territories.csv").open())}
    assert rows["Strip"]["country"] == "BB" and rows["Strip"]["holder"] == "AA" and rows["Strip"]["claimants"] == ""


def test_an_entry_whose_claim_is_not_kept_up_is_not_disputed(tmp_path):
    world(tmp_path)
    with (tmp_path / "land.csv").open("a", newline="") as f:
        csv.writer(f).writerow(["", "All of B", "BB", "", "", "entry", "", "", "", ""])
    with (tmp_path / "facts.csv").open("a", newline="") as f:
        csv.writer(f).writerows([["All of B", k, v, "", "", ""] for k, v in
                                 dict(civilians="yes", holder="BB", claimants="AA BB", line="yes", owner="-", zone="no").items()])
    r = run(tmp_path, "build", "--day", "2030-01-01")
    assert r.returncode == 0, r.stderr
    rows = {x["territory"]: x for x in csv.DictReader((tmp_path / "set" / "territories.csv").open())}
    assert rows["BB"]["country"] == "BB" and rows["BB"]["claimants"] == ""


def test_pieces_are_measured_one_by_one(tmp_path):
    world(tmp_path)
    two = {"type": "MultiPolygon", "coordinates": [box(30, 0, 31, 1)["coordinates"], box(32, 0, 32.5, 0.5)["coordinates"]]}
    (tmp_path / "outlines" / "islet.geojson").write_text(json.dumps({"type": "FeatureCollection", "features": [
        {"type": "Feature", "properties": {}, "geometry": two}]}))
    assert run(tmp_path, "measure").returncode == 0
    areas = {r["place"]: float(r["area_km2"]) for r in csv.DictReader((tmp_path / "areas.csv").open())}
    assert areas["Islet"] == pytest.approx(12364, rel=0.002)


def test_an_entry_of_which_only_slivers_are_left_is_no_territory(tmp_path):
    world(tmp_path)
    (tmp_path / "outlines" / "strip.geojson").write_text(json.dumps({"type": "FeatureCollection", "features": [
        {"type": "Feature", "properties": {}, "geometry": box(0.00000001, 0, 12, 10)}]}))
    r = run(tmp_path, "build", "--day", "2030-01-01")
    assert r.returncode == 0, r.stderr
    rows = {x["territory"] for x in csv.DictReader((tmp_path / "set" / "territories.csv").open())}
    assert rows == {"BB", "Strip", "Town"}
    assert {f["properties"]["territory"] for f in json.loads((tmp_path / "set" / "territories.geojson").read_text())["features"]} == rows


def test_measure_finds_overlaps_of_the_base_map(tmp_path):
    world(tmp_path)
    text = (tmp_path / "base.geojson").read_text()
    (tmp_path / "base.geojson").write_text(text.replace("[10, 0], [20, 0], [20, 10], [10, 10], [10, 0]", "[9, 0], [20, 0], [20, 10], [9, 10], [9, 0]"))
    r = run(tmp_path, "measure")
    assert r.returncode == 1 and "base map: AA and BB overlap" in r.stderr, r.stderr


def test_measure_lists_towns_and_islands_without_land(tmp_path):
    world(tmp_path)
    table(tmp_path / "points.csv", "name,lat,lon", ["Inland", "5", "5"], ["At the shore", "5", "-0.01"], ["Islet", "0.5", "30.5"], ["Lost island", "50", "50"])
    r = run(tmp_path, "measure")
    assert r.returncode == 0 and "1 of 4 points" in r.stdout, r.stdout + r.stderr
    assert [x["name"] for x in csv.DictReader((tmp_path / "no_land.csv").open())] == ["Lost island"]


@pytest.mark.parametrize("text", [
    '{"type": "FeatureCollection", "name": "x", "features": [\n%s ,\n%s\n]}', '{"features":[%s,%s],"type":"FeatureCollection"}'])
def test_features_are_read_one_by_one(tmp_path, text):
    one = [json.dumps({"type": "Feature", "properties": {"feature": n, "note": '"features": ['}, "geometry": box(0, 0, 1, 1)}) for n in "ab"]
    (tmp_path / "x.geojson").write_text(text % tuple(one))
    assert [p["feature"] for p, _ in build_module().features(tmp_path / "x.geojson")] == ["a", "b"]


def test_an_island_that_the_outlines_leave_is_named_with_its_place(tmp_path):
    world(tmp_path)
    (tmp_path / "outlines" / "strip.geojson").write_text(json.dumps({"type": "FeatureCollection", "features": [
        {"type": "Feature", "properties": {}, "geometry": box(1, 0, 12, 10)}]}))
    names = (tmp_path / "names.csv").read_text().splitlines()
    (tmp_path / "names.csv").write_text("\n".join(n for n in names if not n.startswith("AA,")) + "\n")
    r = run(tmp_path, "build", "--day", "2030-01-01")
    assert r.returncode == 1 and "names.csv has no row for AA, of which the outlines leave" in r.stderr
    assert ", 0.5000: name the entry" in r.stderr and "1 errors" in r.stderr


def test_a_large_empty_entry_must_be_measured_before_the_build(tmp_path):
    world(tmp_path)
    with (tmp_path / "land.csv").open("a", newline="") as f:
        csv.writer(f).writerow(["", "All of B", "BB", "", "", "entry", "", "", "", ""])
    with (tmp_path / "facts.csv").open("a", newline="") as f:
        csv.writer(f).writerows([["All of B", k, v, "", "", ""] for k, v in (
            ("civilians", "no"), ("holder", "BB"), ("claimants", "AA BB"), ("line", "yes"), ("owner", "-"), ("zone", "no"),
            ("act", "AA 2028"), ("act", "AA 2029"))])
    r = run(tmp_path, "build", "--day", "2030-01-01")
    assert "All of B is not measured" in r.stderr
    assert run(tmp_path, "measure").returncode == 0
    area = {x["place"]: float(x["area_km2"]) for x in csv.DictReader((tmp_path / "areas.csv").open())}["All of B"]
    assert area > 1_000_000
    with (tmp_path / "facts.csv").open("a", newline="") as f:
        csv.writer(f).writerow(["All of B", "area_km2", area, "", "", ""])
    assert "is not measured" not in run(tmp_path, "build", "--day", "2030-01-01").stderr


def put(d, name, geometry, row):
    (d / "outlines" / f"{name}.geojson").write_text(json.dumps({"type": "FeatureCollection", "features": [
        {"type": "Feature", "properties": {}, "geometry": geometry}]}))
    with (d / "land.csv").open("a", newline="") as f:
        csv.writer(f).writerow([name, *row, "s", "", "", "", ""])


def areas_of(d):
    from shapely.geometry import shape
    return {f["properties"]["territory"]: shape(f["geometry"]).area
            for f in json.loads((d / "set" / "territories.geojson").read_text())["features"]}


def test_a_finer_coast_replaces_the_coarse_island(tmp_path):
    world(tmp_path)
    base = json.loads((tmp_path / "base.geojson").read_text())
    base["features"].append({"type": "Feature", "properties": {"feature": "c"}, "geometry": box(40, 0, 41, 1)})
    (tmp_path / "base.geojson").write_text(json.dumps(base))
    with (tmp_path / "base.csv").open("a") as f:
        f.write("c,B island,BB,\n")
    put(tmp_path, "coast", box(40.2, 0, 41.2, 0.8), ["B island", "BB", "BB", "replaces"])
    r = run(tmp_path, "build", "--day", "2030-01-01")
    assert r.returncode == 0, r.stderr
    assert areas_of(tmp_path)["BB"] == pytest.approx(101.8)                                  # 0.8 for the island, not 0.96


def test_a_finer_coast_never_replaces_much_more_land_than_it_draws(tmp_path):
    world(tmp_path)
    put(tmp_path, "coast", box(19, 0, 21, 1), ["B cape", "BB", "BB", "replaces"])
    r = run(tmp_path, "build", "--day", "2030-01-01")
    assert r.returncode == 1 and "coast: it would replace" in r.stderr


def test_an_entry_missing_on_the_base_map_may_come_from_an_outline(tmp_path):
    world(tmp_path)
    with (tmp_path / "countries.csv").open("a") as f:
        f.write("CC,CCC,C\n")
    with (tmp_path / "names.csv").open("a") as f:
        f.write("CC,C,CC,,\n")
    assert "CC has no land" in run(tmp_path, "build", "--day", "2030-01-01").stderr
    put(tmp_path, "c", box(18, 0, 20, 1), ["C", "CC", "BB", "no"])
    r = run(tmp_path, "build", "--day", "2030-01-01")
    assert r.returncode == 0, r.stderr
    assert areas_of(tmp_path)["CC"] == pytest.approx(2)


@pytest.mark.parametrize("drawn", [False, True])
def test_a_place_that_no_source_draws_does_not_stop_the_build(tmp_path, drawn):
    world(tmp_path)
    with (tmp_path / "facts.csv").open("a") as f:
        for field, value in dict(civilians="no", holder="AA", claimants="AA BB", line="yes", owner="-", zone="no").items():
            f.write(f"Rock,{field},{value},,,\n")
        f.write("Rock,act,BB 2028,,,\nRock,act,BB 2029,,,\n")
    if drawn:
        put(tmp_path, "rock", box(1, 1, 1.1, 1.1), ["Rock", "AA", "AA", "no"])
    r = run(tmp_path, "build", "--day", "2030-01-01")
    assert "Rock is not measured" in r.stderr and r.returncode == int(drawn), r.stderr       # drawn, but its area not entered: an error
