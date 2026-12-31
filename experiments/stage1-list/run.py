#!/usr/bin/env python3
"""Stage 1 as a list: regions, special places, markers and missing facts. Issue #22.

This script decides nothing (D096): to_facts.py puts our tables into the format of process/3-facts.md, and
process/4-decide.py says which place is a territory. What is here writes the answers down for the later steps.

Inputs: the first world draft's registry cells and census of entry rules, the register of disputed areas,
inputs/links.csv, which ties register areas to ISO entries, registry cells and census rows, and
data/entry-rules/ (census.csv and facts.csv: the living census of entry rules and what their texts say, with quoted passages).
Run from the repository root: python3 experiments/stage1-list/run.py
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import to_facts  # noqa: E402

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[1]
DRAFT = REPO / "experiments" / "stage1-world-draft"
BY_CONTROL = {"de_facto_state", "occupied_or_annexed"}        # settling rule decides whose; other rules decide separateness
RELEASE_YEAR = 2026                                           # an entry rule must hold at the ends of 2025 and 2026 (R055)
WAIT = 3                                                      # quiet years before a new holder is accepted


def read(path: Path) -> list[dict]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def main() -> None:
    cells = read(DRAFT / "outputs" / "cells.csv")
    census = {r["id"]: r for r in read(REPO / "data" / "entry-rules" / "census.csv")}
    areas = read(REPO / "data" / "disputed-areas" / "registry.csv")
    links = {r["area_id"]: r for r in read(ROOT / "inputs" / "links.csv")}
    # D090: holders that do not claim the land they hold, and whose land the special place is drawn with then
    disclaimed = {r["area_id"]: r["drawn_with"] for r in read(ROOT / "inputs" / "holder_does_not_claim.csv")}
    # D064-D069: a point of view is a party's sourced claims; inputs/claims.csv reads the register's facts into codes
    claims = {r["area_id"]: r for r in read(ROOT / "inputs" / "claims.csv")}

    def claimed(area_id: str) -> bool:
        """Whether a party other than the holder claims the area (D065): some point of view puts it in another country."""
        c = claims.get(area_id, {})
        return bool(set(c.get("claimants", "").split()) - set(c.get("renounced", "").split()))
    held: dict[str, dict] = {}
    for r in read(REPO / "data" / "disputed-areas" / "facts.csv"):
        if r["field"] in ("holder", "holder_since", "stated_outline"):
            held.setdefault(r["area_id"], {})[r["field"]] = r["value"]
    known = {a["area_id"] for a in areas}
    register = areas
    areas = to_facts.in_parts(areas, claims)
    links = {**links, **{a["area_id"]: links[a["part_of"]] for a in areas if a.get("part_of") in links}}
    registry = {c["cell"]: c for c in cells if c["kind"] == "registry_extra"}
    small = {r["name"] for r in read(DRAFT / "outputs" / "skipped.csv") if r["reason"] == "below_resolution"}
    sys.path.insert(0, str(REPO / "experiments" / "settling-rule"))
    import run as settling                                    # the pinned UCDP data and the clock
    fight_years, _, _ = settling.load_fighting()
    # a year UCDP has not published yet is unknown, not quiet: the clock and the conflict mark stop at its last year
    known_until = min(RELEASE_YEAR, max(y for ys in fight_years.values() for y in ys))
    conflicts = {r["area_id"]: [i for i in r["ucdp_conflict_ids"].split(";") if i]
                 for r in read(REPO / "data" / "disputed-areas" / "ucdp-links.csv")}
    for link in links.values():
        assert link["area_id"] in known, link["area_id"]
        assert not link["registry_cell"] or link["registry_cell"] in registry, link["registry_cell"]
        assert not link["small_feature"] or link["small_feature"] in small, link["small_feature"]
        assert not link["census_id"] or link["census_id"] in census, link["census_id"]

    def whose_now(area_id: str, kind: str) -> str:
        """Who holds a place taken by force, and whether that is settled (R049); a word for the reader, no decision."""
        h = held.get(area_id, {})
        if kind not in BY_CONTROL or "holder" not in h:
            return ""
        since = re.search(r"(1[5-9]\d\d|20[0-2]\d)", h.get("holder_since", ""))
        if area_id not in conflicts or not since:
            return f"held by {h['holder']} since {h.get('holder_since', 'an unknown day')}"
        fighting = set().union(*(fight_years[i] for i in conflicts[area_id])) if conflicts[area_id] else set()
        accepted, _ = settling.simulate(int(since.group(1)), None, fighting, WAIT, known_until)
        whose = f"{h['holder']} (accepted {accepted})" if accepted else f"unsettled: held by {h['holder']} since {since.group(1)}"
        return whose + ("; active conflict" if known_until in fighting else "")

    def basis_of(because: str) -> str:
        for start, basis in (("a zone of its own", "zone of its own"), ("no state claims it", "unclaimed land")):
            if because.startswith(start):
                return basis
        return "points of view differ"

    regions, places, markers, gaps, lead = [], [], [], [], []
    for c in cells:
        if c["kind"] == "iso":
            regions.append({"id": c["cell"], "name": c["name"], "basis": "ISO 3166-1 entry", "country": c["cell"],
                            "evidence": "registry", "open": ""})

    disputed, entries, _ = to_facts.places()
    decide = to_facts.step.decide
    used_cells, used_census = set(), set()
    looked_at = {r["area_id"] for f in ("steps", "searched") for r in read(REPO / "experiments" / "claim-activity" / "inputs" / f"{f}.csv")}
    # a part of an area whose claimant's steps were searched has been looked at with it
    looked_at |= {r["area_id"] for r in read(ROOT / "inputs" / "parts.csv") if r["part_of"] in looked_at}
    for a in areas:
        link = links.get(a["area_id"], {})
        kind, lives = a["kind"], a["inhabited"]
        cell, rule = link.get("registry_cell", "") or link.get("small_feature", ""), link.get("census_id", "")
        used_cells.add(cell)
        used_census.add(rule)
        differ = claimed(a["area_id"])                        # D065: claims decide; Natural Earth is only a lead
        if bool(cell or link.get("pov_feature")) != differ:
            lead.append({"area_id": a["area_id"], "name": a["name"], "kind": a["kind"],
                         "natural_earth": cell or link.get("pov_feature", ""), "claimants": claims.get(a["area_id"], {}).get("claimants", ""),
                         "finding": "Natural Earth separates it but no claim is recorded" if not differ
                                    else "a claim is recorded but Natural Earth does not separate it"})

        def gap(fact: str, consequence: str) -> None:
            gaps.append({"area_id": a["area_id"], "name": a["name"], "kind": kind, "missing": fact, "undecided": consequence})

        def region(basis: str, country: str, pending: str = "") -> None:
            regions.append({"id": "area/" + a["area_id"], "name": a["name"], "basis": basis, "country": country,
                            "evidence": a["weakest_evidence"] or "none", "open": pending})

        def place(why: str) -> None:
            holder = claims.get(a["area_id"], {}).get("holder", "")
            owner = disputed[a["area_id"]]["owner"][0]        # leased land is drawn with its owner
            whose = disclaimed.get(a["area_id"]) or (owner if owner != "-" else "" if holder in ("none", "unclear") or holder.startswith("split") else holder)
            places.append({"id": "place/" + a["area_id"], "name": a["name"], "kind": kind, "why": why, "drawn_with": whose})

        whole = link.get("part_of", "")
        if whole and {k: claims.get(a["area_id"], {}).get(k) for k in ("holder", "claimants")} == \
                {k: claims.get(whole, {}).get(k) for k in ("holder", "claimants")}:
            # under every point of view it belongs where the area it is part of belongs (R045): no boundary of its own
            markers.append({"area_id": a["area_id"], "name": a["name"], "marker": f"part of the area {whole}, with the same holder and claims; it goes with that area's region"})
        elif not kind:
            gap("kind", "everything")
        elif link.get("iso"):
            # the area is, or lies inside, an ISO entry: that entry is the region (Antarctica is one cell, D040);
            # a registry cell inside it still separates
            markers.append({"area_id": a["area_id"], "name": a["name"], "marker": f"covered by the ISO entry {link['iso']}; {kind}"})
            # a claim to a whole ISO entry changes only whose it is under the claimant's view, not any boundary; a part
            # of an entry separates when one party with a view other than the entry holds it (the canon's own
            # attribution, R045); Antarctica stays one cell (D040)
            holder = claims.get(a["area_id"], {}).get("holder", "")
            part = not link["basis"].startswith("own ISO entry") and link["iso"] != "AQ"
            if part and holder not in ("", "none", "unclear") and holder != link.get("entry_holder", ""):
                h = held.get(a["area_id"], {})
                if decide(disputed[a["area_id"]], RELEASE_YEAR)[0] == "territory":
                    region("points of view differ", f"held by {h.get('holder', '?')} since {h.get('holder_since', '?')}", "" if h else "who holds it")
        else:
            answer, because = decide(disputed[a["area_id"]], RELEASE_YEAR)
            whose = whose_now(a["area_id"], kind)
            if answer == "territory":
                region(basis_of(because), whose or ("none" if disputed[a["area_id"]]["holder"] == ["none"] else "holder"))
            elif kind == "resolved_recently":
                markers.append({"area_id": a["area_id"], "name": a["name"], "marker": "dispute resolved; outcome taken over"})
            elif kind in BY_CONTROL and held.get(a["area_id"], {}).get("stated_outline", "").startswith("none"):
                markers.append({"area_id": a["area_id"], "name": a["name"], "marker": "the line is moving: a flag on the regions it touches; " + whose})
            elif kind in ("paper_claim", *BY_CONTROL) and not differ:
                markers.append({"area_id": a["area_id"], "name": a["name"], "marker": "claimed on paper, but no claim of a party with a point of view is recorded (D065)"})
            else:
                place(because if because != to_facts.step.SILENT
                      else "the claim is not pressed: official steps in fewer than two of the last ten years (D071, D095)" if a["area_id"] in looked_at
                      else "not checked: nobody has looked yet for official steps of its claimant (D071)")
                if lives not in ("yes", "no", "garrison_only"):
                    gap("whether civilians live there", "region or special place")

    # R049: a release says whether an area taken by force is settled, who holds it since when, the quiet years counted
    # and whether the conflict is active. One row per such area that is a region, and per part of a region that is
    # unsettled or fought over.
    made = {r["id"] for r in regions}
    wider = {a["part_of"]: "area/" + a["area_id"] for a in areas if a.get("part_of") and claims[a["area_id"]]["holder"].startswith("split")}
    control = []
    for a in [*areas, *(a for a in register if a["area_id"] in wider)]:
        aid = a["area_id"]
        h, c = held.get(aid, {}), claims.get(aid, {})
        if a["kind"] not in BY_CONTROL or "holder" not in h:
            continue
        since = re.search(r"(1[5-9]\d\d|20[0-2]\d)", h.get("holder_since", ""))
        ids_ = conflicts.get(aid)
        fighting = set().union(*(fight_years[i] for i in ids_)) if ids_ else set()
        active = "unknown" if ids_ is None else "yes" if known_until in fighting else "no"
        accepted, quiet = None, ""
        if since and ids_ is not None:
            accepted, _ = settling.simulate(int(since.group(1)), None, fighting, WAIT, known_until)
            quiet = "" if accepted else known_until - max([y for y in fighting if y >= int(since.group(1))] + [int(since.group(1))])
        whole = "area/" + aid in made
        if not whole and accepted and active != "yes":
            continue                                          # a settled part of a region says nothing new
        divided = c.get("holder", "").startswith("split")
        if not whole and not divided and (links.get(aid, {}).get("iso") or links.get(aid, {}).get("part_of")):
            continue                                          # it goes with the ISO entry or the area it is part of
        losers = [x for x in c.get("claimants", "").split() if x not in c.get("renounced", "").split()]
        if aid in wider:                                      # the part of a claimed land that one side holds (D104)
            losers = [wider[aid]]
        if not whole and len(losers) != 1:
            raise SystemExit(f"{aid}: part of which region? claimants: {losers}")
        # divided land: the row is about the part that is held against the entry it belongs to (Israel's part of the West Bank)
        held_by = " ".join(x for x in c.get("holder", "").removeprefix("split:").split() if not divided or x != links.get(aid, {}).get("iso"))
        control.append({"region_id": "area/" + aid if whole else losers[0], "area_id": aid, "name": a["name"],
                        "extent": "whole" if whole and not divided else "part", "state": "settled" if accepted else "unsettled",
                        # an actor without a point of view (D069) has no code: the text names it
                        "holder": "" if c.get("other_actors") and h["holder"].startswith(c["other_actors"]) else held_by,
                        "holder_text": h["holder"],
                        "held_since": since.group(1) if since else "", "settled_in": accepted or "",
                        "quiet_years": quiet, "active_conflict": active, "conflict_data_until": known_until})

    for cid, c in registry.items():
        if cid not in used_cells:
            regions.append({"id": cid, "name": c["name"], "basis": "registry: points of view differ", "country": "by the settling rule",
                            "evidence": "registry", "open": "not tied to a register area: its kind and residents are unknown"})
            gaps.append({"area_id": "", "name": cid, "kind": "", "missing": "the register area this registry cell corresponds to", "undecided": "region or special place"})

    for rid, row in sorted(census.items()):
        if rid in used_census:
            continue
        if rid not in entries:
            continue
        if row["regime_kind"] != "none":                      # R075: material for the travel canon, no territory
            markers.append({"area_id": rid, "name": row["name"], "marker": "entry rule, no ground for a territory (R075): " + row["regime_kind"] + ", " + row["unit_kind"]})

    out = ROOT / "outputs"
    out.mkdir(exist_ok=True)
    for name, rows in (("regions", regions), ("special_places", places), ("markers", markers), ("gaps", gaps),
                       ("control", control), ("natural_earth_lead", lead)):
        with (out / f"{name}.csv").open("w", encoding="utf-8", newline="") as handle:
            fields = list(rows[0]) if rows else ["area_id", "name", "kind", "natural_earth", "claimants", "finding"]
            writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
    firm = [r for r in regions if not r["open"]]
    summary = {
        "regions": len(regions), "regions_by_basis": dict(Counter(r["basis"].split(":")[0].split(";")[0] for r in regions).most_common()),
        "regions_with_nothing_open": len(firm), "regions_with_an_open_point": len(regions) - len(firm),
        "special_places": len(places), "special_places_by_kind": dict(Counter(p["kind"] for p in places).most_common()),
        "markers": len(markers), "gaps": len(gaps), "gaps_by_missing_fact": dict(Counter(g["missing"] for g in gaps).most_common()),
        "register_areas": len(areas), "register_areas_linked": len(links),
        "registry_cells": len(registry), "registry_cells_not_tied_to_an_area": sum(c not in used_cells for c in registry),
    }
    (out / "summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
