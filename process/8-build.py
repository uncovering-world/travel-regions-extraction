#!/usr/bin/env python3
"""Steps 5 and 8: measure the outlines, build the set. Run it in the folder that holds the tables.

    python3 process/8-build.py measure
    python3 process/8-build.py build --day 2030-01-01

The pages 5-land.md, 6-views.md, 7-names.md and 8-build.md say what the tables are. Needs shapely 2.
"""
from __future__ import annotations

import argparse
import csv
import importlib.util
import json
import os
import re
import sys
from collections import defaultdict
from pathlib import Path

from shapely import STRtree, area, destroy_prepared, make_valid, points, prepare, transform, unary_union
from shapely.geometry import mapping, shape

SLIVER_KM2 = 0.01         # two territories may share no more than this, and an entry of which no more is left has no land
NEAR_DEGREES = 0.03       # a town or an island further than this from all land is missing on the base map
RADIUS_KM = 6371.0072     # of the sphere with the same surface as WGS 84


def rows(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with path.open(encoding="utf-8", newline="") as handle:
        return [{k: (v or "").strip() for k, v in r.items()} for r in csv.DictReader(handle)]


def km2(geometry) -> float:
    """Area on the sphere: the cylindrical equal-area projection keeps it."""
    def flat(c):
        import numpy as np
        return np.column_stack([np.radians(c[:, 0]) * RADIUS_KM, np.sin(np.radians(c[:, 1])) * RADIUS_KM])
    return float(area(transform(geometry, flat)))


def singles(geometry) -> list:
    """The polygons in it, without the points and lines that a cut can leave."""
    parts = getattr(geometry, "geoms", [geometry])
    flat = [q for p in parts for q in (p.geoms if hasattr(p, "geoms") else [p])]
    return [p for p in flat if p.geom_type == "Polygon" and not p.is_empty]


def polygons(geometry):
    return unary_union(singles(geometry))


def read_features(path: Path):
    """The features one by one: the parsed text of a whole world map needs many times the size of its file."""
    text = path.read_text(encoding="utf-8")
    start = re.search(r'"features"\s*:\s*\[', text)
    if not start:
        return
    decoder, skip, at = json.JSONDecoder(), re.compile(r"[\s,]*"), start.end()
    while True:
        at = skip.match(text, at).end()
        if text[at] == "]":
            return
        feature, at = decoder.raw_decode(text, at)
        yield feature


def features(path: Path) -> list[tuple[dict, object]]:
    out = []
    for f in read_features(path):
        g = shape(f["geometry"])
        out.append((f.get("properties") or {}, g if g.is_valid else polygons(make_valid(g))))
    return out


def write_map(path: Path, land: dict, names: dict) -> None:
    """One feature after another, and the file gets its name only when it is whole."""
    part = path.with_suffix(".part")
    with part.open("w", encoding="utf-8") as handle:
        handle.write('{"type": "FeatureCollection", "features": [')
        for k, t in enumerate(sorted(land)):
            head = json.dumps({"territory": t, "name": names[t]["name"]}, ensure_ascii=False)
            handle.write(("," if k else "") + '\n{"type": "Feature", "properties": ' + head + ', "geometry": ')
            pieces = singles(land[t])
            handle.write('{"type": "MultiPolygon", "coordinates": [')
            for j, q in enumerate(pieces):
                handle.write((", " if j else "") + json.dumps(mapping(q)["coordinates"]))
            handle.write("]}}")
        handle.write("\n]}\n")
    os.replace(part, path)


def decider():
    spec = importlib.util.spec_from_file_location("decide", Path(__file__).with_name("4-decide.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def assemble(countries: list[str], base: list, ties: dict[str, str], land: list[dict], outlines: dict,
             join: bool = True) -> tuple[dict, dict, list[str], list]:
    """(land of each territory, area of the largest unbroken piece of each outline as cut, errors, single polygons).

    The land is kept as single polygons, each with its owner now and the country it has on the base map, so that an
    outline touches only the polygons near it. Without `join` the first result is empty: joining the land takes long.
    """
    errors, pieces = [], []                                   # a piece: (polygon, owner, country on the base map, bounds)
    for p, g in base:
        to = ties.get(str(p.get("feature", "")))
        if to is None:
            errors.append(f"base.csv has no row for feature {p.get('feature')!r}")
        elif to not in countries:
            errors.append(f"base.csv: {to!r} is not in countries.csv")
        else:
            pieces += [(q, to, to, q.bounds) for q in singles(g)]
    drawn = [r for r in land if r["source"] != "entry"]
    have = {p[1] for p in pieces} | {r["to"] for r in drawn}
    errors += [f"{c} has no land on the base map and no outline in land.csv" for c in countries if c not in have]
    for r in drawn:
        if r["file"] not in outlines:
            errors.append(f"outlines/{r['file']}.geojson is missing")
    for name in sorted(set(outlines) - {r["file"] for r in drawn}):
        errors.append(f"land.csv has no row for outlines/{name}.geojson")
    drawn = sorted((r for r in drawn if r["file"] in outlines), key=lambda r: (-km2(outlines[r["file"]]), r["file"]))
    sizes = {}
    for r in [r for r in drawn if r["adds"] == "replaces"]:   # finer coasts first: the other outlines cut what these leave
        pieces, sizes[r["file"]], wrong = replace_coast(pieces, r, outlines[r["file"]], countries)
        errors += wrong
    for r in [r for r in drawn if r["adds"] != "replaces"]:
        outline, donors, taken = outlines[r["file"]], r["from"].split(), []
        errors += [f"land.csv, {r['file']}: {d!r} in `from` is not in countries.csv" for d in donors if d not in countries]
        prepare(outline)
        x0, y0, x1, y1 = outline.bounds
        near = [k for k, (q, _, _, b) in enumerate(pieces)
                if b[0] <= x1 and b[2] >= x0 and b[1] <= y1 and b[3] >= y0 and outline.intersects(q)]
        kept = []
        for k in near:
            q, owner, origin, _ = pieces[k]
            if origin not in donors:
                kept.append(pieces[k])
                continue
            taken += [(s, r["to"], origin, s.bounds) for s in singles(q.intersection(outline))]
            kept += [(s, owner, origin, s.bounds) for s in singles(q.difference(outline))]
        if r["adds"] == "yes":
            missing = outline.difference(unary_union([pieces[k][0] for k in near])) if near else outline
            taken += [(s, r["to"], r["to"] if r["to"] in countries else "", s.bounds) for s in singles(missing)]
        if not taken:
            errors.append(f"land.csv, {r['file']}: the outline has no land in {r['from'] or 'no country'}")
            continue
        sizes[r["file"]] = max(km2(s) for s in singles(unary_union([q for q, *_ in taken])))    # rule 9: one unbroken piece
        destroy_prepared(outline)
        gone = set(near)
        pieces = [q for k, q in enumerate(pieces) if k not in gone] + kept + taken
    owned = defaultdict(list)
    for q, owner, *_ in pieces if join else []:
        owned[owner].append(q)
    whole = {owner: unary_union(g) for owner, g in owned.items()}
    whole = {owner: g for owner, g in whole.items() if owner not in countries or km2(g) > SLIVER_KM2}
    return whole, sizes, errors, pieces


def replace_coast(pieces: list, r: dict, outline, countries: list[str]) -> tuple[list, float, list[str]]:
    """The islands of the countries in `from` that the outline touches go, and the outline takes their place."""
    donors, touched = r["from"].split(), [outline.intersects(q) for q, *_ in pieces]
    old = [hit and p[2] in donors for p, hit in zip(pieces, touched)]
    before, after = sum(km2(p[0]) for p, o in zip(pieces, old) if o), km2(outline)
    if before > 2 * after:
        return pieces, after, [f"land.csv, {r['file']}: it would replace {before:.2f} km² of land by {after:.2f}; a coast that "
                               "replaces has to be the whole coast of the islands that it touches"]
    others = [p[0] for p, hit, o in zip(pieces, touched, old) if hit and not o]
    fresh = singles(outline.difference(unary_union(others)) if others else outline)
    origin = r["to"] if r["to"] in countries else (donors or [""])[0]
    kept = [p for p, o in zip(pieces, old) if not o]
    return kept + [(s, r["to"], origin, s.bounds) for s in fresh], max(map(km2, fresh), default=0.0), []


def no_name(t: str, land, countries: list[str]) -> str:
    """Often a wholly divided entry of which an island is left, because the outlines are older than the island."""
    if t not in countries:
        return f"names.csv has no row for {t}"
    x, y = max(singles(land), key=km2).representative_point().coords[0]
    return (f"names.csv has no row for {t}, of which the outlines leave {km2(land):.2f} km², the largest piece at "
            f"{y:.4f}, {x:.4f}: name the entry, or add the piece to the outline that it belongs to")


def overlaps(land: dict) -> list[str]:
    names = sorted(land)
    tree, out = STRtree([land[n] for n in names]), []
    for i, n in enumerate(names):
        for j in tree.query(land[n], predicate="intersects"):
            if j > i:
                shared = km2(polygons(land[n].intersection(land[names[j]])))
                if shared > SLIVER_KM2:
                    out.append(f"{n} and {names[j]} overlap: {shared:.2f} km²")
    return out


def base_overlaps(base: list, ties: dict[str, str]) -> list[str]:
    """The same for the base map, where two features of one country may lie on each other."""
    parts = [(ties.get(str(p.get("feature", "")), ""), q) for p, g in base for q in singles(g)]
    tree, shared = STRtree([q for _, q in parts]), defaultdict(float)
    for i, (a, q) in enumerate(parts):
        near = [j for j in tree.query(q) if j > i and parts[j][0] != a]        # by their boxes
        if not near:
            continue
        prepare(q)
        for j in near:
            b, other = parts[j]
            if q.intersects(other) and not q.touches(other):
                shared[tuple(sorted((a, b)))] += km2(polygons(q.intersection(other)))
        destroy_prepared(q)                                                        # or the whole world stays in memory twice
    return [f"base map: {a} and {b} overlap: {size:.2f} km²" for (a, b), size in sorted(shared.items()) if size > SLIVER_KM2]


def without_land(here: Path, pieces: list) -> str:
    """Writes no_land.csv: the rows of points.csv (name, lat, lon) that lie away from all land."""
    given = rows(here / "points.csv")
    if not given:
        return "no points.csv: nobody has looked for land that the base map lacks"
    tree = STRtree([q for q, *_ in pieces])
    where = points([(float(r["lon"]), float(r["lat"])) for r in given])
    found = {int(k) for k in tree.query(where, predicate="dwithin", distance=NEAR_DEGREES)[0]}
    lost = [r for k, r in enumerate(given) if k not in found]
    with (here / "no_land.csv").open("w", encoding="utf-8", newline="") as handle:
        w = csv.DictWriter(handle, list(given[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(lost)
    return f"{len(lost)} of {len(given)} points of points.csv are away from all land: no_land.csv"


def one_of(facts: dict, field: str) -> list[str]:
    """The states or authorities that a field of a place names."""
    return [c for c in (facts.get(field) or [""])[0].split() if c not in ("none", "unknown", "-")]


def like_the_whole(facts: dict, decided: dict, entry: dict[str, str]) -> dict[str, str]:
    """Rule 12: {place: entry} of claimed places that have the holder and the claimants of a whole entry that is claimed."""
    def sides(place: str) -> tuple[frozenset, frozenset]:
        f = facts.get(place, {})
        return frozenset(one_of(f, "holder")), frozenset(one_of(f, "claimants")) - frozenset(one_of(f, "holder"))
    whole = {sides(p): p for p in entry if all(sides(p))}
    return {p: whole[sides(p)] for p, d in decided.items()
            if p not in entry and d[0] == "territory" and d[1].startswith("claimed by ") and sides(p) in whole}


def view(state: str, holder: str, claimants: list[str], entry: str, recognition: dict, votes: dict, countries: list[str],
         members: set[str] = frozenset(), stated: dict = {}) -> tuple[str, str]:
    """(whose it is for this state, how that is known); ("", "") if unknown. The rules are in 6-views.md."""
    if state in claimants:
        return state, "party"
    if stated.get(state):
        return stated[state], "statement"
    others = [c for c in claimants if c != holder]
    for entity in dict.fromkeys(e for e in (entry, "" if holder in members else holder) if e):
        if recognition.get((entity, state)) == "recognises":
            return entity, "recognises"
    if len(others) == 1:
        if holder not in countries and recognition.get((holder, state)) in ("no", "withdrew"):
            return others[0], "not recognised"
        if others[0] not in countries and recognition.get((others[0], state)) in ("no", "withdrew"):
            return holder, "not recognised"
    if votes.get(state):
        return votes[state], "vote"
    return "", ""


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("command", choices=["measure", "build"])
    ap.add_argument("--day", help="the day of the edition, YYYY-MM-DD")
    ap.add_argument("--folder", default=".", type=Path)
    args = ap.parse_args()
    if args.command == "build" and not args.day:
        ap.error("--day is needed")
    here = args.folder
    countries = [r["code"] for r in rows(here / "countries.csv")]
    land = rows(here / "land.csv")
    outlines = {p.stem: unary_union([g for _, g in features(p)]) for p in sorted((here / "outlines").glob("*.geojson"))}
    base, ties = features(here / "base.geojson"), {r["feature"]: r["to"] for r in rows(here / "base.csv")}
    twice = base_overlaps(base, ties) if args.command == "measure" else []
    result, sizes, errors, pieces = assemble(countries, base, ties, land, outlines, args.command == "build")
    del base
    errors += twice
    if args.command == "measure":
        print(without_land(here, pieces))
        with (here / "areas.csv").open("w", encoding="utf-8", newline="") as handle:
            w = csv.writer(handle, lineterminator="\n")
            w.writerow(["place", "file", "area_km2"])
            w.writerows([r["place"], r["file"], f"{sizes[r['file']]:.2f}"] for r in land if r["file"] in sizes)
            for r in land:                                         # all the land of an entry, so that it has no outline
                whole = [q for q, _, origin, _ in pieces if origin == r["to"]] if r["source"] == "entry" else []
                if whole:
                    w.writerow([r["place"], "", f"{max(km2(s) for s in singles(unary_union(whole))):.2f}"])
    if args.command == "build":
        del pieces, outlines
        step4 = decider()
        facts, bad = step4.load(str(here / "facts.csv"))
        errors += bad
        year = int(args.day[:4])
        decided = {p: step4.decide(f, year) for p, f in facts.items()}
        entry = {r["place"]: r["to"] for r in land if r["source"] == "entry"}
        for p, whole in like_the_whole(facts, decided, entry).items():
            errors.append(f"{p} has the holder and the claimants of {whole}: by rule 12 it is no territory of its own; "
                          f"put `to` = {entry[whole]} in its rows of land.csv and take its rows of the questions 1 to 5 out of facts.csv")
        wanted = {p for p, d in decided.items() if d[0] == "territory" and p not in entry}
        errors += [f"{p} is a territory and has no land" for p in sorted(wanted - set(result))]
        errors += [f"{p} has land but is not a territory" for p in sorted(set(result) - wanted - set(countries))]
        errors += [f"{p}: {d[1]}" for p, d in sorted(decided.items()) if d[1] == step4.TO_FIND]
        errors += overlaps(result)
        names = {r["territory"]: r for r in rows(here / "names.csv")}
        errors += [no_name(t, result[t], countries) for t in result if t not in names]
        seen = defaultdict(list)
        for t, r in names.items():
            seen[r["name"]].append(t)
            if r["country"] != "none" and r["country"] not in countries:
                errors.append(f"names.csv, {t}: country {r['country']!r}")
        errors += [f"the name {n!r} is there for {' and '.join(t)}" for n, t in seen.items() if len(t) > 1]
        recognition = {(r["entity"], r["state"]): r["answer"] for r in rows(here / "recognition.csv")}
        members = {s for _, s in recognition}                  # one row for each member of the United Nations
        votes, latest = defaultdict(dict), {}
        for r in rows(here / "votes.csv"):
            latest[r["place"]] = max(latest.get(r["place"], ""), r["date"])
        for r in rows(here / "votes.csv"):
            if r["vote"] == "yes" and r["date"] == latest[r["place"]]:
                votes[r["place"]][r["state"]] = r["owner"]
        stated = defaultdict(dict)
        for r in rows(here / "stated.csv") if (here / "stated.csv").exists() else []:
            if r["state"] in stated[r["place"]]:
                errors.append(f"stated.csv, {r['place']}: {r['state']} stands there twice")
            if r["country"] not in countries:
                errors.append(f"stated.csv, {r['place']}: country {r['country']!r}")
            if r["country"] != r["place"] and recognition.get((r["place"], r["state"])) == "recognises":
                errors.append(f"stated.csv, {r['place']}: {r['state']} recognises it and gives it to {r['country']}")
            stated[r["place"]][r["state"]] = r["country"]
        states = sorted(set(countries) | {s for _, s in recognition})
        back = {c: p for p, c in entry.items()}
        table, views = [], []
        for t in sorted(result):
            place = back.get(t, t)
            f = facts.get(place, {})
            holder = (f.get("holder") or [""])[0]
            holder = "" if holder in ("none", "split", "unknown") else holder
            claimants = [c for c in (f.get("claimants") or [""])[0].split() if c not in ("none", "unknown")]
            owner = (f.get("owner") or [""])[0]
            leased = owner in countries and owner != holder
            entry_code = t if t in countries else ""
            silent = bool(entry_code) and decided.get(place, ("", ""))[1] in (step4.SILENT, step4.EMPTY_ZONE, step4.LEASED, step4.ONE_CLAIMS)
            disputed = bool(set(claimants) - {holder}) and not leased and not silent
            if disputed and names.get(t, {}).get("country", "none") != "none" and not entry_code:
                errors.append(f"names.csv, {t}: it is disputed, so its country is none")
            if leased and names.get(t, {}).get("country") != owner:
                errors.append(f"names.csv, {t}: it is leased land of {owner}, so that is its country")
            why = "an entry of ISO 3166-1" if t in countries else decided.get(t, ("", ""))[1]
            table.append([t, names.get(t, {}).get("name", ""), "none" if disputed else names.get(t, {}).get("country", ""), holder,
                          " ".join(claimants) if disputed else "", why, f"{km2(result[t]):.2f}"])
            for s in states if disputed else []:
                whose, how = view(s, holder, claimants, entry_code, recognition, votes[place], countries, members, stated[place])
                if whose:
                    views.append([t, s, whose, how])
        if not errors:
            out = here / "set"
            out.mkdir(exist_ok=True)
            write_map(out / "territories.geojson", result, names)
            for name, head, body in (("territories", ["territory", "name", "country", "holder", "claimants", "because", "area_km2"], table),
                                     ("views", ["territory", "state", "belongs_to", "how"], views)):
                with (out / f"{name}.csv").open("w", encoding="utf-8", newline="") as handle:
                    w = csv.writer(handle, lineterminator="\n")
                    w.writerow(head)
                    w.writerows(body)
            print(f"{len(table)} territories, {sum(1 for r in table if r[4])} disputed, {len(views)} views")
    for e in errors:
        print(e, file=sys.stderr)
    print(f"{len(errors)} errors", file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
