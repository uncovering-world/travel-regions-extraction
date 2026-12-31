#!/usr/bin/env python3
"""Our register and census as one facts.csv in the format of process/3-facts.md, decided by process/4-decide.py alone.

The rules live in process/ and nowhere else (D096). Nothing is filled in: what our tables do not say is `unknown`, and a
claim without recorded acts has none. Prints where the answer differs from the list that run.py makes now.

    python3 experiments/stage1-list/to_facts.py        writes outputs/facts.csv and outputs/decided_by_process.csv
"""
import csv
import importlib.util
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[1]
spec = importlib.util.spec_from_file_location("decide", REPO / "process" / "4-decide.py")
step = importlib.util.module_from_spec(spec)
spec.loader.exec_module(step)
YEAR = 2026


def read(path) -> list[dict]:
    with (REPO / path).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def codes(text: str) -> list[str]:
    return sorted({c.removeprefix("area/") for c in text.split()})


def in_parts(areas: list[dict], claims: dict) -> list[dict]:
    """The register's places, those held by several parties cut into the part of each (R048; process/3-facts.md, holder).
    Adds the claims of the parts to `claims`."""
    parts = defaultdict(list)
    for p in read("experiments/stage1-list/inputs/parts.csv"):
        parts[p["part_of"]].append(p)
    out = []
    for a in areas:
        for p in parts.get(a["area_id"], []):
            out.append({**a, "area_id": p["area_id"], "name": p["name"], "inhabited": p["civilians"], "part_of": p["part_of"]})
            claims[p["area_id"]] = {**claims[p["part_of"]], "area_id": p["area_id"], "holder": p["holder"], "claimants": p["claimants"]}
        if a["area_id"] not in parts:
            out.append(a)
    return out


def register() -> tuple[dict, dict]:
    """The disputed places; the second table is those that are land of an ISO entry or of a wider place."""
    inputs = "experiments/stage1-list/inputs/"
    claims, links = ({r["area_id"]: r for r in read(inputs + f)} for f in ("claims.csv", "links.csv"))
    lease = {r["area_id"]: r["owner"] for r in read(inputs + "lease_holders.csv")}
    disclaimed = {r["area_id"] for r in read(inputs + "holder_does_not_claim.csv")}
    # D104: an outline in a source on the list, and a place of the consumer in or at the land (experiments/claimed-land)
    drawn = {r["area_id"] for r in read(inputs + "edges.csv")}
    drawn |= {r["land"] for r in read("experiments/claimed-land/inputs/outlines.csv") if r["source"] != "none"}
    drawn -= {r["area_id"] for r in read(inputs + "no_outline.csv")}
    at_places = {r["land"] for r in read("experiments/claimed-land/outputs/places.csv") if any(r[k] not in ("", "0") for k in ("places_2_km", "expected_2_km"))}
    at_places -= {r["area_id"] for r in read(inputs + "places_outside.csv")}      # near the land, but not on it
    acts = defaultdict(list)
    for r in read("experiments/claim-activity/inputs/steps.csv"):
        if r["use"] == "yes":
            acts[r["area_id"]].append(f"{r['claimant'].removeprefix('area/')} {re.match(r'[0-9]{4}(-[0-9]{2}){0,2}', r['date'])[0]}")
    out, inside = {}, {}
    for a in in_parts(read("data/disputed-areas/registry.csv"), claims):
        i, c, link = a["area_id"], claims.get(a["area_id"], {}), links.get(a["area_id"], {})
        holder = c.get("holder", "").removeprefix("area/") or "unknown"
        holder = "split" if holder.startswith("split") else "unknown" if holder == "unclear" else holder
        claimants = set(codes(c.get("claimants", ""))) - set(codes(c.get("renounced", "")))
        if claimants and holder not in ("none", "split", "unknown") and i not in disclaimed:
            claimants.add(holder)                             # claims.csv names the others only; a holder that does not claim is listed
        claimants = sorted(claimants)
        out[i] = {
            "civilians": [{"yes": "yes", "no": "no", "garrison_only": "no"}.get(a["inhabited"], "unknown")],
            "holder": [holder],
            "claimants": [" ".join(claimants) or ("none" if a["kind"] == "unclaimed" else "unknown")],
            "drawn": ["yes" if i in drawn else "no"], "places": ["yes" if i in at_places else "no"],
            "zone": ["yes" if a["kind"] == "own_regime" else "no"],
            "owner": [lease.get(i) or "-"],                       # of land that another state runs under a lease
            "act": acts[a.get("part_of", i)]}
        if (link.get("iso") or link.get("part_of")) and not (holder == "split" and len(claimants) > 1):
            inside[i] = link.get("iso") or link["part_of"]
    # rule 12: a part with another holder or other claimants than the whole is a place of its own, whatever links.csv says
    entry = {inside[i]: i for i in inside if links[i]["basis"].startswith("own ISO entry")}
    for i in list(inside):
        whole = out.get(entry.get(inside[i], inside[i]))
        if whole and any(out[i][k] != whole[k] for k in ("holder", "claimants")) and whole is not out[i] and inside[i] != "AQ":
            del inside[i]
    return out, inside


