#!/usr/bin/env python3
"""Which political territories came, went or changed since an earlier state of the repository: a table for people.

    python3 experiments/release-draft/changes.py <git revision> > docs/releases/<edition>-changes.md

Compares regions.csv of the package in release/ with the one of that revision.
"""
import csv
import io
import subprocess
import sys

PATH = "experiments/release-draft/release/regions.csv"


def main() -> None:
    since = sys.argv[1]
    text = subprocess.run(["git", "show", f"{since}:{PATH}"], capture_output=True, text=True, check=True).stdout
    commit = subprocess.run(["git", "rev-parse", "--short", since], capture_output=True, text=True, check=True).stdout.strip()
    old = {r["region_id"]: r for r in csv.DictReader(io.StringIO(text))}
    with open(PATH, encoding="utf-8", newline="") as f:
        new = {r["region_id"]: r for r in csv.DictReader(f)}
    name = lambda r: r["common_name"] or r["name"]
    print(f"# Political territories: before and now\n\nWritten by `experiments/release-draft/changes.py`, against commit `{commit}`. "
          f"Before: {len(old)}. Now: {len(new)}.")
    for title, rows, other in (("New", new, old), ("Gone", old, new)):
        found = [r for i, r in rows.items() if i not in other]
        print(f"\n## {title}: {len(found)}\n\n| territory | id | {'why it is one' if rows is new else 'why it was one'} | run by | claimed by |\n|---|---|---|---|---|")
        for r in sorted(found, key=lambda r: (r["basis"], name(r))):
            print(f"| {name(r)} | `{r['region_id']}` | {r['basis']} | {r['controller'] or '-'} | {r['claimants'] or '-'} |")
    other = [(i, k) for i in old if i in new for k in ("controller", "claimants") if old[i][k] != new[i][k]]
    print(f"\n## Run or claimed by others than before: {len({i for i, _ in other})}\n\n| territory | id | | before | now |\n|---|---|---|---|---|")
    for i, k in other:
        print(f"| {name(new[i])} | `{i}` | {'run by' if k == 'controller' else 'claimed by'} | {old[i][k] or '-'} | {new[i][k] or '-'} |")


if __name__ == "__main__":
    main()
