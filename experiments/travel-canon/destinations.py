#!/usr/bin/env python3
"""Where travellers stay and what there is to do: every destination article of Wikivoyage with its point and its listings.

Input: cache/enwikivoyage.xml.bz2, the dump of 2027-01-01 (sha1 14bf2214…; text CC BY-SA 4.0). Output: cache/destinations.csv.
Only the contents of an article count here, never the region the guide puts it in: that is what the results are compared with."""
import bz2
import csv
import re
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
KINDS = ("see", "do", "eat", "drink", "buy", "sleep")
GEO = re.compile(r"\{\{\s*(?:geo|mapframe)\s*\|\s*(-?[\d.]+)\s*\|\s*(-?[\d.]+)", re.I)
LISTING = re.compile(r"\{\{\s*(see|do|eat|drink|buy|sleep)\s*[|\n]", re.I)
STATUS = re.compile(r"\{\{\s*(outline|usable|guide|star)(city|district|region|country|park|airport|topic|itinerary|dive guide|phrasebook|diveguide|continent)?\s*\}\}", re.I)
PART = re.compile(r"\{\{\s*(?:IsPartOf|PartOfTopic|PartOfItinerary)\s*\|\s*([^}|]+)", re.I)
OLD = re.compile(r"\{\{\s*listing\s*\|[^}]*?type\s*=\s*(see|do|eat|drink|buy|sleep)", re.I)


def main():
    rows = []
    with bz2.open(HERE / "cache/enwikivoyage.xml.bz2") as f:
        for _, e in ET.iterparse(f):
            if not e.tag.endswith("}page"):
                continue
            ns = e.tag[:-4]
            text = e.findtext(f"{ns}revision/{ns}text") or ""
            if e.findtext(f"{ns}ns") == "0" and not text.lstrip().upper().startswith("#REDIRECT"):
                status = STATUS.findall(text)
                kind = (status[-1][1] or "").lower() if status else ""
                geo, part = GEO.search(text), PART.search(text)
                n = dict.fromkeys(KINDS, 0)
                for k in LISTING.findall(text) + OLD.findall(text):
                    n[k.lower()] += 1
                rows.append([e.findtext(f"{ns}title"), kind, status[-1][0].lower() if status else "", *(geo.groups() if geo else ("", "")),
                             *n.values(), part.group(1).strip().replace("_", " ") if part else ""])
            e.clear()
    with (HERE / "cache/destinations.csv").open("w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["title", "kind", "status", "lat", "lon", *KINDS, "part_of"])
        w.writerows(sorted(rows))
    print(len(rows), "articles")


if __name__ == "__main__":
    main()
