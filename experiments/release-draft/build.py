#!/usr/bin/env python3
"""Build a draft release package (R059) from the Stage 1 list, the GADM binding and the custom geometries.

Not a release: the inputs are experiment outputs and several tables in inputs/ are reviewed by hand.
Writes release/ next to this file: political_territory_set.json (TYR's import tree), regions.csv, membership.csv, geometry/,
manifest.json, and gaps.csv for what could not be filled.

Membership semantics: a region is the union of its `include` rows minus its `exclude` rows; rows of a custom
geometry (Natural Earth feature or a file in data/custom-geometries) take precedence over GADM units, i.e. land in
a custom geometry belongs to the region the geometry is assigned to, whatever GADM unit it lies in.

Run from the repository root, usually by make.py, which runs every step of a release in order:
    python3 experiments/release-draft/build.py [--first-pass]
--first-pass writes the tables, geometry/ and a manifest with only the parties: the added land, the map and the checks need them
before the package can be finished.
"""
from __future__ import annotations

import csv
import hashlib
import io
import json
import re
import shutil
import sys
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[1]
OUT = ROOT / "release"
GADM = "GADM 4.1"
GADM_GPKG = Path(os.environ.get("GADM_GPKG", REPO.parent / "track-your-regions" / "deployment" / "gadm_410.gpkg"))


def file_sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1 << 22), b""):
            h.update(block)
    return h.hexdigest()
NE = "Natural Earth 5.1.2 disputed areas"
CUSTOM = "custom geometry"
ADDED = "added land (D081)"
ADDED_FILE = "added_land_D081.geojson"
INPUTS = [
    "experiments/stage1-list/outputs/regions.csv",
    "experiments/stage1-list/outputs/control.csv",
    "experiments/gadm-binding/outputs/bindings.csv",
    "experiments/outline-sources/outputs/items.csv",
    "data/entry-rules/census.csv",
    "experiments/release-draft/inputs/attribution.csv",
    "experiments/release-draft/inputs/leases.csv",
    "experiments/release-draft/inputs/binding_overrides.csv",
    "experiments/release-draft/inputs/gadm_leftovers.csv",
    "experiments/release-draft/inputs/cut_off_hand.csv",
    "data/state-positions/recognition.csv",
    "data/state-positions/votes.csv",
    "data/state-positions/positions.csv",
    "data/custom-geometries/sources.csv",
    "experiments/stage1-list/inputs/claims.csv",
    "experiments/stage1-list/inputs/parts.csv",
    "data/custom-geometries/sources.json",
    "experiments/expedition-regions/outputs/summary.json",
    "data/names/common_names.csv",
    "data/names/lists.py",
    "docs/spec.md",
]


sys.path[:0] = [str(ROOT), str(REPO / "data" / "names")]
import check_package  # noqa: E402
import lists  # noqa: E402
import own_outlines  # noqa: E402
import positions  # noqa: E402

FORMAT = "1.0.0"


def read(rel: str) -> list[dict]:
    with (REPO / rel).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def write_csv(path: Path, rows: list[dict], columns: list[str]) -> None:
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=columns, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    path.write_text(buffer.getvalue(), encoding="utf-8")


def landless(membership: list[dict]) -> set[str]:
    """Regions none of whose GADM rows is left after their exclusions, and that have no own geometry (reads GADM)."""
    import sqlite3
    gpkg = Path(os.environ.get("GADM_GPKG", REPO.parent / "track-your-regions" / "deployment" / "gadm_410.gpkg"))
    inc, exc, own = {}, {}, set()
    for m in membership:
        if m["source"] == CUSTOM:
            own.add(m["region_id"])
        elif m["source"] == GADM:
            (inc if m["role"] == "include" else exc).setdefault(m["region_id"], set()).add(m["unit"])
    db = sqlite3.connect(f"file:{gpkg}?mode=ro", uri=True)
    empty = set()
    for rid, units in inc.items():
        if rid in own or not exc.get(rid):
            continue
        left = 0
        for unit in units:
            level = unit.count(".")                       # GID_0 for "SHN", GID_1 for "SHN.1_1", ...
            for gids in db.execute(f"select GID_0, GID_1, GID_2, GID_3, GID_4, GID_5 from gadm_410 where GID_{level} = ?", (unit,)):
                if not any(g in exc[rid] for g in gids if g):
                    left += 1
                    break
            if left:
                break
        if not left:
            empty.add(rid)
    return empty



