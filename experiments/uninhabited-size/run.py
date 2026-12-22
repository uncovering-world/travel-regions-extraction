#!/usr/bin/env python3
"""What each size threshold would add among the special places without sourced residents. Run from the repository root."""
import csv, json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[1]
read = lambda p: list(csv.DictReader(open(p, encoding="utf-8", newline="")))
STEPS = [5, 10, 20, 50, 100, 200, 250, 300, 350, 500, 1000, 1200, 1500, 2000, 5000]


def main() -> None:
    facts: dict = {}
    for r in read(REPO / "data/disputed-areas/facts.csv"):
        facts.setdefault(r["area_id"], {})[r["field"]] = r["value"]
    claims = {r["area_id"]: r for r in read(REPO / "experiments/stage1-list/inputs/claims.csv")}
    extra: dict = {}
    for r in read(ROOT / "inputs/areas.csv"):
        extra.setdefault(r["area_id"], []).append(r)
    rows = []
    for s in read(REPO / "experiments/stage1-list/outputs/special_places.csv"):
        i = s["id"].split("/")[-1]
        f = facts.get(i, {})
        if s["kind"] == "lease_or_base" or f.get("inhabited") == "yes":
            continue                                        # a lease is no dispute; an inhabited place is another rule's
        c = claims.get(i, {})
        claimed = bool(set(c.get("claimants", "").split()) - set(c.get("renounced", "").split()))
        lives = "no" if f.get("inhabited") in ("no", "garrison_only") else "unknown"
        for e in extra.get(i) or [{}]:
            area = e.get("area_km2") or f.get("area_km2") or ""
            rows.append({"area_id": i, "part": e.get("part", ""), "kind": s["kind"], "area_km2": area,
                         "residents": e.get("residents") or lives, "claimed": "yes" if claimed else "no",
                         "outline": e.get("outline") or "unknown", "pressed": e.get("pressed") or "unchecked"})
    rows.sort(key=lambda r: (-float(r["area_km2"] or -1), r["area_id"], r["part"]))
    with open(ROOT / "outputs/places.csv", "w", encoding="utf-8", newline="") as h:
        w = csv.DictWriter(h, list(rows[0]), lineterminator="\n"); w.writeheader(); w.writerows(rows)
    name = lambda r: r["area_id"] + (f" ({r['part']})" if r["part"] else "")
    # in play: claimed, not known to be inhabited, claim not known to be dormant, and not already shown by a larger territory
    play = [r for r in rows if r["area_km2"] and r["claimed"] == "yes" and r["residents"] != "yes" and r["pressed"] != "no"
            and r["area_id"] != "siachen"]
    known = [r for r in play if r["outline"] == "yes"]
    out = {"places": len({r["area_id"] for r in rows}),
           "found_inhabited": sorted({r["area_id"] for r in rows if r["residents"] == "yes"}),
           "area_unknown": sorted(r["area_id"] for r in rows if not r["area_km2"]),
           "thresholds": {str(t): {"outline_known": [name(r) for r in known if float(r["area_km2"]) >= t],
                                   "outline_missing": [name(r) for r in play if r not in known and float(r["area_km2"]) >= t]}
                          for t in STEPS}}
    (ROOT / "outputs/summary.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(out, indent=1))


main()
