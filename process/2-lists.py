#!/usr/bin/env python3
"""Step 2: the lists made by others, as they stood on the day of the edition, one row for each entry.

    python3 2-lists.py --day 2030-12-31            writes lists.csv and rows.csv; pages are kept in cache/lists/
    python3 2-lists.py --check                     is every row of rows.csv in places.csv or in left_out.csv?

It takes the lists that 2-places.md names, and judges nothing: every entry of a list becomes a row, also an old or a
doubtful one. Of a page that changes it takes the last version saved up to the end of that day, of a dataset the last
release published by then; so the same day always gives the same rows.
"""
from __future__ import annotations

import argparse
import csv
import datetime
import hashlib
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

AGENT = {"User-Agent": "territory-set-research/1.0"}
WIKI = "https://en.wikipedia.org/w/"
# name of the list, the article, which of its chapters (all but the apparatus, if none), what it is for
PAGES = [
    ("disputes", "List of territorial disputes", "", "question 1: the world, open and settled"),
    ("occupations", "List of military occupations", r"ongoing|contemporary", "question 1: land held by force"),
    ("recognition", "List of states with limited recognition", r"non-member|neither un members", "question 1: authorities that call themselves states"),
    ("leases", "Concessions and leases in international relations", "", "question 2: leases, also ended ones"),
    ("zones", "Demilitarized zone", r"^current", "question 3: zones by agreement"),
    ("condominia", "Condominium (international law)", r"^current|^co-principality", "question 3: land run together"),
    ("unclaimed", "Terra nullius", r"^current", "question 4: land that nobody claims"),
]
APPARATUS = r"^(see also|notes?|references?|further reading|external links|bibliography|footnotes.*|sources|citations)$"
# elements that hold nothing and have no end
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
# parts of a page that are no entries, by their class
HIDDEN = {"reference", "references", "reflist", "navbox", "mw-editsection", "toc", "hatnote", "metadata", "sidebar", "infobox", "noprint"}
# Natural Earth's disputed areas: the releases with the day on which they were published
DATASET = "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/{}/geojson/ne_10m_admin_0_disputed_areas.geojson"
RELEASES = "https://api.github.com/repos/nvkelso/natural-earth-vector/commits/{}"
TAGS = ["v4.1.0", "v5.0.0", "v5.0.1", "v5.1.0", "v5.1.1", "v5.1.2"]


def fetch(url: str, file: Path) -> bytes:
    """A page from the cache or from the net; waits if the site asks for it."""
    if file.exists():
        return file.read_bytes()
    for wait in (5, 20, 60, 0):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=AGENT), timeout=60) as answer:
                body = answer.read()
            file.write_bytes(body)
            time.sleep(1)
            return body
        except urllib.error.HTTPError as error:
            if error.code not in (429, 503) or not wait:
                raise
            asked = error.headers.get("Retry-After", "")
            time.sleep(min(int(asked), 120) if asked.isdigit() else wait)
    raise AssertionError


