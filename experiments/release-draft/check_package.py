#!/usr/bin/env python3
"""Check a package of the political territory set against its schema (schemas/political-territory-set/datapackage.json).

Standard library only, so that a consumer can run it as it is. It reads the tables' columns, types, allowed values, keys
and references from the descriptor, then the rules a descriptor cannot say (listed in the README beside it).

Run: python3 experiments/release-draft/check_package.py [package folder]   (default: the release folder next to it)
"""
from __future__ import annotations

import csv
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SCHEMA = ROOT.parents[1] / "schemas" / "political-territory-set" / "datapackage.json"
TYPES = {"string": None, "integer": re.compile(r"-?\d+$"), "year": re.compile(r"\d{4}$"),
         "number": re.compile(r"-?\d+(\.\d+)?([eE][-+]?\d+)?$")}
SHOWN = 5                                                      # problems printed per file and kind


def check_table(path: Path, resource: dict) -> tuple[list[dict], list[str]]:
    schema, problems, counts = resource["schema"], [], {}
    fields = {f["name"]: f for f in schema["fields"]}

    def problem(kind: str, line: int, text: str) -> None:
        counts[kind] = counts.get(kind, 0) + 1
        if counts[kind] <= SHOWN:
            problems.append(f"{resource['path']}:{line}: {text}")

    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != list(fields):
            return [], [f"{resource['path']}: columns are {reader.fieldnames}, the schema says {list(fields)}"]
        rows = list(reader)
    for name, f in fields.items():
        c = f.get("constraints", {})
        kind, pattern = TYPES[f["type"]], re.compile(c["pattern"]) if "pattern" in c else None
        allowed, listed = set(c.get("enum", ())), f.get("x-list")
        item = re.compile(listed["pattern"]) if listed else None
        seen = set()
        for line, row in enumerate(rows, 2):
            v = row[name]
            if v is None or row.get(None):
                problem("shape", line, "a wrong number of cells")
            elif v == "":
                if c.get("required"):
                    problem(name + " empty", line, f"{name} is empty")
            elif kind and not kind.match(v):
                problem(name + " type", line, f"{name} is {v!r}, not {f['type']}")
            elif allowed and v not in allowed:
                problem(name + " value", line, f"{name} is {v!r}, not one of {sorted(allowed)}")
            elif pattern and not pattern.search(v):
                problem(name + " pattern", line, f"{name} is {v!r}, which does not match {c['pattern']}")
            elif item and not all(item.search(x) for x in v.split(listed["separator"])):
                problem(name + " list", line, f"{name} is {v!r}: an item does not match {listed['pattern']}")
            elif "minimum" in c and float(v) < c["minimum"] or "maximum" in c and float(v) > c["maximum"]:
                problem(name + " range", line, f"{name} is {v}, out of range")
            if c.get("unique"):
                if v in seen:
                    problem(name + " unique", line, f"{name} {v!r} is repeated")
                seen.add(v)
    if key := schema.get("primaryKey"):
        key, seen = [key] if isinstance(key, str) else key, set()
        for line, row in enumerate(rows, 2):
            k = tuple(row[x] for x in key)
            if k in seen:
                problem("key", line, f"the key {k} is repeated")
            seen.add(k)
    problems += [f"{resource['path']}: {n - SHOWN} more: {kind}" for kind, n in counts.items() if n > SHOWN]
    return rows, problems


