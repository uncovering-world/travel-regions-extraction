#!/usr/bin/env python3
"""Add what a run of process/ searched and read to the log, so that the next edition starts where this one looked.

    python3 data/search-log/collect.py <folder of the run> --run <name> --day YYYY-MM-DD

Reads searches.csv, facts.csv and, if they are there, entry_checked.csv and lists.csv of the folder. Rows of the same
run are replaced, all others stay. Refused searches (`made` = no) are left out: nobody looked there.
"""
from __future__ import annotations

import argparse
import csv
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
TABLES = {
    "searches.csv": ["run", "day", "place", "about", "query", "found"],
    "pages.csv": ["run", "day", "place", "fields", "url"],
    "entry_pages.csv": ["run", "day", "country", "pages", "parts"],
    "lists.csv": ["run", "day", "list", "url", "version", "why_chosen"],
}


def rows(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def found(facts: dict, place: str, about: str) -> str:
    """What the run wrote down for this question in the end: the years of a claimant's acts, or the value."""
    if about.islower():                                # a field of 3-facts.md; claimants have capitals
        return " ".join(facts.get((place, about), [])) or "nothing"
    years = sorted({v.rsplit(" ", 1)[1][:4] for v in facts.get((place, "act"), []) if v.rsplit(" ", 1)[0] == about})
    return "acts of " + " ".join(years) if years else "nothing"


def collect(folder: Path, run: str, day: str) -> dict[str, list[dict]]:
    head = {"run": run, "day": day}
    facts, pages = defaultdict(list), defaultdict(list)
    for r in rows(folder / "facts.csv"):
        facts[r["place"], r["field"]].append(r["value"])
        for url in r["source_url"].split():
            if url.startswith("http") and r["field"] not in pages[r["place"], url]:
                pages[r["place"], url].append(r["field"])
    return {
        "searches.csv": [{**head, "place": r["place"], "about": r["who"], "query": " ".join(r["query"].split()),
                          "found": found(facts, r["place"], r["who"])} for r in rows(folder / "searches.csv") if r["made"] == "yes"],
        "pages.csv": [{**head, "place": p, "fields": " ".join(f), "url": u} for (p, u), f in pages.items()],
        "entry_pages.csv": [{**head, **{k: r[k] for k in ("country", "pages", "parts")}} for r in rows(folder / "entry_checked.csv")],
        "lists.csv": [{**head, **{k: r[k] for k in ("list", "url", "version", "why_chosen")}} for r in rows(folder / "lists.csv")],
    }


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("folder", type=Path)
    ap.add_argument("--run", required=True)
    ap.add_argument("--day", required=True)
    ap.add_argument("--log", type=Path, default=HERE, help="the folder of the log")
    args = ap.parse_args()
    new = collect(args.folder, args.run, args.day)
    for name, columns in TABLES.items():
        kept = [r for r in rows(args.log / name) if r["run"] != args.run] + new[name]
        kept.sort(key=lambda r: tuple(r[c] for c in ("place" if "place" in columns else columns[2], "run", *columns[3:])))
        with (args.log / name).open("w", encoding="utf-8", newline="") as handle:
            w = csv.DictWriter(handle, columns, lineterminator="\n")
            w.writeheader()
            w.writerows(kept)
        print(f"{name}: {len(new[name])} rows of {args.run}, {len(kept)} in all")


if __name__ == "__main__":
    main()
