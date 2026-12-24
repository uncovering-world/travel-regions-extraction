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
          *fact("Town", rule="permit", in_force="yes", since="2001", unit="detached", people="yes"))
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
