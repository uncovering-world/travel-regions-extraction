#!/usr/bin/env python3
"""Compare a set made from nothing with our edition.

    python3 experiments/from-nothing/compare.py propose RUN    after step 4: which of its places may be which of our territories
    python3 experiments/from-nothing/compare.py lists RUN      after step 4: territories in one set and not in the other
    python3 experiments/from-nothing/compare.py runs RUN OTHER two runs: territories in one and not in the other
    python3 experiments/from-nothing/compare.py set RUN        after step 8: points of view and areas

RUN is the folder of the run; its last part (run1, run2) names the folder of its tables here, inputs/<run>/ and
outputs/<run>/. `propose` writes inputs/<run>/matches.csv unless it is there; a person reads every row and
corrects it. The two other commands use only that table: `ours,theirs,read`, one row for each pair (a territory may stand
in several rows if the land is divided differently), and one with an empty side where nothing fits.
"""
import csv
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(HERE.parent / "rule-agreement"))
from compare_places import km, read, words  # noqa: E402

RELEASE = REPO / "experiments/release-draft/release"
AREA_TOLERANCE = 0.05


def matches(run: Path) -> Path:
    return HERE / "inputs" / run.resolve().name / "matches.csv"


def output(run: Path, name: str) -> Path:
    return HERE / "outputs" / run.resolve().name / name


def write(path: Path, head: list[str], body: list) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        w = csv.writer(handle, lineterminator="\n")
        w.writerow(head)
        w.writerows(body)


def ours() -> dict:
    return {r["region_id"]: r for r in read(RELEASE / "regions.csv")}


def decided(run: Path) -> dict:
    return {r["place"]: r for r in read(run / "decided.csv")}


def propose(run: Path) -> None:
    points = {r["id"]: (float(r["lat"]), float(r["lon"])) for r in read(REPO / "experiments/release-draft/inputs/place_points.csv") if r["lat"]}
    places, out, used = {p["name"]: p for p in read(run / "places.csv")}, [], set()
    for i, r in ours().items():
        if "/" not in i:
            continue
        near = []
        for n, p in places.items():
            here = points.get(i.split("/", 1)[1])
            d = km(here, (float(p["lat"]), float(p["lon"]))) if here and p["lat"] else 9999
            shared = words(n) & (words(r["name"]) | words(r["common_name"]))
            if shared and d < 1500 or d < 30:
                near.append((-len(shared), d, n))
        near.sort()
        best = near[0][2] if near else ""
        used.add(best)
        out.append([i, best, "", r["common_name"], "; ".join(f"{n} ({d:.0f} km)" for _, d, n in near[:4])])
    out += [["", n, "", "", d["because"]] for n, d in decided(run).items() if d["decision"] == "territory" and n not in used]
    target = matches(run)
    if target.exists():
        target = target.with_name("matches_new.csv")
    write(target, ["ours", "theirs", "read", "our_name", "note"], out)
    print(f"{len(out)} rows in {target}; read them all")


def lists(run: Path) -> None:
    mine, theirs, pairs = ours(), decided(run), read(matches(run))
    known = {r["theirs"] for r in pairs}
    territory = {n for n, d in theirs.items() if d["decision"] == "territory"}
    for n in sorted(territory - known):
        print(f"matches.csv has no row for their territory {n!r}")
    a = defaultdict(set)
    b = defaultdict(set)
    for r in pairs:
        if r["ours"]:
            a[r["ours"]].add(r["theirs"])
        if r["theirs"]:
            b[r["theirs"]].add(r["ours"])
    own = [i for i in mine if "/" in i]
    lost = [i for i in own if not a[i] & territory]
    extra = [n for n in sorted(territory) if not any(o in mine for o in b[n])]
    print(f"ours without an ISO entry: {len(own)}, in both {len(own) - len(lost)} ({100 * (1 - len(lost) / len(own)):.1f}%)")
    print(f"theirs: {len(territory)}, in both {len(territory) - len(extra)} ({100 * (1 - len(extra) / max(1, len(territory))):.1f}%)")
    rows = [["ours", i, mine[i]["common_name"], "; ".join(sorted(a[i] - {""})),
             "; ".join(theirs[n]["because"] if n in theirs else "not decided" for n in sorted(a[i] - {""})) or "not found"] for i in lost]
    rows += [["theirs", n, "", "; ".join(sorted(b[n] - {""})), theirs[n]["because"]] for n in extra]
    write(output(run, "list_differences.csv"), ["only_in", "territory", "name", "counterpart", "reason_in_the_run"], rows)
    print(*rows, sep="\n")


