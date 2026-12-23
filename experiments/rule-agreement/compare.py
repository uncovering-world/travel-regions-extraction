#!/usr/bin/env python3
"""Compare two readers' answers with each other and with the register, field by field, and what they decide.

    python3 experiments/rule-agreement/compare.py round1
"""
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
LIST = REPO / "experiments" / "stage1-list"
FIELDS = ["kind", "inhabited", "holder", "claimants", "pressed", "outline"]


def read(path: Path) -> list[dict]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def norm(field: str, value: str) -> str:
    value = value.strip()
    if field == "claimants":
        return " ".join(sorted(value.replace(";", " ").replace(",", " ").split()))
    return value


def answers(path: Path) -> dict:
    out: dict = defaultdict(dict)
    for r in read(path):
        out[r["place"]][r["field"].strip()] = norm(r["field"].strip(), r["value"])
    return out


def register(key: dict) -> dict:
    areas = {r["area_id"]: r for r in read(REPO / "data/disputed-areas/registry.csv")}
    claims = {r["area_id"]: r for r in read(LIST / "inputs/claims.csv")}
    lines = {r["area_id"]: r["value"] for r in read(REPO / "data/disputed-areas/facts.csv") if r["field"] == "stated_outline"}
    without = {r["area_id"] for r in read(LIST / "inputs/no_outline.csv")}
    years = defaultdict(set)
    for r in read(REPO / "experiments/claim-activity/inputs/steps.csv"):
        if r["use"] == "yes" and 2016 < int(r["date"][:4]) <= 2026:
            years[r["area_id"]].add(r["date"][:4])
    out = {}
    for place, area in key.items():
        c, kind = claims.get(area, {}), areas[area]["kind"]
        out[place] = {
            "kind": kind, "inhabited": areas[area]["inhabited"] or "unknown", "holder": c.get("holder", "") or "unknown",
            "claimants": " ".join(sorted(set(c.get("claimants", "").split()) - set(c.get("renounced", "").split()))),
            "pressed": ("yes" if len(years[area]) >= 2 else "no") if kind == "paper_claim" else "",
            "outline": "no" if area in without or lines.get(area, "").startswith("none") else "yes"}
    return out


def by_kind(f: dict) -> str:
    """The rules in force (R050-R054, R058), from the fields alone."""
    kind, lives, claimed = f.get("kind"), f.get("inhabited") == "yes", bool(f.get("claimants"))
    if f.get("outline") == "no" or kind in ("no_agreed_boundary", "resolved_recently"):
        return "no"
    if kind == "unclaimed":
        return "yes"
    if kind == "line_position":
        return "yes" if lives and claimed else "no"
    if kind == "paper_claim":
        return "yes" if lives and claimed and f.get("pressed") == "yes" else "no"
    if kind in ("occupied_or_annexed", "de_facto_state"):
        return "yes" if claimed else "no"
    return "yes" if lives else "no"                            # islets, zones, leases


def main() -> None:
    name = sys.argv[1]
    key = {r["place"]: r["area_id"] for r in read(HERE / "inputs" / f"{name}_key.csv")}
    a, b = (answers(HERE / "answers" / f"{name}_{x}.csv") for x in "ab")
    reg = register(key)
    rows, summary = [], {"places": len(key), "fields": {}}
    for field in FIELDS + ["territory"]:
        n = both = with_reg = 0
        for p in key:
            va, vb, vr = ((by_kind(s[p]) if field == "territory" else s[p].get(field, "")) for s in (a, b, reg))
            if field == "pressed" and not (va and vb):
                continue                                       # asked only where the reader said paper_claim
            n += 1
            both += va == vb
            with_reg += va == vb == vr
            if not va == vb == vr:
                rows.append({"field": field, "place": p, "area": key[p], "reader_a": va, "reader_b": vb, "register": vr})
        summary["fields"][field] = {"compared": n, "readers_agree": both, "agree_with_register_too": with_reg}
    out = HERE / "outputs"
    out.mkdir(exist_ok=True)
    with (out / f"{name}_differences.csv").open("w", encoding="utf-8", newline="") as handle:
        w = csv.DictWriter(handle, fieldnames=["field", "place", "area", "reader_a", "reader_b", "register"], lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    (out / f"{name}_summary.json").write_text(json.dumps(summary, indent=1) + "\n", encoding="utf-8")
    for f, s in summary["fields"].items():
        print(f"{f:10} readers agree {s['readers_agree']:2} of {s['compared']}, and with the register {s['agree_with_register_too']}")
    for r in rows:
        print(f"  {r['field']:10} {r['area']:32} A={r['reader_a'] or '-':22} B={r['reader_b'] or '-':22} register={r['register'] or '-'}")


if __name__ == "__main__":
    main()
