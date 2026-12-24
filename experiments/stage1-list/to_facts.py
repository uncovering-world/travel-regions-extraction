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


def register() -> tuple[dict, dict]:
    """The disputed places; the second table is those that are land of an ISO entry or of a wider place."""
    inputs = "experiments/stage1-list/inputs/"
    claims, links = ({r["area_id"]: r for r in read(inputs + f)} for f in ("claims.csv", "links.csv"))
    lease = {r["area_id"]: r["holder_role"] for r in read(inputs + "lease_holders.csv")}
    size = {r["area_id"]: r["outline_area_km2"] for r in read(inputs + "large_uninhabited.csv")}
    no_line = {r["area_id"] for r in read(inputs + "no_outline.csv")}
    no_line |= {r["area_id"] for r in read("data/disputed-areas/facts.csv") if r["field"] == "stated_outline" and r["value"].startswith("none")}
    drawn = {r["region_id"].removeprefix("area/") for r in read("experiments/release-draft/release/regions.csv")}
    acts = defaultdict(list)
    for r in read("experiments/claim-activity/inputs/steps.csv"):
        if r["use"] == "yes":
            acts[r["area_id"]].append(f"{r['claimant'].removeprefix('area/')} {re.match(r'[0-9]{4}(-[0-9]{2}){0,2}', r['date'])[0]}")
    out, inside = {}, {}
    for a in read("data/disputed-areas/registry.csv"):
        i, c, link = a["area_id"], claims.get(a["area_id"], {}), links.get(a["area_id"], {})
        holder = c.get("holder", "").removeprefix("area/") or "unknown"
        holder = "split" if holder.startswith("split") else "unknown" if holder == "unclear" else holder
        claimants = sorted(set(codes(c.get("claimants", ""))) - set(codes(c.get("renounced", ""))))
        out[i] = {
            "civilians": [{"yes": "yes", "no": "no", "garrison_only": "no"}.get(a["inhabited"], "unknown")],
            "holder": [holder],
            "claimants": [" ".join(claimants) or ("none" if a["kind"] == "unclaimed" else "unknown")],
            "line": ["no" if i in no_line or a["kind"] == "no_agreed_boundary" else "yes" if i in drawn else "unknown"],
            "zone": ["yes" if a["kind"] == "own_regime" else "no"],
            # the lessor's code is not in our tables, only that there is one
            "owner": ["another_state" if lease.get(i) == "lessee" else "-"],
            "act": acts[i], "area_km2": [size.get(i, "0")]}
        if link.get("iso") or link.get("part_of"):
            inside[i] = link.get("iso") or link["part_of"]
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
        unit = "other" if r["whole_named_unit"] == "no" else "top" if f.get("unit_level") == "top_level" \
            else "detached" if f.get("detached") in ("island", "exclave") and f.get("own_rule") == "own" \
            else "other" if f.get("unit_level") else "unknown"
        out[r["id"]] = {"rule": ["none" if none else "permit"], "in_force": [(re.match(r"yes|no", f.get("in_force", "")) or ["unknown"])[0]],
                        "since": [str(min(years)) if years else "unknown"], "unit": [unit], "people": [f.get("people", "unknown")]}
    return out


def main() -> None:
    disputed, inside = register()
    entries = entry_rules()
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
    print("separate although land of an ISO entry or a wider place:", *[d[0] for d in decided if d[1] == "inside" and d[3]])
    print("unknown values:", dict(Counter(k for t in (disputed, entries) for i, f in t.items() if i not in inside for k, v in f.items() if v == ["unknown"])))


if __name__ == "__main__":
    main()
