#!/usr/bin/env python3
"""Cut the small sample package (schemas/political-territory-set/sample) out of the built release.

Real rows, only fewer: the territories in SEEDS, every territory their outlines are clipped to, and nothing derived from
GADM's shapes. Of the added land it keeps only whole islands that touch no GADM unit (basis country_code), whose shapes
are World Polygons' own. Run after build.py: python3 experiments/release-draft/sample.py
"""
from __future__ import annotations

import csv
import hashlib
import io
import json
import shutil
from pathlib import Path

import check_package

ROOT = Path(__file__).resolve().parent
RELEASE = ROOT / "release"
SAMPLE = check_package.SCHEMA.parent / "sample"
SEEDS = {
    "BE": "enclaves", "NL": "enclaves", "area/belize-guatemala-claim": "disputed, divided by a line",
    "area/crimea": "disputed, settled, active conflict", "UA": "parts of it are unsettled",
    "area/kafia-kingi": "unsettled, its holder has no point of view", "area/korean-dmz": "nobody holds it alone",
    "area/bir-tawil": "nobody claims it", "area/shaksgam": "a GADM unit that is no country", "area/west-bank": "several states run parts of it",
    "CO": "added land", "BD": "its copy in the neighbour is moved",
}
PIECES = 3                                                     # added pieces kept per territory


def read(name: str) -> tuple[list[str], list[dict]]:
    with (RELEASE / name).open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        rows = list(reader)
        return list(reader.fieldnames), rows


def write(name: str, columns: list[str], rows: list[dict]) -> None:
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=columns, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    (SAMPLE / name).parent.mkdir(parents=True, exist_ok=True)
    (SAMPLE / name).write_text(buffer.getvalue(), encoding="utf-8")


def main() -> None:
    columns, membership = read("membership.csv")
    # the squares near places (D106) tie a country to all its neighbours: they do not pull these in, and only those with
    # every donor in the sample are kept
    squares = [m for m in membership if m["unit"].startswith("near-places-")]
    own = [m for m in membership if m["source"] == "custom geometry" and m not in squares]
    keep = set(SEEDS)
    while True:                                                # every donor and receiver of a kept outline comes too
        more = {d for m in own if m["region_id"] in keep for d in [*m["clip_to"].split(), *filter(None, m["remnants_to"].split(">"))]}
        if more <= keep:
            break
        keep |= more

    membership = [m for m in membership if m not in squares or set(m["clip_to"].split()) <= keep]

    if SAMPLE.exists():
        shutil.rmtree(SAMPLE)
    SAMPLE.mkdir(parents=True)
    added_columns, added = read("added_land_D081.csv")
    pieces = []
    for rid in sorted(keep):
        mine = sorted((p for p in added if p["region_id"] == rid and p["basis"] == "country_code"), key=lambda p: -float(p["area_km2"]))
        pieces += [p for p in mine if float(p["area_km2"]) < 100][:PIECES]
    pieces.sort(key=lambda p: p["piece_id"])
    gaining, wanted = {p["region_id"] for p in pieces}, {p["piece_id"] for p in pieces}
    write("added_land_D081.csv", added_columns, pieces)
    with (RELEASE / "added_land_D081.geojson").open(encoding="utf-8") as src:
        lines = [next(src)]
        lines += [line.lstrip(",") for line in src if line.startswith(("{", ",{")) and line.split('"piece_id":"', 1)[1].split('"', 1)[0] in wanted]
    (SAMPLE / "added_land_D081.geojson").write_text(lines[0] + ",".join(lines[1:]) + "]}\n", encoding="utf-8")

    rows = [m for m in membership if m["region_id"] in keep and (m["source"] != "added land (D081)" or m["region_id"] in gaining)]
    write("membership.csv", columns, rows)
    files = {m["unit"] for m in rows if m["source"] == "custom geometry"}
    for f in sorted(files):
        for part in (Path("geometry") / f, Path("geometry") / "land" / f):
            if (RELEASE / part).exists():
                (SAMPLE / part).parent.mkdir(parents=True, exist_ok=True)
                (SAMPLE / part).write_bytes((RELEASE / part).read_bytes())
    counts = {}
    for name, test in {
        "regions.csv": lambda r: r["region_id"] in keep, "views.csv": lambda r: r["region_id"] in keep,
        "control.csv": lambda r: r["region_id"] in keep, "areas.csv": lambda r: r["region_id"] in keep,
        "geometry/sources.csv": lambda r: r["file"] in files,
        "cut_off_D073.csv": lambda r: {r["donor"], r["receiver"]} <= keep, "gaps.csv": lambda r: False,
        "overlaps_D078.csv": lambda r: {r["region_a"], r["region_b"]} <= keep,
    }.items():
        head, table = read(name)
        table = [r for r in table if test(r)]
        write(name, head, table)
        counts[name] = len(table)

    tree = json.loads((RELEASE / "political_territory_set.json").read_text(encoding="utf-8"))
    kept = [r for r in read("regions.csv")[1] if r["region_id"] in keep]
    items, names = {r["wikidata_id"] for r in kept} - {""}, {r["name"] for r in kept if not r["wikidata_id"]}

    def ours(node: dict) -> bool:
        return node["wikidataId"] in items if "wikidataId" in node else node["name"] in names
    children = []
    for node in tree["children"]:
        inner = [c for c in node.get("children", []) if ours(c)]
        if inner or ("children" not in node and ours(node)):
            children.append({**node, "children": inner} if inner else node)
    (SAMPLE / "political_territory_set.json").write_text(json.dumps({"name": tree["name"], "children": children}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

    manifest = json.loads((RELEASE / "manifest.json").read_text(encoding="utf-8"))
    shapes, table = SAMPLE / "added_land_D081.geojson", SAMPLE / "added_land_D081.csv"
    manifest |= {
        "release": "sample", "status": "draft",
        "added_land": manifest["added_land"] | {
            "bytes": shapes.stat().st_size, "sha256": hashlib.sha256(shapes.read_bytes()).hexdigest(),
            "table_sha256": hashlib.sha256(table.read_bytes()).hexdigest(), "pieces": len(pieces), "undecided_pieces": 0},
        "left_out": [], "inputs": {},
        "counts": {"regions": counts["regions.csv"], "countries_in_tree": len(children), "membership_rows": len(rows), "gaps": 0},
    }
    manifest["added_land"].pop("summary", None)
    (SAMPLE / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    if problems := check_package.check(SAMPLE, hashes=True):
        raise SystemExit("\n".join(problems[:30]))
    print(json.dumps(manifest["counts"]), sorted(keep))


if __name__ == "__main__":
    main()
