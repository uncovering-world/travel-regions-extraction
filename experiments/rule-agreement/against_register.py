#!/usr/bin/env python3
"""Does process/4-decide.py, which asks no "kind", give the list of territories that the project has now?

The register's facts are put into the fields of process/3-facts.md. Claims are taken as kept up except the paper claims,
the only ones whose official acts were collected (experiments/claim-activity).
"""
import csv
import importlib.util
from collections import defaultdict
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
LIST = REPO / "experiments" / "stage1-list"
spec = importlib.util.spec_from_file_location("decide", REPO / "process" / "4-decide.py")
step = importlib.util.module_from_spec(spec)
spec.loader.exec_module(step)
YEAR = 2026


def read(path: str) -> list[dict]:
    with (REPO / path).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def main() -> None:
    claims = {r["area_id"]: r for r in read("experiments/stage1-list/inputs/claims.csv")}
    links = {r["area_id"]: r for r in read("experiments/stage1-list/inputs/links.csv")}
    lease = {r["area_id"]: r["holder_role"] for r in read("experiments/stage1-list/inputs/lease_holders.csv")}
    large = {r["area_id"]: r["outline_area_km2"] for r in read("experiments/stage1-list/inputs/large_uninhabited.csv")}
    without = {r["area_id"] for r in read("experiments/stage1-list/inputs/no_outline.csv")}
    moving = {r["area_id"] for r in read("data/disputed-areas/facts.csv") if r["field"] == "stated_outline" and r["value"].startswith("none")}
    now = {r["id"][5:] for r in read("experiments/stage1-list/outputs/regions.csv") if r["id"].startswith("area/")}
    acts = defaultdict(list)
    for r in read("experiments/claim-activity/inputs/steps.csv"):
        if r["use"] == "yes":
            acts[r["area_id"]].append(r["date"][:4])
    rows, same = [], 0
    areas = read("data/disputed-areas/registry.csv")
    asked = [a for a in areas if not links.get(a["area_id"], {}).get("iso") and not links.get(a["area_id"], {}).get("part_of")]
    for a in asked:
        i, kind = a["area_id"], a["kind"]
        c = claims.get(i, {})
        others = sorted(set(c.get("claimants", "").split()) - set(c.get("renounced", "").split()))
        if kind == "resolved_recently":
            others = []
        years = acts[i] if kind == "paper_claim" else [str(YEAR), str(YEAR - 1)]
        f = {"civilians": [{"yes": "yes", "no": "no", "garrison_only": "no"}.get(a["inhabited"], "unknown")],
             "holder": [c.get("holder") or "none"], "zone": ["yes" if kind == "own_regime" else "no"],
             "claimants": ["none" if kind == "unclaimed" else " ".join(others) or "-"],
             "owner": ["ZZ" if lease.get(i) == "lessee" else "-"], "area_km2": [large.get(i, "0")],
             "line": ["no" if i in without | moving or kind == "no_agreed_boundary" else "yes"],
             "act": [f"{o} {y}" for o in others for y in years]}
        if kind == "islets_for_maritime_zone" and not others:
            f["claimants"], f["act"] = ["YY"], [f"YY {YEAR}", f"YY {YEAR - 1}"]
        answer, why = step.decide(f, YEAR)
        if (answer == "territory") == (i in now):
            same += 1
        else:
            rows.append((i, kind, "territory" if i in now else "no", answer, why))
    print(f"{same} of {len(asked)} areas are decided as in the list of 2026 ({len(areas) - len(asked)} others go with an ISO entry or a wider area)")
    for r in rows:
        print("  {0:32} {1:22} now: {2:10} without kind: {3:10} {4}".format(*r))


if __name__ == "__main__":
    main()
