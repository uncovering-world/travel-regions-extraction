#!/usr/bin/env python3
"""Run 4: compare only the disputed part with our edition, without the steps 7 and 8.

    python3 experiments/from-nothing/compare_disputed.py RUN

Reads inputs/<run>/matches.csv (`ours,theirs,note`; a person made it) and writes outputs/<run>/list_differences.csv and
view_differences.csv. Ours: the territories without an ISO entry whose `basis` is not `entry rule`. Theirs: the
territories of decided.csv that are not the land of an ISO entry (note `ISO entry`). One of theirs that is in our
edition because of an entry rule counts as found: we have the territory.
"""
import csv
import importlib.util
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from compare import RELEASE, decided, matches, output, ours, read, write  # noqa: E402


def load(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main(run: Path) -> None:
    mine, theirs, pairs = ours(), decided(run), read(matches(run))
    first = [i for i, r in mine.items() if "/" in i and r["basis"] != "entry rule"]
    territory = {n for n, d in theirs.items() if d["decision"] == "territory"}
    iso = {r["theirs"] for r in pairs if r["note"] == "ISO entry"}
    a, b = defaultdict(set), defaultdict(set)
    for r in pairs:
        if r["ours"]:
            a[r["ours"]].add(r["theirs"])
        if r["theirs"]:
            b[r["theirs"]].add(r["ours"])
    for n in sorted(territory - set(b)):
        print("matches.csv has no row for", n)
    for i in sorted(set(first) - set(a)):
        print("matches.csv has no row for ours", i)
    lost = [i for i in first if not a[i] & territory]
    own = sorted(territory - iso)
    extra = [n for n in own if not any(o in mine for o in b[n])]
    print(f"ours, first group: {len(first)}, in both {len(first) - len(lost)} ({100 * (1 - len(lost) / len(first)):.1f}%)")
    print(f"theirs without an ISO entry: {len(own)}, in both {len(own) - len(extra)} ({100 * (1 - len(extra) / len(own)):.1f}%)")
    rows = [["ours", i, mine[i]["common_name"], "; ".join(sorted(a[i] - {""})),
             "; ".join(theirs[n]["because"] for n in sorted(a[i] - {""})) or "not found"] for i in lost]
    rows += [["theirs", n, "", "", theirs[n]["because"]] for n in extra]
    write(output(run, "list_differences.csv"), ["only_in", "territory", "name", "counterpart", "reason_in_the_run"], rows)

    build = load(run / "process/8-build.py", "build8")
    facts, _ = load(run / "process/4-decide.py", "decide4").load(str(run / "facts.csv"))
    countries = [r["code"] for r in read(run / "countries.csv")]
    recognition = {(r["entity"], r["state"]): r["answer"] for r in read(run / "recognition.csv")}
    members, votes, latest = {s for _, s in recognition}, defaultdict(dict), defaultdict(str)
    table = read(run / "votes.csv")
    for r in table:
        latest[r["place"]] = max(latest[r["place"]], r["date"])
    for r in table:
        if r["vote"] == "yes" and r["date"] == latest[r["place"]]:
            votes[r["place"]][r["state"]] = r["owner"]
    entry = {r["place"]: r["to"] for r in read(run / "land.csv") if r["source"] == "entry"}
    known, same, differ, only, places = defaultdict(dict), 0, [], [0, 0], []
    for r in read(RELEASE / "views.csv"):
        known[r["region_id"]][r["view"]] = r["country"]
    single = [(o, next(iter(t))) for o, t in a.items() if len(t) == 1 and next(iter(t)) in territory]
    for o, t in single:
        if len({x for x in b[t] if x}) != 1:
            continue
        f = facts[t]
        holder = (f.get("holder") or [""])[0]
        holder = "" if holder in ("none", "split", "unknown") else holder
        claimants, owner = build.one_of(f, "claimants"), (build.one_of(f, "owner") or [""])[0]
        new = {}
        if set(claimants) - {holder} and not (owner in countries and owner != holder):
            for s in sorted(set(countries) | members):
                whose, _ = build.view(s, holder, claimants, entry.get(t, ""), recognition, votes[t], countries, members)
                if whose:
                    new[s] = whose
        # an authority without an ISO code has a name of its own in each set
        party = {holder: mine[o]["controller"]} if holder and not (len(holder) == 2 and holder.isupper()) else {}
        places.append(o)
        for s in set(new) | set(known[o]):
            if s in new and s in known[o]:
                x, y = known[o][s], party.get(new[s], new[s])
                if x == y:
                    same += 1
                else:
                    differ.append([o, s, x, y])
            else:
                only[s in new] += 1
                if "-v" in sys.argv:
                    print("only", "theirs" if s in new else "ours", o, s, new.get(s) or known[o].get(s))
    total = same + len(differ)
    print(f"views, {len(places)} places one to one: known to both {total}, equal {same} ({100 * same / max(1, total):.1f}%); "
          f"only ours {only[0]}, only theirs {only[1]}")
    write(output(run, "view_differences.csv"), ["region_id", "state", "ours", "theirs"], sorted(differ))


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve())
