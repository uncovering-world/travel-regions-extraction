#!/usr/bin/env python3
"""Compare two readers' facts.csv (process/3-facts.md) field by field, and what process/4-decide.py makes of each.

    python3 experiments/rule-agreement/compare_facts.py round2 --day 2026-12-23
"""
import argparse
import csv
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
spec = importlib.util.spec_from_file_location("decide", REPO / "process" / "4-decide.py")
step = importlib.util.module_from_spec(spec)
spec.loader.exec_module(step)
FIELDS = ["civilians", "holder", "claimants", "line", "owner", "zone", "rule", "who", "in_force", "since", "unit"]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("round")
    ap.add_argument("--day", required=True)
    args = ap.parse_args()
    year = int(args.day[:4])
    with (HERE / "inputs" / f"{args.round}_key.csv").open() as handle:
        key = {r["place"]: r["area_id"] for r in csv.DictReader(handle)}
    with (HERE / "inputs" / f"{args.round}_places.csv").open() as handle:
        number = {r["name"]: r["number"] for r in csv.DictReader(handle)}
    sides = []
    for x in "ab":
        facts, errors = step.load(str(HERE / "answers" / f"{args.round}_{x}.csv"))
        sides.append({number.get(p, p): f for p, f in facts.items()})
        print(f"reader {x}: {len(facts)} places, {len(errors)} errors", *errors[:5], sep="\n  ")
    a, b = sides
    ours = {r["region_id"].split("/", 1)[-1] for r in csv.DictReader((REPO / "experiments/release-draft/release/regions.csv").open())}
    rows, summary = [], {}
    for field in FIELDS + ["pressing claimants", "decision"]:
        n = same = 0
        for p in sorted(key):
            fa, fb = a.get(p, {}), b.get(p, {})
            if field == "decision":
                va, vb = (step.decide(f, year) for f in (fa, fb))
                equal = va[0] == vb[0]
                va, vb = ": ".join(va), ": ".join(vb)
            elif field == "pressing claimants":
                if "holder" not in fa:
                    continue
                def pressing(f):
                    years = {}
                    for act in f.get("act", []):
                        who, day = act.rsplit(" ", 1)
                        if year - step.YEARS < int(day[:4]) <= year:
                            years.setdefault(who, set()).add(day[:4])
                    return " ".join(sorted(w for w, y in years.items() if len(y) >= step.ACTS and [w] != f["holder"]))
                va, vb = pressing(fa), pressing(fb)
                equal = va == vb
            else:
                if field not in fa and field not in fb:
                    continue
                va, vb = (" ".join(sorted(f.get(field, [""])[0].split())) for f in (fa, fb))
                equal = va == vb
            n += 1
            same += equal
            if not equal:
                rows.append({"field": field, "place": p, "area": key[p], "reader_a": va, "reader_b": vb, "territory_now": "yes" if key[p] in ours else "no"})
        summary[field] = {"compared": n, "agree": same}
        print(f"{field:20} {same:2} of {n}")
    out = HERE / "outputs"
    with (out / f"{args.round}_differences.csv").open("w", encoding="utf-8", newline="") as handle:
        w = csv.DictWriter(handle, fieldnames=list(rows[0]) if rows else ["field"], lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    (out / f"{args.round}_summary.json").write_text(json.dumps(summary, indent=1) + "\n", encoding="utf-8")
    for r in rows:
        print("  {field:20} {area:34} A={reader_a} | B={reader_b}".format(**r))
    print("against the present list:")
    for p in sorted(key):
        now, da, db = key[p] in ours, step.decide(a.get(p, {}), year), step.decide(b.get(p, {}), year)
        if (da[0] == "territory") != now or (db[0] == "territory") != now:
            print(f"  {key[p]:34} now={'territory' if now else 'no':10} A={da} B={db}")


if __name__ == "__main__":
    main()