def entry_rules() -> dict:
    """The places with an entry rule. A row without checked facts keeps `unknown`."""
    facts = defaultdict(dict)
    for r in read("data/entry-rules/facts.csv"):
        facts[r["id"]].setdefault(r["field"], r["value"])
    group_only = {r["id"] for r in read("experiments/stage1-list/inputs/not_a_witness.csv")}
    out = {}
    for r in read("data/entry-rules/census.csv"):
        f, kind = facts.get(r["id"], {}), r["regime_kind"]
        none = kind in ("none", "customs_or_tax_only", "transit_only") or r["id"] in group_only \
            or re.search(r"in approved tour groups|^tour groups", r["affected_classes"], re.I)
        years = [int(y) for y in re.findall(r"1[5-9]\d\d|20[0-2]\d", f.get("start_date", "") or r["since"])]
        unit = "top" if f.get("unit_level") == "top_level" \
            else "detached" if f.get("detached") in ("island", "exclave") and f.get("own_rule") == "own" \
            else "other" if f.get("unit_level") else "unknown"
        out[r["id"]] = {"rule": ["none" if none else "permit"], "who": [f.get("who", "unknown")], "in_force": [(re.match(r"yes|no", f.get("in_force", "")) or ["unknown"])[0]],
                        "since": [str(min(years)) if years else "unknown"], "unit": [unit], "people": [f.get("people", "unknown")]}
    return out


def rule_evidence(rid: str) -> str:
    """The weakest evidence among the facts that an entry rule rests on."""
    found = {r["field"]: r["evidence"] for r in read("data/entry-rules/facts.csv") if r["id"] == rid}
    levels = [found.get(k, "unconfirmed") for k in ("in_force", "who", "start_date", "unit_level", "people") if k in found or k in ("in_force", "who")]
    return "unconfirmed" if "unconfirmed" in levels else "confirmed_primary" if set(levels) == {"primary"} else "cited_secondary"


def places() -> tuple[dict, dict, dict]:
    """Disputed places, places with an entry rule only, and what the disputed ones lie inside of. A disputed place that
    has an entry rule too is one place with the facts of both."""
    disputed, inside = register()
    entries = entry_rules()
    for r in read("experiments/stage1-list/inputs/links.csv"):
        rule = entries.pop(r["census_id"], None) if r["census_id"] else None
        if rule and r["area_id"] not in inside:
            disputed[r["area_id"]].update(rule)
    return disputed, entries, inside


def main() -> None:
    disputed, entries, inside = places()
    now = {r["region_id"] for r in read("experiments/release-draft/release/regions.csv")}
    decided, facts = [], []
    for prefix, table in (("area/", disputed), ("rule/", entries)):
        for i, f in table.items():
            facts += [[prefix + i, k, v] for k, values in f.items() for v in values]
            if i in inside:
                decided.append([prefix + i, "inside", f"land of {inside[i]}", prefix + i in now])
            else:
                decided.append([prefix + i, *step.decide(f, YEAR), prefix + i in now])
    for name, head, body in (("facts", ["place", "field", "value"], facts),
                             ("decided_by_process", ["place", "decision", "because", "in_the_edition"], decided)):
        with (ROOT / "outputs" / f"{name}.csv").open("w", encoding="utf-8", newline="") as handle:
            csv.writer(handle, lineterminator="\n").writerows([head, *body])
    asked = [d for d in decided if d[1] != "inside"]
    leave = [d for d in asked if d[3] and d[1] == "no"]
    enter = [d for d in asked if not d[3] and d[1] == "territory"]
    print(f"{len(asked)} places decided, {len(asked) - len(leave) - len(enter)} as in the edition")
    print("in the edition, but not by the rules of process/:", len(leave))
    for d in leave:
        print("  -", d[0], "|", d[2])
    print("by the rules of process/, but not in the edition:", len(enter))
    for d in enter:
        print("  +", d[0], "|", d[2])
    print("a territory but for its outline:", *[f"{d[0]} ({d[2]})" for d in decided if d[2] in (step.NO_OUTLINE, step.TO_FIND)], sep="\n  ? ")
    print("separate although land of an ISO entry or a wider place:", *[d[0] for d in decided if d[1] == "inside" and d[3]])
    print("unknown values:", dict(Counter(k for t in (disputed, entries) for i, f in t.items() if i not in inside for k, v in f.items() if v == ["unknown"])))


if __name__ == "__main__":
    main()