class Entries(HTMLParser):
    """The rows of tables, the items of lists and the chapters without either, each with the chapters it stands in."""

    def __init__(self) -> None:
        super().__init__()
        self.path: list[tuple[int, str]] = []
        self.rows: list[dict] = []         # chapter, kind, text
        self.heading = self.skip = self.items = self.tables = 0
        self.text: list[str] = []
        self.cells: list[str] = []
        self.spans: dict[int, list] = {}
        self.cell = None

    def chapter(self) -> list[str]:
        return [name for _, name in self.path]

    def add(self, kind: str, text: str) -> None:
        if text:
            self.rows.append({"chapter": self.chapter(), "kind": kind, "text": text})

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in VOID:
            self.text.append(" ")
            return
        classes = a.get("class") or ""
        if self.skip or tag in ("style", "script", "figure") or HIDDEN & set(classes.split()):
            self.skip += 1
            return
        if re.fullmatch(r"h[2-6]", tag):
            self.heading, self.text = int(tag[1]), []
        elif tag == "table":
            self.tables += 1
            if self.tables == 1:
                self.spans = {}
        elif tag == "tr" and self.tables == 1:
            self.cells, self.own = [], 0
        elif tag in ("td", "th") and self.tables == 1:
            self.fill()
            self.text = []
            self.cell = (tag, int(re.sub(r"\D", "", a.get("rowspan") or "") or 1), int(re.sub(r"\D", "", a.get("colspan") or "") or 1))
        elif tag == "li" and not self.tables:
            self.items += 1
            if self.items == 1:
                self.text = []
            else:
                self.text.append("; ")
        elif tag == "p" and not self.tables and not self.items:
            self.text = []

    def fill(self) -> None:
        """Cells that reach down from a row above."""
        while len(self.cells) in self.spans:
            left = self.spans[len(self.cells)]
            self.cells.append(left[1])
            left[0] -= 1
            if not left[0]:
                del self.spans[len(self.cells) - 1]

    def told(self) -> str:
        return re.sub(r"\s+", " ", re.sub(r"\[[^\]]{1,12}\]", "", "".join(self.text))).strip()

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if self.skip:
            self.skip -= 1
            return
        if self.heading and tag == f"h{self.heading}":
            self.path = [(n, name) for n, name in self.path if n < self.heading] + [(self.heading, self.told())]
            self.add("chapter", self.told())
            self.heading = 0
        elif tag in ("td", "th") and self.tables == 1 and self.cell:
            kind, down, wide = self.cell
            for _ in range(wide):
                if down > 1:
                    self.spans[len(self.cells)] = [down - 1, self.told()]
                self.cells.append(self.told())
            self.own += kind == "td"
            self.cell = None
        elif tag == "tr" and self.tables == 1:
            self.fill()
            if self.own:
                self.add("row", " | ".join(self.cells))
        elif tag == "table":
            self.tables -= 1
        elif tag == "li" and not self.tables:
            self.items -= 1
            if not self.items:
                self.add("item", self.told())
        elif tag == "p" and not self.tables and not self.items:
            self.add("text", self.told())

    def handle_data(self, data):
        if not self.skip:
            self.text.append(data)


def entries(html: str, wanted: str) -> list[tuple[str, str]]:
    """(chapter, text) for each entry in the chapters whose name matches `wanted`."""
    parser = Entries()
    parser.feed(html)
    chosen = []
    for r in parser.rows:
        names = [n.lower() for n in r["chapter"]]
        if names and not any(re.search(APPARATUS, n) for n in names) and (not wanted or any(re.search(wanted, n) for n in names)):
            chosen.append(r)
    out = []
    listed = {tuple(r["chapter"][:i]) for r in chosen if r["kind"] in ("row", "item") for i in range(1, len(r["chapter"]) + 1)}
    for r in chosen:
        where = tuple(r["chapter"])
        if r["kind"] in ("row", "item"):
            out.append((" > ".join(where), r["text"]))
        elif r["kind"] == "chapter" and wanted and where not in listed and not any(c["kind"] == "chapter" and len(c["chapter"]) > len(where) and tuple(c["chapter"][:len(where)]) == where for c in chosen):
            first = next((c["text"] for c in chosen if c["kind"] == "text" and tuple(c["chapter"]) == where), "")
            out.append((" > ".join(where), f"{r['text']} | {first}"))
    return out


def page(title: str, day: str, cache: Path) -> tuple[str, str, str]:
    """(html, number of the version, when it was saved) of the last version up to the end of the day."""
    safe = re.sub(r"\W+", "_", title)
    query = {"action": "query", "prop": "revisions", "titles": title, "redirects": 1, "rvlimit": 1, "rvdir": "older",
             "rvstart": f"{day}T23:59:59Z", "rvprop": "ids|timestamp", "format": "json", "formatversion": 2, "maxlag": 5}
    found = json.loads(fetch(WIKI + "api.php?" + urllib.parse.urlencode(query), cache / f"{safe}_{day}.json"))
    version = found["query"]["pages"][0]["revisions"][0]
    number = str(version["revid"])
    html = fetch(f"{WIKI}index.php?oldid={number}&action=render", cache / f"{safe}_{number}.html").decode("utf-8")
    return html, number, version["timestamp"]