def cldr_name(cldr, code):
    """CLDR's plain name; where it carries a qualifier ("SAR", " - ", or a second name in brackets at the end), its
    short form, else its variant (D077, D080)."""
    plain = cldr[code]
    if "SAR" in plain or " - " in plain or re.search(r" \([^)]*\)$", plain):
        return cldr.get(code + "-alt-short") or cldr.get(code + "-alt-variant") or plain
    return plain


def rule_of(basis: str) -> str:
    """The rule of docs/spec.md that makes a region, from the list's basis (R057: a boundary states its rule)."""
    for start, rule in (("ISO 3166-1 entry", "R045"), ("registry", "R045"), ("residents; points of view differ (line dispute)", "R050"),
                        ("residents; no single holder", "R052"), ("residents", "R051"), ("large uninhabited claim", "R069"),
                        ("leased area", "R053"), ("unclaimed land", "R058"), ("entry rule", "R056")):
        if basis.startswith(start):
            return rule
    raise SystemExit(f"no rule for the basis {basis!r}")


def no_country_basis(rid, country, attribution):
    """Why a region has no country (TYR request 20): land nobody claims (R058), a zone with no single holder (R052),
    or several holders (Q016; R048 as amended by D055). Blank where the region has a country."""
    if country != "none":
        return ""
    basis = attribution.get(rid, {}).get("basis", "")
    for key, value in (("R058", "unclaimed"), ("R052", "own_regime"), ("several holders", "several_holders")):
        if key in basis:
            return value
    raise SystemExit(f"{rid}: no country and no stated reason in inputs/attribution.csv")

