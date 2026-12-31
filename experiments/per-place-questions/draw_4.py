#!/usr/bin/env python3
"""Draws the lands of the fourth trial from inputs/pool_4.csv: ten of the group `hard`, ten of the group `claimed`.

    python3 experiments/per-place-questions/draw_4.py
"""
import csv
import random
from pathlib import Path

SEED = 20261232


def main():
    with open(Path(__file__).parent / "inputs" / "pool_4.csv", encoding="utf-8", newline="") as f:
        pool = list(csv.DictReader(f))
    draw = random.Random(SEED)
    for group in ("hard", "claimed"):
        keys = [r["key"] for r in pool if r["group"] == group]
        print(group, len(keys), "drawn:", *draw.sample(keys, 10))


if __name__ == "__main__":
    main()
