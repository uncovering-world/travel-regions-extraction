#!/usr/bin/env python3
"""Check, extend and re-verify the positions of states on disputed regions (positions.csv).

    python3 data/state-positions/check.py                      # is every row complete and allowed?
    python3 data/state-positions/check.py --add new.csv ...    # take the rows whose passage is on the page, list the rest
    python3 data/state-positions/check.py --show WORD URL ...  # each page's text around WORD, as the checker reads it
    python3 data/state-positions/check.py --verify             # re-open every source; writes VERIFICATION.md

Exit code 1 if a row is wrong, was left out, or its passage is no longer on the page.
"""
from __future__ import annotations

import argparse
import csv
import html
import importlib.util
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parent.parent
COLUMNS = ["region_id", "state", "position", "country", "speaker", "voice", "regime", "stated_on", "source_url",
           "quote", "evidence", "read_on", "note"]
NAMES_A_COUNTRY = ["belongs_to", "recognises", "rejects", "withdraws"]
NAMES_NONE = ["no_position", "unclear"]
POSITIONS = [*NAMES_A_COUNTRY, *NAMES_NONE, "not_found"]
VOICES = ["own", "quoted", "reported", "relayed"]
MIN_QUOTE = 15

with (REPO / "experiments/stage1-list/outputs/regions.csv").open(encoding="utf-8", newline="") as handle:
    REGIONS = {r["id"] for r in csv.DictReader(handle)}
STATES = {r for r in REGIONS if re.fullmatch(r"[A-Z]{2}", r)} | {"XK"} | {r for r in REGIONS if r.startswith("area/")}
with (REPO / "experiments/stage1-list/outputs/special_places.csv").open(encoding="utf-8", newline="") as handle:
    REGIONS |= {r["id"].replace("place/", "area/", 1) for r in csv.DictReader(handle)}      # land that is no territory (Karki)


def order(row: dict) -> tuple:
    return row["region_id"], row["state"], POSITIONS.index(row["position"]), row["country"], row["source_url"], row["quote"]


def is_date(text: str) -> bool:
    try:
        date.fromisoformat(text)
    except ValueError:
        return False
    return True


def objection(row: dict) -> str | None:
    """Why this row cannot stand, if it cannot."""
    if set(row) != set(COLUMNS) or None in row.values():
        return "wrong columns"
    if row["region_id"] not in REGIONS:
        return f"unknown region {row['region_id']!r}"
    if row["state"] not in STATES:
        return f"unknown state {row['state']!r}"
    if row["position"] not in POSITIONS:
        return f"position must be one of {', '.join(POSITIONS)}"
    if not is_date(row["read_on"]):
        return "read_on must be the day the source was read, YYYY-MM-DD"
    if row["position"] == "not_found":
        if any(row[c] for c in ("country", "speaker", "voice", "regime", "stated_on", "source_url", "quote", "evidence")):
            return "not_found makes no claim: only note and read_on are filled"
        return None if row["note"] else "not_found must say in note where it was looked for"
    if row["position"] in NAMES_A_COUNTRY and row["country"] not in STATES:
        return f"{row['position']} needs the country it is about"
    if row["position"] in NAMES_NONE and row["country"]:
        return f"{row['position']} names no country"
    if not row["speaker"]:
        return "speaker is missing: who said it for the state"
    if row["voice"] not in VOICES:
        return f"voice must be one of {', '.join(VOICES)}"
    if row["regime"] not in ("same", "fallen"):
        return "regime must be same or fallen"
    if row["regime"] == "fallen" and not row["note"]:
        return "a fallen regime needs in note when it fell and the page that says so"
    if row["evidence"] not in ("primary", "secondary"):
        return "evidence must be primary or secondary"
    if row["evidence"] == "primary" and row["voice"] != "own":
        return "only a text the state itself published is primary"
    if not re.fullmatch(r"\d{4}(-\d\d(-\d\d)?)?", row["stated_on"]):
        return "stated_on must be YYYY, YYYY-MM or YYYY-MM-DD"
    if not re.fullmatch(r"https?://\S+", row["source_url"]):
        return "source_url must be one URL"
    if re.search(r"//[a-z-]+\.wikipedia\.org/", row["source_url"]) and not re.search(r"[?&]oldid=\d+", row["source_url"]):
        return "a Wikipedia source must be the permanent link of a revision (oldid)"
    if len(row["quote"].strip()) < MIN_QUOTE:
        return "the passage of the source is missing or too short"
    return None


def speaks(row: dict) -> bool:
    """Is this a statement of the present regime? A fallen regime's words leave `not_found` possible."""
    return row["position"] != "not_found" and row["regime"] != "fallen"


