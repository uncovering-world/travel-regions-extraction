#!/usr/bin/env python3
"""Third version: run2.py with the places that guides name instead of the catalogue's points and of the guides' titles.

    python3 experiments/importance-classes/run_guides.py

Writes outputs/classes3.csv and outputs/summary3.json. A place without an outline counts as having none of either.
"""
import run2

for row in run2.first.read(run2.HERE / "inputs/guide_places.csv"):
    run2.SIGNS[row["key"]].update(points=int(row["named_places"] or 0), guides=int(row["naming_areas"] or 0))

if __name__ == "__main__":
    run2.main("3")
