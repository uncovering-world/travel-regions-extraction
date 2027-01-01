#!/usr/bin/env python3
"""Compare a set made from nothing with the edition where it counts: at the consumer's places, and state by state (rule 30).

    python experiments/from-nothing/compare_land.py RUN POINTS PLACED

RUN     the folder of the run, with set/ in it; its name gives the folder of the results, outputs/<run>/
POINTS  the consumer's places: id, name, longitude, latitude, tab-separated. The catalogue is not public: nothing of it
        goes into the results, only how many places a difference touches
PLACED  the edition's territory of each place: experiments/release-draft/check_points.py POINTS PLACED

Writes outputs/<run>/land_compare.json (the counts) and land_differences.csv, one row for each pair of territories whose
places get another holder or other claimants. Why they differ is read and written by a person or an agent, into
inputs/<run>/land_causes.csv (edition,run,cause,whose); a row without a cause is named at the end, and the exit code is 1.
About a minute. Needs shapely 2.
"""
import csv
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import shapely

HERE = Path(__file__).resolve().parent
RELEASE = HERE.parents[1] / "experiments/release-draft/release"
NEAR = 0.03                                    # degrees: a place on no land belongs to the nearest territory within


def read(path):
    with open(path, encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def place(run, points):
    """{place: territory of the run}; kept in the run's folder, as it takes most of the time."""
    kept, source = run / "tmp/placed.json", run / "set/territories.geojson"
    if kept.exists() and kept.stat().st_mtime > max(source.stat().st_mtime, points.stat().st_mtime):
        return json.loads(kept.read_text(encoding="utf-8"))
    rows = [line.rstrip("\n").split("\t") for line in points.open(encoding="utf-8")]
    where = shapely.points([float(r[2]) for r in rows], [float(r[3]) for r in rows])
    tree, best = shapely.STRtree(where), {}
    for line in source.open(encoding="utf-8"):
        line = line.strip().rstrip(",")
        if not line.startswith('{"type": "Feature", '):
            continue
        f = json.loads(line)
        parts = shapely.get_parts(shapely.from_geojson(json.dumps(f["geometry"])))
        i, j = tree.query(parts, predicate="dwithin", distance=NEAR)
        for k, far in zip(j.tolist(), shapely.distance(parts[i], where[j]).tolist()):
            best[k] = min(best.get(k, (9, "")), (far, f["properties"]["territory"]))
    found = {rows[k][0]: t for k, (_, t) in best.items()}
    kept.parent.mkdir(exist_ok=True)
    kept.write_text(json.dumps(found), encoding="utf-8")
    return found


def one_name(x):
    """An authority without an ISO code under one name in both sets."""
    x = x.replace("area/", "").replace("_", "-").replace(" ", "-")
    return "XK" if x.lower() == "kosovo" else x if len(x) == 2 else x.lower()


def main(run, points, placed):
    out, causes_path = HERE / "outputs" / run.name, HERE / "inputs" / run.name / "land_causes.csv"
    mine = {r["region_id"]: r for r in read(RELEASE / "regions.csv")}
    new = {r["territory"]: r for r in read(run / "set/territories.csv")}
    a = {r["place_id"]: r["territory"] for r in read(placed) if r["territory"]}
    b = place(run, points)
    both = sorted(set(a) & set(b))

    def parties(r, country, holder):
        # an entry of ISO 3166-1 is its own country in the edition; the run names the state it belongs to as the holder
        own = r.get("territory", "") in mine and (r["country"] != "none" or r["holder"])
        h = one_name(r["territory"] if own else r[holder] or (r[country] if r[country] != "none" else ""))
        return h, frozenset(one_name(x) for x in r["claimants"].split()) - {h, one_name(r[holder]) if own else ""}

    left = {i: parties(r, "country_code", "controller") for i, r in mine.items()}
    right = {t: parties(r, "country", "holder") for t, r in new.items()}
    pairs = Counter((a[p], b[p]) for p in both)
    differ = {k: n for k, n in pairs.items() if left[k[0]] != right[k[1]]}

    views = defaultdict(dict), defaultdict(dict)
    for r in read(RELEASE / "views.csv"):
        views[0][r["region_id"]][r["view"]] = one_name(r["country"])
    for r in read(run / "set/views.csv"):
        views[1][r["territory"]][r["state"]] = one_name(r["belongs_to"])
    disputed = [(x, y) for x, y in pairs if views[0][x] and views[1][y]]
    answers, other = Counter(), []
    for x, y in sorted(disputed):
        for s in sorted(set(views[0][x]) | set(views[1][y])):
            p, q = views[0][x].get(s), views[1][y].get(s)
            kind = "only_edition" if not q else "only_run" if not p else "equal" if p == q else "differ"
            answers[kind] += 1
            if kind == "differ":
                other.append({"edition": x, "run": y, "state": s, "says": p, "says_in_run": q})

    causes = {(r["edition"], r["run"]): r for r in read(causes_path)} if causes_path.exists() else {}
    rows = [[x, y, n, left[x][0], " ".join(sorted(left[x][1])), right[y][0], " ".join(sorted(right[y][1])),
             causes.get((x, y), {}).get("whose", ""), causes.get((x, y), {}).get("cause", "")]
            for (x, y), n in sorted(differ.items(), key=lambda e: (-e[1], e[0]))]
    out.mkdir(parents=True, exist_ok=True)
    with (out / "land_differences.csv").open("w", encoding="utf-8", newline="") as handle:
        w = csv.writer(handle, lineterminator="\n")
        w.writerow(["edition", "run", "places", "holder", "claimants", "holder_in_run", "claimants_in_run", "whose", "cause"])
        w.writerows(rows)
    by = defaultdict(Counter)
    for (x, y), n in pairs.items():
        by[x]["differ" if (x, y) in differ else "equal"] += n
    result = {"run": run.name, "places": len(both), "equal": len(both) - sum(differ.values()), "differ": sum(differ.values()),
              "territories_with_places": len(by), "disputed_pairs": len(disputed), "answers": dict(sorted(answers.items())),
              "other_answers": other,
              "by_territory": {i: dict(c) for i, c in sorted(by.items()) if views[0][i] or c["differ"]}}
    (out / "land_compare.json").write_text(json.dumps(result, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    known = answers["equal"] + answers["differ"]
    print(f"{len(both)} places on both maps, {result['differ']} with another holder or other claimants")
    print(f"{known} answers known to both for {len(disputed)} pairs of territories, {100 * answers['equal'] / max(known, 1):.2f}% equal")
    for r in rows:
        print(*r[:7], sep=" | ")
    bare = [r for r in rows if not r[8]]
    for r in bare:
        print(f"no cause in {causes_path.name}: {r[0]} / {r[1]}")
    return 1 if bare else 0


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    sys.exit(main(*(Path(x).resolve() for x in sys.argv[1:])))
