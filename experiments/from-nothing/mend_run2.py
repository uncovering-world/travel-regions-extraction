#!/usr/bin/env python3
"""Run 2, mended: the answers on which both readers of rounds 5 to 7 agree take the place of run 2's own.

    python3 experiments/from-nothing/mend_run2.py ~/.cache/ctr-from-nothing/run2 ~/.cache/ctr-from-nothing/run2-mended

Field by field, the rounds in their order, so a later agreement replaces an earlier one. Where the readers differ, what
stood before stays. `act` has several rows for a place: the readers agree if the same claimants acted in two or more of
the last ten years, and on `since` if both years lie before that of the edition; then the rows of reader A are taken. A place that only the rounds have (Labuan) is not added,
because run 2 did not find it. Writes facts.csv and decided.csv (by process/4-decide.py), and prints what became other.
"""
import csv
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
DAY = "2026-12-27"
HEAD = ["place", "field", "value", "source_url", "quote", "doubt"]


def read(path: Path) -> list[dict]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def table(path: Path) -> dict:
    out = defaultdict(list)
    for r in read(path):
        out[r["place"], r["field"]].append(r)
    return out


def answer(field: str, rows: list[dict]):
    if field == "since":          # only this matters to 4-decide.py: in force before the year of the edition, or not
        return ["before" if (y := re.search(r"\d{4}", r["value"])) and y.group() < DAY[:4] else r["value"] for r in rows]
    if field != "act":
        return [" ".join(sorted(r["value"].split())) for r in rows]
    years = defaultdict(set)
    for r in rows:
        who, day = r["value"].rsplit(" ", 1)
        if int(day[:4]) > int(DAY[:4]) - 10:
            years[who].add(day[:4])
    return sorted(w for w, y in years.items() if len(y) >= 2)


def main() -> None:
    run, target = (Path(a).expanduser() for a in sys.argv[1:3])
    facts = table(run / "facts.csv")
    asked = {p for p, _ in facts}
    changed = []
    for n in (5, 6, 7):
        a, b = (table(REPO / f"experiments/rule-agreement/answers/round{n}_{x}.csv") for x in "ab")
        for key in sorted(set(a) | set(b)):
            if key[0] not in asked or key[1] == "area_km2":
                continue
            if answer(key[1], a.get(key, [])) != answer(key[1], b.get(key, [])) or not a.get(key):
                continue
            before = answer(key[1], facts.get(key, []))
            if before != answer(key[1], a[key]):
                changed.append((n, *key, before, answer(key[1], a[key])))
            facts[key] = a[key]
    target.mkdir(parents=True, exist_ok=True)
    with (target / "facts.csv").open("w", encoding="utf-8", newline="") as handle:
        w = csv.DictWriter(handle, HEAD, lineterminator="\n", extrasaction="ignore")
        w.writeheader()
        for key in sorted(facts, key=lambda k: k[0]):
            w.writerows(facts[key])
    done = subprocess.run([sys.executable, REPO / "process/4-decide.py", target / "facts.csv", "--day", DAY],
                          capture_output=True, text=True)
    print(done.stderr[-1500:], file=sys.stderr)
    done.check_returncode()
    (target / "decided.csv").write_text(done.stdout, encoding="utf-8")
    old, new = ({r["place"]: r["decision"] for r in read(d / "decided.csv")} for d in (run, target))
    print(len(changed), "answers became other")
    for p in new:
        if new[p] != old.get(p):
            print(f"{p}: {old.get(p)} -> {new[p]}")
    print(sum(d == "territory" for d in new.values()), "territories, before", sum(d == "territory" for d in old.values()))


if __name__ == "__main__":
    main()
