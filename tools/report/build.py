#!/usr/bin/env python3
"""Build the interactive report of the political territory set: one HTML file that opens without a network.

    python tools/report/build.py                   the report: tools/report/out/report.html
    python tools/report/build.py --reader FILE     the same for a person from outside, who answers first and compares then:
                                                   tools/report/out/reader.html

Everything shown comes from the tables of the edition and of the last run from nothing; the script fails if a row it needs is
missing. The land is tools/report/land.json (land.py), made of open sources only, so the file may be passed on. FILE is
JSON and stays out of git, because its places come from the consumer's catalogue, which is not public:
{"intro": "...", "places": [{"name": "...", "lat": 0, "lon": 0, "region": "GB"}]}.
"""
import argparse
import csv
import json
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
RELEASE = REPO / "experiments/release-draft/release"
RUNS = REPO / "experiments/from-nothing/outputs"
FIELDS = ["parties", "holder", "holder_since", "on_the_ground", "origin", "inhabited", "traveller_access", "stated_outline"]


def read(path):
    with open(REPO / path, encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def code(x):
    return x if len(x) == 2 or x.startswith("area/") or not x else "area/" + x


def claims_at(regions):
    """The rows of the register and of the claimants' steps that speak of a territory: its own, and those of the wider land it is a part of."""
    areas = defaultdict(list)
    part = {r["area_id"]: r["part_of"] for r in read("experiments/stage1-list/inputs/parts.csv")}
    iso = defaultdict(list)
    for r in read("experiments/stage1-list/inputs/links.csv"):
        if r["iso"]:
            iso[r["iso"]].append(r["area_id"])
    known = {r["area_id"] for r in read("data/disputed-areas/areas.csv")}
    for i in regions:
        own = i.split("/")[-1]
        areas[i] = [a for a in dict.fromkeys([own, part.get(own, ""), *iso.get(i, [])]) if a in known]
    return areas


def territories(run):
    regions = {r["region_id"]: r for r in read(RELEASE / "regions.csv")}
    russian = {r["region"]: r["name"] for r in read(HERE / "names_ru.csv")}
    missing = [i for i in regions if "/" in i and i not in russian]
    if missing:
        sys.exit(f"names_ru.csv has no name for {missing}")
    size = {r["region_id"]: float(r["area_km2"]) for r in read(RELEASE / "areas.csv")}
    views, facts, steps = defaultdict(list), defaultdict(list), defaultdict(list)
    links, where = [""], {"": 0}

    def link(url):
        if url not in where:
            where[url] = len(links)
            links.append(url)
        return where[url]

    for r in read(RELEASE / "views.csv"):
        views[r["region_id"]].append([r["view"], code(r["country"]), r["basis"], link(r["source_url"])])
    source = {r["source_id"]: r["url"] for r in read("data/disputed-areas/sources.csv")}
    for r in read("data/disputed-areas/facts.csv"):
        if r["field"] in FIELDS:
            facts[r["area_id"]].append([r["field"], r["value"], r["quote"], link(source.get(r["source_ids"].split()[0].strip(";,"), "") if r["source_ids"] else "")])
    for r in read("experiments/claim-activity/inputs/steps.csv"):
        steps[r["area_id"]].append([r["claimant"], r["date"], r["actor"], r["what"], r["quote"], link(r["source_url"]), r["use"] == "yes"])
    areas = claims_at([i for i, r in regions.items() if r["controller"] or r["claimants"] or r["rule"] != "R045"])
    out = []
    for i, r in regions.items():
        t = {"id": i, "en": r["common_name"] or r["name"], "rule": r["rule"], "km2": round(size.get(i, 0), 2)}
        if "/" in i:
            t["ru"] = russian[i]
        if r["controller"] or r["claimants"] or r["rule"] != "R045":
            t.update(run=code(r["controller"]), claims=[code(c) for c in r["claimants"].split()], views=sorted(views[i]),
                     facts=sorted((f for a in areas[i][:1] for f in facts[a]), key=lambda f: FIELDS.index(f[0])),
                     steps=sorted((s for a in areas[i] for s in steps[a]), key=lambda s: s[1], reverse=True))
            claimants = {*t["claims"], *(c.removeprefix("area/") for c in t["claims"])}
            t["steps"] = [[code(s[0]), *s[1:]] for s in t["steps"] if s[0] in claimants]
            if i in run["by_territory"]:
                t["again"] = run["by_territory"][i]
        out.append(t)
    return out, links


def special():
    return [{"id": r["id"], "name": r["name"], "kind": r["kind"], "why": re.sub(r"\s*\([^)]*\)", "", r["why"]), "with": code(r["drawn_with"])}
            for r in read("experiments/stage1-list/outputs/special_places.csv")]


def last_run():
    found = sorted(RUNS.glob("*/land_compare.json"), key=lambda p: int(re.sub(r"\D", "", p.parent.name)))
    if not found:
        sys.exit("no run is compared yet: experiments/from-nothing/compare_land.py")
    folder = found[-1].parent
    run = json.loads(found[-1].read_text(encoding="utf-8"))
    run["differences"] = [[r["edition"], r["run"], int(r["places"]), r["whose"], r["cause"]] for r in read(folder / "land_differences.csv")]
    bare = [r for r in run["differences"] if not r[4]]
    if bare:
        sys.exit(f"differences without a cause: {bare}")
    run["causes_ru"] = {r["cause"]: r["ru"] for r in read(HERE / "causes_ru.csv")}
    english = {(r["common_name"] or r["name"]): r["region_id"] for r in read(RELEASE / "regions.csv") if "/" in r["region_id"]}
    run["lands"] = {**english, **{r["feature"]: r["region"] for r in read(HERE / "land.csv") if r["source"] == "set"},
                    "United Nations Buffer Zone in Cyprus": "area/cyprus-buffer-zone"}
    count = {n: len(read(folder / f"{n}.csv")) for n in ("places", "facts", "territories", "views") if (folder / f"{n}.csv").exists()}
    run["tables"] = count
    return run


def checks():
    path = HERE / "out/checks.json"
    if path.exists():
        made = json.loads(path.read_text(encoding="utf-8"))
        if made["clean"]:                    # results of a tree with changes belong to no commit
            return {k: made[k] for k in ("commit", "tests", "quotes")}
    return None


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--reader", type=Path)
    p.add_argument("--lang", choices=["ru", "en"], help="the language it opens in; without it, the reader's browser decides")
    a = p.parse_args()
    manifest = json.loads((RELEASE / "manifest.json").read_text(encoding="utf-8"))
    run = last_run()
    made, links = territories(run)
    texts = json.loads((HERE / "texts.json").read_text(encoding="utf-8"))
    short = {k: v for k, v in texts.items() if len(v) != 2}
    if short:
        sys.exit(f"texts.json: two languages each, Russian and English: {list(short)}")
    data = {"edition": {"cutoff": manifest["cutoff"], "status": manifest.get("status", "draft"), "release": manifest.get("release", ""),
                        "commit": subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=REPO, capture_output=True, text=True).stdout.strip()},
            "t": made, "links": links, "special": special(), "run": run, "checks": checks(), "texts": texts, "lang": a.lang}
    if a.reader:
        data["reader"] = json.loads(a.reader.read_text(encoding="utf-8"))
        known = {t["id"] for t in made}
        wrong = [q["name"] for q in data["reader"]["places"] if q["region"] not in known]
        if wrong:
            sys.exit(f"no such territory: {wrong}")
    page = (HERE / "page.html").read_text(encoding="utf-8")
    safe = lambda text: text.replace("</", "<\\/")
    for mark, text in {"/*CSS*/": (HERE / "page.css").read_text(encoding="utf-8"),
                       "/*DATA*/": safe(json.dumps(data, ensure_ascii=False, separators=(",", ":"))),
                       "/*LAND*/": safe((HERE / "land.json").read_text(encoding="utf-8")),
                       "/*JS*/": (HERE / "page.js").read_text(encoding="utf-8")}.items():
        if page.count(mark) != 1:
            sys.exit(f"page.html: {mark} must stand there once")
        page = page.replace(mark, text)
    private = [w for w in (str(Path.home()), str(REPO)) if w in page]
    if private:
        sys.exit(f"the page names a folder of this computer: {private}")
    out = HERE / "out" / ("reader.html" if a.reader else "report.html")
    out.parent.mkdir(exist_ok=True)
    out.write_text(page, encoding="utf-8")
    disputed = [t for t in made if "views" in t]
    bare = [t["id"] for t in disputed if t["claims"] and not t["steps"]]
    print(f"{out.relative_to(REPO)}: {out.stat().st_size / 1e6:.1f} MB, {len(made)} territories, {len(disputed)} with a question about them")
    if bare:
        print("no dated step of a claimant in the tables (shown as such):", *bare)


if __name__ == "__main__":
    main()