def problems(rows: list[dict]) -> list[str]:
    found = [f"row {n}: {why}" for n, r in enumerate(rows, 2) if (why := objection(r))]
    if found:
        return found
    if rows != sorted(rows, key=order):
        found.append("rows are not sorted; --add writes them in order")
    if len({order(r) for r in rows}) != len(rows):
        found.append("a row stands twice")
    spoken = {(r["region_id"], r["state"]) for r in rows if speaks(r)}
    found += [f"{r['region_id']} / {r['state']}: not_found beside a statement" for r in rows
              if r["position"] == "not_found" and (r["region_id"], r["state"]) in spoken]
    return found


def pages():
    """The register's page reader, with this folder's cache. An empty page counts as unread."""
    spec = importlib.util.spec_from_file_location("verify_quotes", REPO / "data/disputed-areas/verify_quotes.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.CACHE = ROOT / "cache"
    return module


READER = pages()


def fetch(url: str) -> str | None:
    text = READER.page_text(url)
    return text if text and text.strip() else None


def fetch_all(urls: set[str]) -> dict[str, str | None]:
    with ThreadPoolExecutor(6) as pool:
        return dict(zip(sorted(urls), pool.map(fetch, sorted(urls))))


def passage_problem(row: dict, page) -> str | None:
    if row["position"] == "not_found":
        return None
    text = page(row["source_url"])
    if text is None:
        return f"the source could not be read: {READER.FAILED.get(row['source_url'], 'no text on the page')}"
    return None if READER.squash(row["quote"]) in READER.squash(text) else "the passage is not on the page"


def add(held: list[dict], new: list[dict], page) -> tuple[list[dict], list[str]]:
    """The table with the rows that pass, and the rows left out, each with the reason."""
    held, left_out = list(held), []
    for row in new:
        pair = (row.get("region_id"), row.get("state"))
        why = objection(row)
        same = [h for h in held if (h["region_id"], h["state"]) == pair and (speaks(h) or h["position"] == "not_found")]
        if not why and row["position"] == "not_found" and same:
            why = "the table already has a statement or not_found for this region and state"
        if not why and order(row) in {order(h) for h in held}:
            why = "the table already has this row"
        why = why or passage_problem(row, page)
        if why:
            left_out.append(f"{pair[0]} / {pair[1]} / {row.get('position')}: {why} ({row.get('source_url')})")
            continue
        if speaks(row):
            held = [h for h in held if not (h in same and h["position"] == "not_found")]
        held.append(row)
    return sorted(held, key=order), left_out


def read(path: Path) -> list[dict]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def write(path: Path, rows: list[dict]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        out = csv.DictWriter(handle, fieldnames=COLUMNS, lineterminator="\n")
        out.writeheader()
        out.writerows(rows)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--table", type=Path, default=ROOT / "positions.csv")
    parser.add_argument("--add", nargs="+", type=Path, metavar="CSV")
    parser.add_argument("--show", nargs="+", metavar="WORD URL")
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    if args.show:
        word, *urls = args.show
        if not urls:
            parser.error("--show needs a word and at least one URL")
        texts = fetch_all(set(urls))
        for url in urls:
            print(f"== {url}")
            if texts[url] is None:
                print(f"could not be read: {READER.FAILED.get(url, 'no text on the page')}")
                continue
            text = re.sub(r"\s+", " ", html.unescape(texts[url]))
            hits = [m.start() for m in re.finditer(re.escape(word), text, re.I)]
            print(f"{len(text)} characters, {len(hits)} hits")
            parts = []
            for at in hits:
                if parts and at - 300 <= parts[-1][1]:
                    parts[-1][1] = at + 300
                else:
                    parts.append([max(0, at - 300), at + 300])
            print("\n---\n".join(text[a:b] for a, b in parts[:8]) or f"the page begins: {text[:200]}")
        return 1 if None in texts.values() else 0
    rows = read(args.table)
    wrong = problems(rows)
    if wrong:
        print("\n".join(wrong), file=sys.stderr)
        return 1
    if args.add:
        new = [r for path in args.add for r in read(path)]
        text = fetch_all({r["source_url"] for r in new if r.get("source_url") and not objection(r)})
        kept, left_out = add(rows, new, text.get)
        write(args.table, kept)
        print(f"{len(new) - len(left_out)} added, {len(left_out)} left out")
        print("\n".join(left_out))
        return 1 if left_out else 0
    if args.verify:
        text = fetch_all({r["source_url"] for r in rows if r["source_url"]})
        result = [(r, passage_problem(r, text.get)) for r in rows if r["position"] != "not_found"]
        bad = [(r, why) for r, why in result if why]
        lines = ["# Verification of quoted passages", "", "Generated by `check.py --verify`; do not edit.", "",
                 f"Statements: {len(result)}. Passage found in its source: {len(result) - len(bad)}.", ""]
        lines += [f"- {r['region_id']} / {r['state']}: {why} ({r['source_url']})" for r, why in bad]
        (args.table.parent / "VERIFICATION.md").write_text("\n".join(lines).rstrip("\n") + "\n", encoding="utf-8")
        print("\n".join(lines[4:]))
        return 1 if any(why == "the passage is not on the page" for _, why in bad) else 0
    print(f"{len(rows)} rows, all complete")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
