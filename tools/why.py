#!/usr/bin/env python3
"""Why is this land as it is? Every row about one land, from the facts to the package, in the order in which they are used.

    python tools/why.py hatay         an id of the register; "area/hatay" is the same
    python tools/why.py GI            an ISO code
    python tools/why.py "gornja"      no such id: lists what is called like that

Read from the top: the first row that is wrong is the place to mend; everything below it follows from it. Rows are shown
as file:line, so that they can be opened. Needs nothing but Python.
"""
import csv
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
RELEASE = "experiments/release-draft/release"
STAGES = [
    ("1. Facts, each with its source (mend here)", ["data/disputed-areas/facts.csv", "experiments/claim-activity/inputs/steps.csv",
                                                     "experiments/claim-activity/inputs/searched.csv", "data/state-positions/positions.csv",
                                                     "data/entry-rules/facts.csv"]),
    ("2. Judgements made by hand (mend here)", ["experiments/stage1-list/inputs/*.csv", "experiments/gadm-binding/inputs/*.csv",
                                                 "experiments/release-draft/inputs/*.csv", "experiments/outline-sources/inputs/*.csv",
                                                 "data/names/common_names.csv"]),
    ("3. What the rules made of them (made by the build: claim-activity, then stage1-list)", ["experiments/claim-activity/outputs/*.csv",
                                                                                  "experiments/stage1-list/outputs/*.csv"]),
    ("4. Its land: where each outline comes from (data/custom-geometries/sources.json)", ["data/custom-geometries/sources.csv"]),
    ("5. The package (made by make package)", [f"{RELEASE}/regions.csv", f"{RELEASE}/control.csv", f"{RELEASE}/views.csv",
                                               f"{RELEASE}/membership.csv", f"{RELEASE}/areas.csv", f"{RELEASE}/gaps.csv"]),
]


def rows(pattern):
    for path in sorted(REPO.glob(pattern)):
        with path.open(encoding="utf-8", newline="") as handle:
            reader = csv.DictReader(handle)
            for row in reader:
                yield path.relative_to(REPO), reader.line_num, {k: v for k, v in row.items() if k and isinstance(v, str)}


def main(asked):
    short = asked.removeprefix("area/")
    names = {short}
    for _, _, r in rows("experiments/stage1-list/inputs/links.csv"):      # a land with an ISO code has another name in the register
        if r["iso"] == short:
            names.add(r["area_id"])
    for _, _, r in rows("experiments/stage1-list/inputs/parts.csv"):      # a part rests on the facts about the whole
        if r["area_id"] in names:
            names.add(r["part_of"])
    if len(names) > 1:
        print("also read as:", *sorted(names - {short}))
    known = {(r["region_id"], r["common_name"] or r["name"]) for _, _, r in rows(f"{RELEASE}/regions.csv")}
    known |= {(r["area_id"], r["name"]) for _, _, r in rows("data/disputed-areas/areas.csv")}
    wanted, shown = names | {f"area/{n}" for n in names}, 0
    if not wanted & {i for i, _ in known}:
        found = sorted(x for x in known if short.lower() in " ".join(x).lower())
        print(f"no land has the id {asked}" + ("; called like that:" if found else ""))
        for pair in found:
            print("  ", *pair)
        return 1
    for title, patterns in STAGES:
        print(f"\n{title}")
        before = shown
        for pattern in patterns:
            for path, line, row in rows(pattern):
                # the land itself, not every row in which a code stands for a state
                if wanted & {v for k, v in row.items() if k in ("area_id", "region_id", "region", "id", "place", "territory", "place_id", "item_id", "donors")
                             or (v in wanted and len(v) > 2)}:
                    shown += 1
                    print(f"  {path}:{line}")
                    print("      " + " | ".join(f"{k}: {v[:160]}" for k, v in row.items() if v and v not in wanted))
        if shown == before:
            print("  nothing")
    bare = lambda codes: {c.removeprefix("area/") for c in codes}
    said = bare(r["claimant"] for _, _, r in rows("experiments/claim-activity/inputs/steps.csv") if r["area_id"] in names and r["use"] == "yes")
    judged = bare(c for _, _, r in rows("experiments/stage1-list/inputs/claims.csv") if r["area_id"] in names for c in r["claimants"].split())
    built = bare(c for _, _, r in rows(f"{RELEASE}/regions.csv") if r["region_id"] in wanted for c in r["claimants"].split())
    print("\nIn short, claimants: statements recorded of", *(sorted(said) or ["nobody"]), "| claims.csv names", *(sorted(judged) or ["nobody"]),
          "| the package has", *(sorted(built) or ["nobody"]))
    for c in sorted((judged | built) - said):
        print(f"  {c}: no statement of it is recorded for this land. Look here first: a wrong code, or a claim nobody has proved")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]) if len(sys.argv) == 2 else __doc__)
