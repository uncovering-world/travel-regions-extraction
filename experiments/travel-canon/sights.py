#!/usr/bin/env python3
"""Things to see by Wikidata, for the eight working countries: items with ten or more language links, a point and their classes.

Writes cache/sights.csv (country, item, links, lon, lat, days, kind). What counts as a sight or nature, and the days, as in
first_look.py. The number of languages that have an article does not depend on how much one language wrote."""
import csv
import json
import subprocess
import time
from pathlib import Path

from first_look import NATURE, NOT, PLACE, SIGHT

HERE = Path(__file__).resolve().parent
ITEM = {"IT": "Q38", "TH": "Q869", "JP": "Q17", "NP": "Q837", "TZ": "Q924", "RU": "Q159", "GB": "Q145", "ID": "Q252"}
ITEMS = """SELECT ?item ?links ?coord (GROUP_CONCAT(DISTINCT STRAFTER(STR(?cls),"entity/");separator=" ") AS ?classes) WHERE {
 ?item wdt:P17 wd:%s ; wdt:P625 ?coord ; wikibase:sitelinks ?links . FILTER(?links >= %d && ?links < %d)
 OPTIONAL { ?item wdt:P31 ?cls } } GROUP BY ?item ?links ?coord"""

# the United Kingdom is too much for one question: bands from south to north
BAND = ITEMS.replace("?item wdt:P17 wd:%s ; wdt:P625 ?coord ;", """SERVICE wikibase:box { ?item wdt:P625 ?coord .
   bd:serviceParam wikibase:cornerSouthWest "Point(-9 %s)"^^geo:wktLiteral ; wikibase:cornerNorthEast "Point(2 %s)"^^geo:wktLiteral . }
 ?item wdt:P17 wd:Q145 ;""")
BANDS = (49, 51, 51.45, 51.6, 52, 52.6, 53.2, 53.7, 54.5, 56, 61)


def ask(query):
    for _ in range(3):
        r = subprocess.run(["curl", "-s", "-m", "75", "-A", "territory-set-research/1.0", "-H", "Accept: text/csv", "--data-urlencode", f"query={query}",
                            "-w", "\n%{http_code}", "https://query.wikidata.org/sparql"], capture_output=True, text=True).stdout
        body, code = r.rsplit("\n", 1)
        if code == "200" and "Exception" not in body:
            rows = list(csv.DictReader(body.splitlines()))
            if not any(None in r or None in r.values() for r in rows):         # an answer broken off in the middle also says 200
                return rows
        print("http", code, flush=True)
        time.sleep(8)
    raise SystemExit("no answer")


def main():
    store = HERE / "cache/sights_raw.json"
    raw = json.loads(store.read_text()) if store.exists() else {}
    for south, north in zip(BANDS, BANDS[1:]):
        if f"GB {south}" not in raw:
            raw[f"GB {south}"] = ask(BAND % (south, north, 10, 9999))
            store.write_text(json.dumps(raw))
            time.sleep(1)
    for c, q in ITEM.items():
        for low, high in ((10, 15), (15, 25), (25, 9999)) if c != "GB" else ():
            if f"{c} {low}" not in raw:
                raw[f"{c} {low}"] = ask(ITEMS % (q, low, high))
                store.write_text(json.dumps(raw))
                time.sleep(1)
        print(c, sum(len(v) for k, v in raw.items() if k.startswith(c)), flush=True)
    known = HERE / "cache/sights_kinds.json"
    kinds = json.loads(known.read_text()) if known.exists() else json.loads((HERE / "cache/class_kinds.json").read_text())
    new = sorted({x for v in raw.values() for r in v for x in r["classes"].split() if x.startswith("Q")} - set(kinds))
    for i in range(0, len(new), 120):
        part = new[i:i + 120]
        kinds.update({c: [] for c in part})
        for r in ask("SELECT ?c ?t WHERE { VALUES ?c {%s} VALUES ?t {%s} ?c wdt:P279* ?t }" % (
                " ".join("wd:" + c for c in part), " ".join("wd:" + t for t in sorted(SIGHT | NATURE | NOT | PLACE | {"Q43229"})))):
            kinds[r["c"].rsplit("/", 1)[1]].append(r["t"].rsplit("/", 1)[1])
        known.write_text(json.dumps({k: sorted(v) for k, v in sorted(kinds.items())}))
        time.sleep(1)
    out = {}
    for key, v in raw.items():
        for r in v:
            k = set().union(*[set(kinds.get(c, ())) for c in r["classes"].split()])
            if k & NOT or not k & (SIGHT | NATURE) or (k & PLACE and not k & SIGHT) or not r["coord"].startswith("Point("):
                continue
            n = int(r["links"])
            times = 10 if n >= 80 else 3 if n >= 40 else 1.5 if n >= 20 else 1
            out[key[:2], r["item"].rsplit("/", 1)[1]] = (n, *r["coord"][6:-1].split(), round(times * (4 if k & NATURE and not k & SIGHT else 2) / 9, 3),
                                                                                 "built" if k & SIGHT else "nature")
    with (HERE / "cache/sights.csv").open("w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["country", "item", "links", "lon", "lat", "days", "kind"])
        w.writerows((*k, *v) for k, v in sorted(out.items()))
    for c in ITEM:
        print(c, sum(k[0] == c for k in out), "sights,", round(sum(v[3] for k, v in out.items() if k[0] == c)), "days")


if __name__ == "__main__":
    main()