def check(package: Path, hashes: bool = False, building: bool = False) -> list[str]:
    """Problems of the package, in words; an empty list when it fits. hashes: also compare the large file's sha256.
    building: the check inside build.py, which runs before areas.py measures the new package."""
    descriptor = json.loads(SCHEMA.read_text(encoding="utf-8"))
    problems, tables, described = [], {}, set()
    later = {"areas"} if building else set()
    for r in descriptor["resources"]:
        for pattern in r["path"] if isinstance(r["path"], list) else [r["path"]]:
            found = sorted(package.glob(pattern))
            described |= {f.relative_to(package).as_posix() for f in found}
            if r["name"] in later:
                continue
            if not found:
                if r["x-role"] == "data" and not r.get("x-optional") and "*" not in pattern:
                    problems.append(f"{pattern}: the file is missing")
            elif "schema" in r:
                tables[r["name"]], new = check_table(found[0], r)
                problems += new
    extra = {f.relative_to(package).as_posix() for f in package.rglob("*") if f.is_file()} - described
    problems += [f"{f}: the schema does not describe this file" for f in sorted(extra)]
    if problems:
        return problems                                        # the rest reads the tables and needs them whole

    def values(resource: str, field: str) -> set[str]:
        return {row[field] for row in tables[resource]}

    for r in descriptor["resources"]:
        for fk in r.get("schema", {}).get("foreignKeys", []) if r["name"] in tables else []:
            ref = fk["reference"]
            lost = values(r["name"], fk["fields"]) - values(ref["resource"], ref["fields"]) - {""}
            problems += [f"{r['path']}: {fk['fields']} {v!r} is not in {ref['resource']}.{ref['fields']}" for v in sorted(lost)[:SHOWN]]

    manifest = json.loads((package / "manifest.json").read_text(encoding="utf-8"))
    keys = next(r for r in descriptor["resources"] if r["name"] == "manifest")["x-required-keys"]
    problems += [f"manifest.json: no {k}" for k in keys if k not in manifest]
    if problems:
        return problems
    if manifest["format"] != descriptor["version"]:
        problems.append(f"manifest.json: format {manifest['format']}, the schema is {descriptor['version']}")
    if manifest["status"] not in ("draft", "release"):
        problems.append(f"manifest.json: status {manifest['status']!r}")

    regions = {r["region_id"]: r for r in tables["regions"]}
    parties, views = set(manifest["parties"]), {(v["region_id"], v["view"]): v for v in tables["views"]}
    for rid, r in regions.items():
        def wrong(text: str) -> None:
            problems.append(f"regions.csv: {rid}: {text}")
        if (r["country"] == "none") != (r["country_code"] == "") or (r["country"] == "none") != (r["no_country_basis"] != ""):
            wrong("country, country_code and no_country_basis disagree")
        if r["claimants"] and r["country"] != "none":
            wrong("disputed, yet it has a country")
        if r["controller"] and not r["claimants"]:
            wrong("a controller without claimants")
        if bool(r["lessee"]) != bool(r["lease_until"]):
            wrong("lessee and lease_until go together")
        for p in filter(None, [r["controller"], *r["claimants"].split()]):
            if p not in parties and p != rid:
                wrong(f"{p} is not among the manifest's parties")
        for p in r["claimants"].split():
            if (rid, p) not in views:
                wrong(f"no row in views.csv for the claimant {p}")
    if "areas" in tables and values("areas", "region_id") != set(regions):
        problems.append("areas.csv: not the territories of regions.csv; run areas.py")

    def leaves(node: dict) -> list[dict]:
        return [x for c in node["children"] for x in leaves(c)] if "children" in node else [node]
    tree = leaves(json.loads((package / "political_territory_set.json").read_text(encoding="utf-8")))
    if len(tree) != len(regions):
        problems.append(f"political_territory_set.json: {len(tree)} leaves for {len(regions)} territories")
    if odd := {n.get("wikidataId", "") for n in tree} ^ {r["wikidata_id"] for r in regions.values()}:
        problems.append(f"political_territory_set.json: Wikidata items differ from regions.csv: {sorted(odd)[:SHOWN]}")
    for (rid, view), v in views.items():
        if not regions[rid]["claimants"]:
            problems.append(f"views.csv: {rid} is not disputed")
        if (v["basis"] == "party") != (v["source_url"] == ""):
            problems.append(f"views.csv: {rid}, {view}: a source is given exactly when the state is not a party")
    for c in tables["control"]:
        if (c["state"] == "settled") != (c["settled_in"] != "") or (c["extent"] == "whole") != (c["region_id"] == "area/" + c["area_id"]):
            problems.append(f"control.csv: {c['area_id']}: state or extent disagrees with the other columns")

    files = {f.name for f in (package / "geometry").glob("*.geojson")}
    own = [m for m in tables["membership"] if m["source"] == "custom geometry"]
    sources = {s["file"]: s["region"] for s in tables["geometry_sources"]}
    for c in tables["control"]:
        if c["extent"] == "part" and (region := sources.get(c["area_id"] + ".geojson", c["region_id"])) != c["region_id"]:
            problems.append(f"control.csv: {c['area_id']} is said to lie in {c['region_id']}, its outline is given to {region}")
    if {m["unit"] for m in own} != files or set(sources) != files:
        problems.append("geometry/: the files, geometry/sources.csv and the custom geometry rows of membership.csv differ: "
                        + ", ".join(sorted((files ^ set(sources)) | (files ^ {m["unit"] for m in own}))))
    if land := {f.name for f in (package / "geometry" / "land").glob("*.geojson")} - files:
        problems.append(f"geometry/land/: no outline for {sorted(land)}")
    precedence = {"custom geometry": "1", "GADM 4.1": "2", "added land (D081)": "3"}
    gid = re.compile(r"^[A-Z0-9]{3}(\d+)?(\.\d+|\.[A-Z]{3})*(_\d+)?$")
    for m in tables["membership"]:
        if m["precedence"] != precedence[m["source"]]:
            problems.append(f"membership.csv: {m['region_id']}, {m['unit']}: precedence {m['precedence']}")
        if m["source"] == "GADM 4.1" and not gid.match(m["unit"]):
            problems.append(f"membership.csv: {m['region_id']}: {m['unit']!r} is no GADM identifier")
        if (m["clip_to"] or m["remnants_to"]) and m["source"] != "custom geometry":
            problems.append(f"membership.csv: {m['region_id']}, {m['unit']}: only a custom geometry is clipped")
        for d in [*m["clip_to"].split(), *filter(None, m["remnants_to"].split(">"))]:
            if d not in regions:
                problems.append(f"membership.csv: {m['region_id']}: {d} is no territory")
        if sources.get(m["unit"], m["region_id"]) != m["region_id"]:
            problems.append(f"geometry/sources.csv: {m['unit']} belongs to {sources[m['unit']]}, membership.csv says {m['region_id']}")
    if bare := sorted(set(regions) - {m["region_id"] for m in tables["membership"] if m["role"] == "include"}):
        problems.append(f"membership.csv: no land for {bare}")
    shape_kinds = {"Polygon", "MultiPolygon", "LineString"}
    for f in sorted((package / "geometry").glob("*.geojson")):
        features = json.loads(f.read_text(encoding="utf-8"))["features"]
        if len(features) != 1 or features[0]["geometry"]["type"] not in shape_kinds:
            problems.append(f"geometry/{f.name}: expected one feature, an area or a line")
        elif features[0]["geometry"]["type"] == "LineString" and len(features[0]["properties"].get("holder_point", {}).get("lonlat", [])) != 2:
            problems.append(f"geometry/{f.name}: a line without holder_point.lonlat")

    pieces = tables["added_land"]
    if undecided := {p["piece_id"] for p in pieces if (p["basis"] == "undecided") != (p["region_id"] == "")}:
        problems.append(f"added_land_D081.csv: a territory is missing exactly for undecided pieces: {sorted(undecided)[:SHOWN]}")
    if {p["region_id"] for p in pieces} - {""} != {m["region_id"] for m in tables["membership"] if m["source"] == "added land (D081)"}:
        problems.append("membership.csv: the added land rows do not match the pieces' territories")
    stated, shapes = manifest["added_land"], package / "added_land_D081.geojson"
    if stated["pieces"] != len(pieces):
        problems.append("manifest.json: added_land.pieces differs from the table")
    if hashlib.sha256((package / "added_land_D081.csv").read_bytes()).hexdigest() != stated["table_sha256"]:
        problems.append("manifest.json: added_land.table_sha256 differs from the table")
    if shapes.exists() and (shapes.stat().st_size != stated["bytes"] or
                            hashes and hashlib.sha256(shapes.read_bytes()).hexdigest() != stated["sha256"]):
        problems.append("added_land_D081.geojson is not the file the manifest names")
    real = {"regions": len(regions), "membership_rows": len(tables["membership"]), "gaps": len(tables["gaps"])}
    problems += [f"manifest.json: counts.{k} is {manifest['counts'][k]}, the files have {n}" for k, n in real.items() if manifest["counts"][k] != n]
    return problems


def main() -> None:
    package = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "release"
    problems = check(package, hashes=True)
    print("\n".join(problems) if problems else f"{package}: fits the schema")
    raise SystemExit(bool(problems))


if __name__ == "__main__":
    main()