def runs(run: Path, other: Path) -> None:
    """Uses inputs/<run>/matches_<other>.csv: <other>,<run>,note. ISO entries are in every set and are not counted."""
    a, b = (other.resolve().name.split("-")[0], run.resolve().name)
    pairs = read(HERE / "inputs" / b / f"matches_{a}.csv")
    iso = {(k, r[k]) for r in pairs if r["note"] == "ISO entry" for k in (a, b)}
    sets = {k: {n for n, d in decided(f).items() if d["decision"] == "territory" and (k, n) not in iso} for k, f in ((a, other), (b, run))}
    for k, name in ((a, other), (b, run)):
        for n in sorted(sets[k] - {r[k] for r in pairs}):
            print(f"the table has no row for {n!r} of {name.name}")
    rows = []
    for k, o, name in ((a, b, other.name), (b, a, run.name)):
        found = {r[k] for r in pairs if r[o] in sets[o] or (o, r[o]) in iso and r[o]}
        lost = sorted(sets[k] - found)
        print(f"{name}: {len(sets[k])} without an ISO entry, in both {len(sets[k]) - len(lost)} ({100 * (1 - len(lost) / len(sets[k])):.1f}%)")
        rows += [[name, n, "; ".join(sorted(r[o] for r in pairs if r[k] == n and r[o]))] for n in lost]
    write(output(run, f"differences_{a}.csv"), ["only_in", "territory", "counterpart"], rows)
    print(*rows, sep="\n")


def compare_set(run: Path) -> None:
    pairs = defaultdict(set)
    for r in read(matches(run)):
        if r["ours"] and r["theirs"]:
            pairs[r["ours"]].add(r["theirs"])
    new = {r["territory"]: r for r in read(run / "set/territories.csv")}
    # A disputed ISO entry may stand in the run under its code or under the name of its place.
    # If all its land stands under other names, its own row is empty and the pairs of the table hold.
    pairs.update({i: {i} for i in new if i in ours() and (float(new[i]["area_km2"] or 0) or i not in pairs)})
    single = {o: next(iter(t)) for o, t in pairs.items() if len(t) == 1 and next(iter(t)) in new}
    times = defaultdict(int)
    for t in single.values():
        times[t] += 1
    single = {o: t for o, t in single.items() if times[t] == 1}
    print(f"{len(ours())} of ours, {len(new)} of theirs, {len(single)} stand for the same land one to one")

    code = {o.split("/", 1)[-1]: o for o in ours()}
    a = {(r["region_id"], r["view"]): r["country"] for r in read(RELEASE / "views.csv")}
    b = {(r["territory"], r["state"]): r["belongs_to"] for r in read(run / "set/views.csv")}
    back, same, differ = {t: o for o, t in single.items()}, 0, []
    only = [0, 0]
    b = {(back[t], s): w for (t, s), w in b.items() if t in back}
    # An authority without an ISO code has a name of its own in each set; it is the holder of the same land.
    holder = {r["region_id"]: r["controller"] for r in ours().values()}
    same_party = {new[t]["holder"]: holder[o] for o, t in single.items()
                  if holder[o] and new[t]["holder"] and not (len(new[t]["holder"]) == 2 and new[t]["holder"].isupper())}
    b = {k: same_party.get(w, w) for k, w in b.items()}
    print("the same party under two names:", *(f"{x} = {y}" for x, y in sorted(same_party.items())))
    for key in sorted(set(a) | set(b)):
        if key[0] not in single:
            continue
        if key in a and key in b:
            if a[key] == b[key]:
                same += 1
            else:
                differ.append([*key, a[key], b[key]])
        else:
            only[key in b] += 1
    total = same + len(differ)
    print(f"views known to both: {total}, equal {same} ({100 * same / max(1, total):.1f}%); only ours {only[0]}, only theirs {only[1]}")
    write(output(run, "view_differences.csv"), ["region_id", "state", "ours", "theirs"], differ)

    size, rows = {r["region_id"]: float(r["area_km2"]) for r in read(RELEASE / "areas.csv")}, []
    for o, t in sorted(single.items()):
        x, y = size.get(o, 0), float(new[t]["area_km2"])
        rows.append([o, t, f"{x:.2f}", f"{y:.2f}", f"{100 * (y / x - 1):.1f}" if x else ""])
    off = [r for r in rows if not r[4] or abs(float(r[4])) > 100 * AREA_TOLERANCE]
    print(f"areas compared: {len(rows)}, within {100 * AREA_TOLERANCE:.0f}%: {len(rows) - len(off)} ({100 * (1 - len(off) / max(1, len(rows))):.1f}%)")
    write(output(run, "area_differences.csv"), ["ours", "theirs", "our_km2", "their_km2", "percent"], off)
    unknown = sorted({w for w in b.values()} - set(code) - set(a.values()))
    if unknown:
        print("names of holders that our edition does not use:", *unknown)


if __name__ == "__main__":
    {"propose": propose, "lists": lists, "runs": runs, "set": compare_set}[sys.argv[1]](*map(Path, sys.argv[2:]))