def release(day: str, cache: Path) -> tuple[list[dict], str]:
    """The features of the last release published by the day."""
    last = None
    for tag in TAGS:
        made = json.loads(fetch(RELEASES.format(tag), cache / f"ne_{tag}.json"))["commit"]["committer"]["date"]
        if made[:10] <= day:
            last = tag
    if not last:
        raise SystemExit(f"no release of Natural Earth with disputed areas was published by {day}: take one by hand")
    return json.loads(fetch(DATASET.format(last), cache / f"ne_disputed_{last}.geojson"))["features"], last


def middle(geometry: dict) -> tuple[float, float]:
    """A point of the largest ring: the middle of its corners. Good enough to find the place on a map."""
    polygons = geometry["coordinates"] if geometry["type"] == "MultiPolygon" else [geometry["coordinates"]]
    ring = max((p[0] for p in polygons), key=len)
    return round(sum(p[1] for p in ring) / len(ring), 3), round(sum(p[0] for p in ring) / len(ring), 3)


def unused(rows: list[dict], places: list[dict], left: list[dict]) -> list[str]:
    """What is wrong: rows that nobody accounted for, and names of rows that do not exist."""
    there = {(r["list"], int(r["row"])) for r in rows}
    used = {(name, int(n)) for p in places for name, ns in re.findall(r"([a-z_]+):([\d,]+)", p["found_in"]) for n in ns.split(",") if n}
    out = {(r["list"].strip(), int(r["row"])) for r in left}
    return ([f"{a}:{n} is neither in places.csv nor in left_out.csv" for a, n in sorted(there - used - out)]
            + [f"{a}:{n} is not in rows.csv" for a, n in sorted((used | out) - there)]
            + [f"left_out.csv: {r['list']}:{r['row']} has no reason" for r in left if not r["reason"].strip()])


def table(file: str) -> list[dict]:
    with open(file, encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--check", action="store_true", help="count the rows that nobody accounted for")
    ap.add_argument("--day", type=lambda s: datetime.date.fromisoformat(s).isoformat(), help="the day of the edition, YYYY-MM-DD")
    ap.add_argument("--cache", default="cache/lists")
    args = ap.parse_args()
    if args.check:
        errors = unused(table("rows.csv"), table("places.csv"), table("left_out.csv"))
        print("\n".join(errors + [f"{len(errors)} errors"]), file=sys.stderr)
        return 1 if errors else 0
    if not args.day:
        ap.error("--day is needed")
    cache = Path(args.cache)
    cache.mkdir(parents=True, exist_ok=True)
    lists, rows, errors = [], [], []
    for name, title, wanted, why in PAGES:
        html, number, saved = page(title, args.day, cache)
        found = entries(html, wanted)
        if not found:
            errors.append(f"{name}: no entry in a chapter named {wanted!r}: the page has been rebuilt; read its chapters and say so in the report")
        lists.append([name, f"{WIKI}index.php?oldid={number}", f"{number}, saved {saved}", len(found), why, hashlib.sha256(html.encode()).hexdigest()])
        rows += [[name, i, chapter, text, "", ""] for i, (chapter, text) in enumerate(found, 1)]
    features, tag = release(args.day, cache)
    lists.append(["natural_earth", DATASET.format(tag), tag, len(features), "question 1: a dataset with shapes, another publisher", ""])
    for i, f in enumerate(features, 1):
        p = {k.upper(): v for k, v in f["properties"].items()}
        text = " | ".join(str(p.get(k) or "") for k in ("BRK_NAME", "ADMIN", "TYPE", "NOTE_BRK"))
        rows.append(["natural_earth", i, "", text, *middle(f["geometry"])])
    for file, head, body in (("lists.csv", ["list", "url", "version", "rows", "why_chosen", "sha256"], lists),
                             ("rows.csv", ["list", "row", "chapter", "text", "lat", "lon"], rows)):
        with open(file, "w", encoding="utf-8", newline="") as handle:
            csv.writer(handle, lineterminator="\n").writerows([head, *body])
    for e in errors:
        print(e, file=sys.stderr)
    print(f"{len(lists)} lists, {len(rows)} rows, {len(errors)} errors", file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