def main() -> None:
    regions = read("experiments/stage1-list/outputs/regions.csv")
    bindings = {r["region"]: r for r in read("experiments/gadm-binding/outputs/bindings.csv")}
    # finer bindings where a GADM unit holds land that belongs to another region (inputs/binding_overrides.csv, with
    # evidence): the units left out fall back to the country that includes their GADM ancestor
    for r in read("experiments/release-draft/inputs/binding_overrides.csv"):
        bindings[r["region"]] = {**bindings[r["region"]], "gadm_units": r["gadm_units"], "level": r["level"]}
    items = {r["region"]: r["item"] for r in read("experiments/outline-sources/outputs/items.csv")}
    census = {r["id"]: r for r in read("data/entry-rules/census.csv")}
    attribution = {r["region"]: r for r in read("experiments/release-draft/inputs/attribution.csv")}
    # a leased region's lessee and the lease's end (D047, D057; TYR request 11): from the register, see inputs/leases.csv
    leases = {r["region_id"]: r for r in read("experiments/release-draft/inputs/leases.csv")}
    claims = {r["area_id"]: r for r in read("experiments/stage1-list/inputs/claims.csv")}
    for p in read("experiments/stage1-list/inputs/parts.csv"):       # land held in parts: each part has its own holder
        claims[p["area_id"]] = {**claims[p["part_of"]], "area_id": p["area_id"], "holder": p["holder"], "claimants": p["claimants"]}

    def single(holder: str) -> bool:
        return holder not in ("", "none", "unclear") and not holder.startswith("split")
    iso_names = {c["alpha_2"]: c.get("common_name", c["name"]) for c in
                 lists.iso()}
    ids = {r["id"] for r in regions}
    gaps = []

    # regions and their country under the canon's attribution
    table = []
    for r in regions:
        rid = r["id"]
        if r["basis"].startswith("ISO"):
            country, code = iso_names.get(rid, rid), rid
        elif rid in attribution:
            code = attribution[rid]["code"]
            country = iso_names.get(code, attribution[rid]["country"])
        elif rid.startswith("rule/"):
            code = census[rid[5:]]["iso_code"]
            country = iso_names.get(code, code)
        elif claims.get(rid[5:], {}).get("holder") == "none":
            country, code = "none", ""                         # no single holder (R048 as amended by D055)
        elif single(claims.get(rid[5:], {}).get("holder", "")):
            # a region made by a claim goes with its holder (R050, R051); an area whose control is not yet accepted
            # goes with the party it was taken from, its last settled holder (R049)
            c = claims[rid[5:]]
            taken_from = [x for x in c["claimants"].split() if x not in c["renounced"].split()]
            code = taken_from[0] if r["country"].startswith("unsettled") and len(taken_from) == 1 else c["holder"]
            country = iso_names.get(code, code)
            if code.startswith("area/"):
                code, country = "", attribution.get(code, {}).get("country", code)
        else:
            country, code = "", ""
            gaps.append({"item": rid, "missing": "country attribution"})
        table.append({"region_id": rid, "name": r["name"], "wikidata_id": items.get(rid, ""),
                      "basis": r["basis"].split(":")[0].split(";")[0], "rule": rule_of(r["basis"]), "country": country, "country_code": code,
                      "no_country_basis": no_country_basis(rid, country, attribution),
                      "lessee": leases[rid]["lessee"] if r["basis"].startswith("leased") else "",
                      "lease_until": leases.get(rid, {}).get("lease_until", ""),
                      "evidence": r["evidence"], "open": r["open"]})

    # the country of each region under each party's point of view (R045 as amended by D064-D069): a party counts the
    # areas it claims and the areas it holds as its own; everywhere else its view is the canon's attribution.
    # Natural Earth's views are only a lead (D065), checked in experiments/stage1-list/outputs/natural_earth_lead.csv.
    # explicit conventions (Q011): regions where claims stay an overlay and no point of view attributes the region
    # to a claimant. D040: Antarctica is one cell; the national claims there create no region and change no view.
    CLAIMS_AS_OVERLAY = {"AQ": "D040"}
    links = {r["area_id"]: r for r in read("experiments/stage1-list/inputs/links.csv")}
    kinds = {r["area_id"]: r["kind"] for r in read("data/disputed-areas/registry.csv")}
    kinds |= {p["area_id"]: kinds[p["part_of"]] for p in read("experiments/stage1-list/inputs/parts.csv")}
    # D090: a holder that says it does not claim the land is no party to it; its view is its own statement (positions.csv)
    disclaimed = {r["area_id"] for r in read("experiments/stage1-list/inputs/holder_does_not_claim.csv")}
    overlay_parties: set[str] = set()
    own: dict[str, dict[str, str]] = {}                      # region id -> {party: party} where the party counts it its own
    for area_id, c in claims.items():
        link = links.get(area_id, {})
        if link.get("iso") and link.get("basis", "").startswith("own ISO entry"):
            rid = link["iso"]                                 # a claim to a whole ISO entry
        elif link.get("part_of", "").startswith("rule/"):
            rid = link["part_of"]                             # a claim to the whole of a region made for another reason
        else:
            rid = "area/" + area_id
        if rid not in ids:
            continue
        renounced = set(c["renounced"].split())
        parties = set(c["claimants"].split()) - renounced
        if rid in CLAIMS_AS_OVERLAY:
            overlay_parties |= parties                    # their views still exist; this claim changes none of them
            continue
        holder = c["holder"]
        if single(holder) and kinds.get(area_id) != "lease_or_base" and not rid.isupper() and area_id not in disclaimed:
            parties.add(holder)
        elif single(holder) and area_id in disclaimed:
            overlay_parties.add(holder)                   # it runs the land and has a view, though the land is not its own there
        for party in parties:
            own.setdefault(rid, {})[party] = party
        if rid.isupper() and parties and single(holder):
            own[rid].setdefault(holder, rid)              # an ISO entry's holder counts it as that entry (GB: FK)
    parties = sorted({p for v in own.values() for p in v} | overlay_parties)
    view_name = {p: p.split("/", 1)[1] if "/" in p else p for p in parties}
    own.get("EH", {}).setdefault("EH", "EH")              # an entry's own government, where it has a view
    third = positions.Positions(REPO, view_name)
    tree_country: dict[str, str] = {}                        # where a disputed region stands in political_territory_set.json
    views = []                                               # every known view of a disputed region, one row each
    for r in table:
        rid = r["region_id"]
        slug = rid.split("/", 1)[1] if rid.startswith("area/") else ""
        canon = r["country_code"] or ("none" if r["country"] == "none" else slug if "area/" + slug in parties else
                                     next((view_name[p] for p in parties if p.startswith("area/") and
                                           attribution.get(p, {}).get("country") == r["country"]), ""))
        # a claim to a whole ISO entry is a claim to its parts: a region by an entry rule that nobody claims by itself
        whole = canon if r["basis"] == "entry rule" and rid not in own and canon in own and canon in ids else rid
        sides = own.get(whole, {})
        if attribution.get(rid, {}).get("basis", "").endswith("(R058)"):
            sides = {}                                    # land nobody claims: who administers it does not count it its own
        party = claims.get(slug, {}).get("holder", "")
        if single(party) and party == canon and slug not in disclaimed:
            sides.setdefault(party, party)                # the holder of a sovereign base counts it its own
        disputed = any((view_name.get(v, v)) != canon for v in sides.values())
        holder = claims.get(slug, {}).get("holder", "") if slug else canon
        for viewer in sorted(third.viewers | set(parties)):
            if not disputed:
                country = canon
            elif viewer in sides:
                country = view_name.get(sides[viewer], sides[viewer])
                views.append({"region_id": rid, "view": view_name.get(viewer, viewer), "country": country,
                              "basis": "party", "evidence": "", "source_url": ""})
            else:
                country, basis, evidence, source = third.view(whole, viewer, sides, holder)
                if country != "unknown":
                    views.append({"region_id": rid, "view": view_name.get(viewer, viewer), "country": country,
                                  "basis": basis, "evidence": evidence, "source_url": source})
        # R067 (D086): a region whose views differ has no country of the canon's own; who controls it is a fact
        r["controller"] = canon if disputed and canon != "none" else ""
        r["claimants"] = " ".join(sorted(view_name.get(p, p) for p, v in sides.items() if view_name.get(v, v) != canon)) if disputed else ""
        if disputed:
            tree_country[rid] = r["country"]
            r["no_country_basis"] = r["no_country_basis"] or "disputed"
            r["country"], r["country_code"] = "none", ""

    # membership: GADM units, ISO regions as GADM countries minus units bound elsewhere, custom geometries
    membership = []
    bound_elsewhere: dict[str, list[tuple[str, str]]] = {}
    for rid, b in bindings.items():
        if rid not in ids:
            continue
        for unit in b["gadm_units"].split():
            membership.append({"region_id": rid, "source": GADM, "unit": unit, "role": "include", "precedence": 2})
            if b["level"] != "GID_0" or not b["basis"].startswith("ISO"):
                bound_elsewhere.setdefault(unit.split(".")[0], []).append((unit, rid))
        if not b["gadm_units"]:
            pass
    # a unit bound to another region is cut out of every region that includes one of its GADM ancestors
    def ancestor(outer: str, inner: str) -> bool:
        stem = outer.rsplit("_", 1)[0] if "_" in outer else outer
        return inner != outer and inner.startswith(stem + ".")
    included = [m for m in membership if m["role"] == "include"]
    for row in included:
        for units in bound_elsewhere.values():
            for unit, other in units:
                if other != row["region_id"] and ancestor(row["unit"], unit):
                    membership.append({"region_id": row["region_id"], "source": GADM, "unit": unit, "role": "exclude",
                                       "precedence": 2})
    for r in read("experiments/release-draft/inputs/gadm_leftovers.csv"):
        if r["region"]:
            membership.append({"region_id": r["region"], "source": GADM, "unit": r["gid_0"], "role": "include",
                               "precedence": 2})
    # the canon's own geometries (D059, D062): files in data/custom-geometries, clipped by the consumer to the
    # substrate units of their donor regions
    published = read("data/custom-geometries/sources.csv")
    outlines = own_outlines.resolve(published, ids, attribution, census)
    for r in outlines:
        membership.append({"region_id": r["region"], "source": CUSTOM, "unit": r["file"], "role": "include",
                           "precedence": 1, "clip_to": r["donors"].replace(";", " "), "remnants_to": r.get("remnants_to", "")})
    # land World Polygons 11.4 draws and no GADM unit or own land file covers (D081, R064, D083), built by
    # added_land_D081.py: one include row per region that gains pieces; a piece with no region yet is a gap
    added_csv = OUT / "added_land_D081.csv"
    added_pieces = list(csv.DictReader(added_csv.open(encoding="utf-8"))) if added_csv.exists() else []
    if not added_pieces:
        gaps.append({"item": ADDED_FILE, "missing": "added land not built (run added_land_D081.py)"})
    for rid in sorted({p["region_id"] for p in added_pieces if p["region_id"]}):
        membership.append({"region_id": rid, "source": ADDED, "unit": ADDED_FILE, "role": "include",
                           "precedence": 3})
    gaps += [{"item": p["piece_id"], "missing": "region: added land with no region yet (D081, R064)"}
             for p in added_pieces if p["basis"] == "undecided"]
    # a region whose GADM units are all taken by other regions and that has no own geometry has no land: an ISO entry
    # divided entirely into entry-rule regions stays a country node in the tree, not a region of its own
    empty = landless(membership)
    if empty:
        membership = [m for m in membership if m["region_id"] not in empty]
        table = [r for r in table if r["region_id"] not in empty]
        ids -= empty
    with_geometry = {m["region_id"] for m in membership if m["role"] == "include"}
    for r in table:
        if r["region_id"] not in with_geometry:
            gaps.append({"item": r["region_id"], "missing": "geometry: no GADM unit and no custom geometry"})
    unknown = sorted({m["region_id"] for m in membership} - ids)
    gaps += [{"item": u, "missing": "membership row for a region not in the list"} for u in unknown]
    membership.sort(key=lambda m: (m["region_id"], m["precedence"], m["source"], m["role"], m["unit"]))

    # TYR import tree: World -> country -> regions (a country with one region is a leaf)
    by_country: dict[str, list[dict]] = {}
    for r in table:
        # the tree needs a place for every region: a disputed one stands under its controller, which says nothing
        # about whose it is (R067)
        by_country.setdefault(tree_country.get(r["region_id"], r["country"]) or "No country", []).append(r)
    children = []
    for country in sorted(by_country, key=lambda c: (c == "No country", c)):
        regs = sorted(by_country[country], key=lambda r: ((r["controller"] or r["country_code"]) != r["region_id"], r["name"]))
        nodes = [{"name": r["name"] if r["region_id"] != (r["controller"] or r["country_code"]) else country,
                  **({"wikidataId": r["wikidata_id"]} if r["wikidata_id"] else {})} for r in regs]
        if len(nodes) == 1 and country != "No country":
            children.append(nodes[0])
        else:
            children.append({"name": "No country" if country in ("none", "No country") else country, "children": nodes})
    tree = {"name": "World", "children": children}

    OUT.mkdir(exist_ok=True)
    # geometry/ is rebuilt from scratch, so a file dropped from data/custom-geometries leaves the release too
    if (OUT / "geometry").exists():
        shutil.rmtree(OUT / "geometry")
    (OUT / "geometry").mkdir()
    # who drew each file and on whose behalf (publisher, whose_line, region, donors, licence): the per-place table
    # with a place that is no territory replaced by the country it lies in (own_outlines.py)
    write_csv(OUT / "geometry" / "sources.csv", outlines, list(published[0]))
    before = {r["file"]: r for r in published}
    for r in outlines:
        content = (REPO / "data" / "custom-geometries" / r["file"]).read_bytes()
        if r is not before[r["file"]]:
            doc = json.loads(content)
            doc["features"][0]["properties"].update(region=r["region"], donors=r["donors"])
            content = (json.dumps(doc, ensure_ascii=False, separators=(",", ":")) + "\n").encode()
        (OUT / "geometry" / r["file"]).write_bytes(content)
    # each outline's land (D074 (4)): the only part a consumer adds where no GADM unit lies
    (OUT / "geometry" / "land").mkdir(exist_ok=True)
    for f in sorted((REPO / "data" / "custom-geometries" / "land").glob("*.geojson")):
        if f.name not in {r["file"] for r in outlines}:
            continue
        (OUT / "geometry" / "land" / f.name).write_bytes(f.read_bytes())
    (OUT / "political_territory_set.json").write_text(json.dumps(tree, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    # the common name of every region (R062, D076): CLDR for coded regions, else a listed Wikipedia title, else the
    # register name
    cldr = lists.cldr()
    listed = {r["region_id"]: r["common_name"] for r in read("data/names/common_names.csv")}
    for r in table:
        rid = r["region_id"]
        # a coded region is listed only where what is left of it is exactly one place with a name of its own (R062)
        r["common_name"] = listed.get(rid) or (cldr_name(cldr, rid) if "/" not in rid else r["name"])
    # the access mark of every region (R061, D075): from the expedition-regions experiment where tested; every other
    # region is ordinary with unverified evidence. Never blank.
    tested = json.loads((REPO / "experiments" / "expedition-regions" / "outputs" / "summary.json").read_text())["regions"]
    for r in table:
        v = tested.get(r["region_id"], {}).get("verdict", "")
        mark = "closed" if v == "closed" else "expedition" if v.startswith("expedition") else "ordinary"
        r["access"] = mark
        r["access_evidence"] = (f"{v}; experiments/expedition-regions" if v and not v.startswith("undecided")
                                else "unverified")
    write_csv(OUT / "regions.csv", sorted(table, key=lambda r: r["region_id"]),
              ["region_id", "name", "common_name", "wikidata_id", "basis", "rule", "country", "country_code", "no_country_basis", "controller", "claimants", "lessee", "lease_until", "evidence", "open", "access",
               "access_evidence"])
    # R049: the state of every area taken by force, and of a part of a region that is unsettled or fought over
    control = read("experiments/stage1-list/outputs/control.csv")
    drawn_in = {m["unit"].removesuffix(".geojson"): m["region_id"] for m in membership
                if m["source"] == "custom geometry" and m["role"] == "include"}
    for c in control:
        c["holder"] = c["holder"].removeprefix("area/")          # the code its point of view has in views.csv
        # a part with an outline lies in the territory the outline is given to (R070), not in the one it was taken from
        c["region_id"] = drawn_in.get(c["area_id"], c["region_id"])
        if c["region_id"] not in ids:
            raise SystemExit(f"control.csv: {c['area_id']} is said to lie in {c['region_id']}, which is no region")
    write_csv(OUT / "control.csv", sorted(control, key=lambda c: (c["region_id"], c["area_id"])), list(control[0]))
    write_csv(OUT / "views.csv", sorted(views, key=lambda v: (v["region_id"], v["view"])),
              ["region_id", "view", "country", "basis", "evidence", "source_url"])
    write_csv(OUT / "membership.csv", membership, ["region_id", "source", "unit", "role", "precedence", "clip_to", "remnants_to"])
    write_csv(OUT / "gaps.csv", gaps, ["item", "missing"])
    if "--first-pass" in sys.argv[1:]:
        # the map asks who the parties are; without this it would find no manifest, or the one of the package before
        (OUT / "manifest.json").write_text(json.dumps({"status": "first pass", "parties": sorted(view_name.values())},
                                                      indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"first pass: {len(table)} territories, {len(membership)} membership rows")
        return
    spec_version = re.search(r"^Version: (\S+)\.", (REPO / "docs" / "spec.md").read_text(), re.M).group(1)
    last_d = max(re.findall(r"^### (D\d+)", (REPO / "docs" / "decisions.md").read_text(), re.M))
    manifest = {
        # the version of the package's format (schemas/political-territory-set): see the README there for what changes it
        "format": FORMAT,
        # status: "draft" (a consumer loads it for checks and never publishes it) or "release" (TYR request 31)
        "release": "draft-2026-12-22", "status": "draft",
        "cutoff": "2026-12-31",
        "rules": f"docs/spec.md {spec_version} (D038-{last_d})",
        "registry": {"ISO 3166-1": "iso-codes 4.20.1", "Natural Earth": "v5.1.2"},
        # an edition is identified by (provider, pin); the label is for people (TYR's request after round 13)
        "substrate": {"GADM": "4.1 as published (gadm_410.gpkg, unsimplified; unit identifiers only, no GADM geometry "
                              "in this package)",
                      "pins": {"GADM": {"file": "gadm_410.gpkg", "bytes": GADM_GPKG.stat().st_size,
                                        "sha256": file_sha256(GADM_GPKG),
                                        "note": "the copy this build read (TYR's deployment/gadm_410.gpkg)"}}},
        # D079 / R063: how the consumer cleans the substrate before use; the check that produced overlaps_D078.csv
        "substrate_cleaning": {
            "recipe": "ST_CoverageClean(geom, 0, 1e-7, 'MERGE_LONGEST_BORDER') over every GADM unit at its finest "
                      "level, before own geometries and the land rule; the result is the one-window result, which may "
                      "be computed in longitude windows (never by country) followed by one more cleaning of every unit "
                      "within 1e-6 deg of another window plus their neighbours (D082)",
            "seam_reach_deg": 1e-6,
            "gap_width": 0, "snapping_distance_deg": 1e-7, "merge_strategy": "longest_border",
            "geos": json.loads((OUT / "overlaps_D078.json").read_text())["geos"],
            "overlaps_wider_than_snap": "overlaps_D078.csv",
            "compare_within_deg": 1e-7},
        "membership": "a region is the union of its include rows minus its exclude rows; precedence 1 (own "
                      "geometry) wins over precedence 2 (GADM units). An own geometry takes the part of its outline on "
                      "the GADM units of the regions in clip_to, plus the part of geometry/land/<file> on no GADM unit "
                      "(land GADM lacks; never sea). Where two own geometries still overlap after this clipping, the "
                      "one whose clip_to names the other's region wins (the no-man's-lands over East Jerusalem). A file whose geometry is "
                      "a LineString is a line of control (D066; siachen.geojson): split the land of the clip_to regions "
                      "by the line; the side that holds the point holder_point.lonlat in the file's properties goes to "
                      "the row's region, the other side stays; precedence 3 (added land, R064): the pieces of "
                      f"{ADDED_FILE} whose region_id is the region; then cut_off_D073.csv applies",
        # D081 / R064 (D083): the added land, regenerated by added_land_D081.py and pinned here by sha256
        "added_land": ({"file": ADDED_FILE, "table": "added_land_D081.csv", "summary": "added_land_D081.json",
                        "bytes": (OUT / ADDED_FILE).stat().st_size, "sha256": file_sha256(OUT / ADDED_FILE),
                        "table_sha256": file_sha256(added_csv), "pieces": len(added_pieces),
                        "undecided_pieces": sum(p["basis"] == "undecided" for p in added_pieces)}
                       if added_pieces else None),
        "views": "views.csv: whose a disputed region (one with claimants in regions.csv) is under each state's view, "
                 "with its basis; a pair not listed is unknown for a disputed region, never the controller, and the "
                 "region's own country (or none, if unclaimed) for every other region",
        # every state or authority that is a party to a dispute here, by its code in views.csv and regions.csv
        "parties": sorted(view_name.values()),
        # substrate units no region takes, each with the reason (TYR refuses to publish while one is unexplained)
        "left_out": [{"source": GADM, "unit": r["gid_0"], "reason": r["basis"]}
                     for r in read("experiments/release-draft/inputs/gadm_leftovers.csv")
                     if not r["region"]],
        "counts": {"regions": len(table), "countries_in_tree": len(children),
                   "membership_rows": len(membership), "gaps": len(gaps)},
        "inputs": {rel: hashlib.sha256((REPO / rel).read_bytes()).hexdigest() for rel in INPUTS},
        "correspondence": "none: first draft",
    }
    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(manifest["counts"]), "gaps:", [g["item"] for g in gaps])
    problems = check_package.check(OUT, building=True)
    if problems:
        raise SystemExit("the package does not fit its schema:\n  " + "\n  ".join(problems[:40]))


if __name__ == "__main__":
    main()
