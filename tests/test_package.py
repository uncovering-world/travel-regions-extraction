"""The package of the political territory set fits its schema, and the checker sees what a renamed or broken file does."""
import csv
import hashlib
import json
import shutil
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "experiments" / "release-draft"))
import check_package  # noqa: E402

SAMPLE = REPO / "schemas" / "political-territory-set" / "sample"


def test_the_sample_fits():
    assert check_package.check(SAMPLE, hashes=True) == []


@pytest.mark.skipif(not (REPO / "experiments/release-draft/release/added_land_D081.csv").exists(), reason="the added land is not in git")
def test_the_release_fits():
    assert check_package.check(REPO / "experiments" / "release-draft" / "release") == []


def test_the_sample_is_cut_from_the_release():
    """A sample left behind by a rebuild would let both sides test against rows nobody ships."""
    for name in ("regions.csv", "views.csv", "control.csv", "geometry/sources.csv"):
        rows = [{tuple(r.items()) for r in csv.DictReader((folder / name).open(encoding="utf-8", newline=""))}
                for folder in (SAMPLE, REPO / "experiments" / "release-draft" / "release")]
        assert rows[0] and rows[0] <= rows[1], name


def test_the_manifest_names_the_inputs_as_they_are():
    """An input changed after the build leaves a package that a build from a clean clone does not reproduce."""
    manifest = json.loads((REPO / "experiments/release-draft/release/manifest.json").read_text(encoding="utf-8"))
    assert manifest["inputs"]
    changed = [name for name, sha in manifest["inputs"].items() if hashlib.sha256((REPO / name).read_bytes()).hexdigest() != sha]
    assert changed == [], "build the package again: experiments/release-draft/make.py"


def replace(path, old, new):
    text = path.read_text(encoding="utf-8")
    assert old in text
    path.write_text(text.replace(old, new, 1), encoding="utf-8")


@pytest.mark.parametrize("name, old, new, said", [
    ("regions.csv", "controller", "holder", "columns are"),
    ("regions.csv", "zone of its own", "zone", "basis is 'zone'"),
    ("regions.csv", "area/crimea,", "area/krym,", "area/crimea"),
    ("views.csv", "area/crimea,UA,UA,party,,", "area/crimea,UA,UA,party,,https://example.org", "exactly when the state is not a party"),
    ("membership.csv", "belize-south-of-sibun.geojson", "belize.geojson", "geometry/"),
    ("control.csv", "whole,settled", "whole,unsettled", "state or extent"),
    ("manifest.json", '"format": "2', '"format": "9', "the schema is"),
    ("manifest.json", '"parties"', '"sides"', "no parties"),
])
def test_a_break_is_named(tmp_path, name, old, new, said):
    package = tmp_path / "package"
    shutil.copytree(SAMPLE, package)
    replace(package / name, old, new)
    assert any(said in p for p in check_package.check(package)), check_package.check(package)


def test_a_part_said_to_lie_elsewhere_than_its_outline_is_named(tmp_path):
    package = tmp_path / "package"
    shutil.copytree(SAMPLE, package)
    table = package / "control.csv"
    with table.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    with (package / "geometry" / "sources.csv").open(encoding="utf-8", newline="") as handle:
        outline = next(s for s in csv.DictReader(handle) if s["region"].startswith("area/"))
    wrong = next(r["region_id"] for r in rows if r["region_id"] != outline["region"])
    rows.append({**rows[0], "area_id": outline["file"].removesuffix(".geojson"), "region_id": wrong, "extent": "part"})
    with table.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    assert any("its outline is given to" in p for p in check_package.check(package))


def test_missing_and_unknown_files_are_named(tmp_path):
    package = tmp_path / "package"
    shutil.copytree(SAMPLE, package)
    (package / "views.csv").rename(package / "attributions.csv")
    said = check_package.check(package)
    assert "views.csv: the file is missing" in said
    assert any(p.startswith("attributions.csv: the schema does not describe") for p in said)


def test_the_large_file_may_be_absent(tmp_path):
    package = tmp_path / "package"
    shutil.copytree(SAMPLE, package)
    (package / "added_land_D081.geojson").unlink()
    assert check_package.check(package) == []


def test_the_descriptor_names_every_list_and_type():
    d = json.loads(check_package.SCHEMA.read_text(encoding="utf-8"))
    for r in d["resources"]:
        for f in r.get("schema", {}).get("fields", []):
            assert f["type"] in check_package.TYPES and f["description"], (r["name"], f["name"])
