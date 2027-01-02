#!/usr/bin/env python3
"""The points of Wikivoyage's destinations by Wikidata, to find the wrong ones: cache/points.csv (title, lon, lat)."""
import csv
import time
import urllib.parse
from pathlib import Path

from sights import ITEM, ask

HERE = Path(__file__).resolve().parent
QUERY = """SELECT ?page ?c WHERE { ?page schema:isPartOf <https://en.wikivoyage.org/> ; schema:about ?i . ?i wdt:P17 wd:%s ; wdt:P625 ?c }"""

if __name__ == "__main__":
    rows = set()
    for code, item in ITEM.items():
        got = ask(QUERY % item)
        for r in got:
            if r["c"].startswith("Point("):
                rows.add((urllib.parse.unquote(r["page"].rsplit("/wiki/", 1)[1]).replace("_", " "), *r["c"][6:-1].split()))
        print(code, len(got), flush=True)
        time.sleep(1)
    with (HERE / "cache/points.csv").open("w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["title", "lon", "lat"])
        w.writerows(sorted(rows))
