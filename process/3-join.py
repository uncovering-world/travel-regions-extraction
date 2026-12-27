#!/usr/bin/env python3
"""Step 3: the tables of two readers become one. Where both have the same answer, it is taken; the rest goes to a third.

    python3 3-join.py one/facts.csv two/facts.csv --day 2030-12-31                      writes agreed.csv and open.csv
    python3 3-join.py one/facts.csv two/facts.csv --day 2030-12-31 --settled settled.csv    writes facts.csv

How the third works stands in 3-settle.md. The script says nothing about what the facts lead to.
"""
from __future__ import annotations

import argparse
import csv
import sys
from collections import defaultdict

COLUMNS = ["place", "field", "value", "source_url", "quote", "doubt"]
OPEN = ["place", "field", "first", "second", "first_source", "second_source", "first_quote", "second_quote", "first_doubt", "second_doubt"]
# if the first is open, the third may have to answer the others anew, although both readers gave them alike
ALONG = {"rule": {"who", "in_force", "since", "unit"}, "holder": {"act", "owner"}, "claimants": {"act"}}
YEARS, ACTS = 10, 2       # as in 3-facts.md, `act`


def read(path: str) -> list[dict]:
    with open(path, encoding="utf-8", newline="") as handle:
        return [{k: (r.get(k) or "").strip() for k in COLUMNS} for r in csv.DictReader(handle)]


def write(path: str, columns: list[str], rows: list[dict]) -> None:
    with open(path, "w", encoding="utf-8", newline="") as handle:
        w = csv.DictWriter(handle, columns, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def answer(rows: list[dict], field: str, year: int):
    """What is compared: the value without regard to its order; of acts, who has them in enough different years."""
    if field != "act":
        return sorted(rows[0]["value"].split()) if rows else None
    years = defaultdict(set)
    for r in rows:
        who, day = r["value"].rsplit(" ", 1)
        if year - YEARS < int(day[:4]) <= year:
            years[who].add(day[:4])
    return sorted(w for w, y in years.items() if len(y) >= ACTS)


def compare(one: list[dict], two: list[dict], year: int) -> tuple[list[dict], list[dict]]:
    sides = []
    for table in (one, two):
        side = defaultdict(list)
        for r in table:
            side[r["place"], r["field"]].append(r)
        sides.append(side)
    agreed, left = [], []
    for key in sorted(set(sides[0]) | set(sides[1])):
        a, b = (s.get(key, []) for s in sides)
        field = key[1]
        if (field == "act" or (a and b)) and answer(a, field, year) == answer(b, field, year):
            if field == "act":
                seen = {}
                for r in a + b:
                    seen.setdefault(r["value"], r)
                agreed += [seen[v] for v in sorted(seen)]
            else:
                other = f"second reader: {b[0]['source_url']}" if b[0]["source_url"] != a[0]["source_url"] else ""
                agreed.append({**a[0], "doubt": "; ".join(x for x in (a[0]["doubt"], b[0]["doubt"], other) if x)})
            continue
        row = {"place": key[0], "field": field}
        for name, rows in (("first", a), ("second", b)):
            rows = sorted(rows, key=lambda r: r["value"])
            row[name] = ", ".join(r["value"] for r in rows)
            for column, told in (("source_url", "source"), ("quote", "quote"), ("doubt", "doubt")):
                row[f"{name}_{told}"] = " || ".join(r[column] for r in rows)
        left.append(row)
    return agreed, left


def settle(agreed: list[dict], left: list[dict], settled: list[dict]) -> tuple[list[dict], list[str]]:
    wanted, given = {(r["place"], r["field"]) for r in left}, {(r["place"], r["field"]) for r in settled}
    errors = [f"{p}: {f} is not settled" for p, f in sorted(wanted - given)]
    # a third who finds a further part of a place may add a place of its own, never change what two agreed on
    along = {(p, f) for p, key in wanted for f in ALONG.get(key, ())}
    fixed = {(r["place"], r["field"]) for r in agreed} - along
    errors += [f"{p}: {f} was not open" for p, f in sorted((given - wanted) & fixed)]
    rows = [r for r in agreed if (r["place"], r["field"]) not in given] + [r for r in settled if r["value"] != "drop" and (r["field"], r["value"]) != ("act", "none")]
    return sorted(rows, key=lambda r: (r["place"], r["field"], r["value"])), errors


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("one")
    ap.add_argument("two")
    ap.add_argument("--day", required=True, help="the day of the edition")
    ap.add_argument("--settled", help="the answers of the third for the rows of open.csv")
    args = ap.parse_args()
    agreed, left = compare(read(args.one), read(args.two), int(args.day[:4]))
    if not args.settled:
        write("agreed.csv", COLUMNS, agreed)
        write("open.csv", OPEN, left)
        print(f"{len(agreed)} rows agreed; {len(left)} answers of {len({r['place'] for r in left})} places are open", file=sys.stderr)
        return 0
    rows, errors = settle(agreed, left, read(args.settled))
    for e in errors:
        print(e, file=sys.stderr)
    if not errors:
        write("facts.csv", COLUMNS, rows)
    print(f"{len(rows)} rows, {len(errors)} errors", file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
