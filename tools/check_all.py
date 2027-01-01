#!/usr/bin/env python3
"""Every check of the package that needs neither a download nor the consumer's catalogue, side by side, in one table.

    python tools/check_all.py          about half a minute; exit code 1 if one fails
    python tools/check_all.py --map    also the drawn map (needs GADM and a map drawn by render_map.py)

Writes tools/report/out/checks.json, which the report shows. What these checks cannot see, and who looks at it, stands in
docs/release-process.md, "Check".
"""
import json
import os
import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
PY = sys.executable
CHECKS = [   # what it answers, the command
    ("the program does what its tests say", [PY, "-m", "pytest", "-q"]),
    ("the package fits its schema", [PY, "experiments/release-draft/check_package.py"]),
    ("every quote of the register stands on its page", [PY, "data/disputed-areas/verify_quotes.py"]),
    ("every statement of a state is complete", [PY, "data/state-positions/check.py"]),
    ("recognitions and votes are the ones of the pinned pages", [PY, "data/state-positions/collect.py", "--check"]),
    ("our outlines come out the same from their sources", [PY, "data/custom-geometries/build.py", "--check"]),
    ("the package was built from the tables that are here", [PY, "tools/check_all.py", "--inputs"]),
    ("the old experiments are untouched", [PY, "experiments/q001/validate.py"]),
    ("the strict core still decides as it did", [PY, "-m", "ctr_evaluator", "validate-fixtures"]),
    ("the pilot of sources is untouched", [PY, "experiments/source-pilot/validate.py"]),
    ("no stray white space", ["git", "diff", "--check", "HEAD"]),
]
# These three only list what they find; whether a finding is an error or a fact is for eyes to say (release-process, "Check").
MAP = [
    ("land of GADM that no territory has", [PY, "experiments/release-draft/check_cover.py"]),
    ("our outlines that overlap", [PY, "experiments/release-draft/check_custom.py"]),
    ("crumbs, slits and slivers on the drawn map", [PY, "experiments/release-draft/check_display.py"]),
]


def inputs():
    """The hashes the manifest keeps of the tables the package was built from, against the tables."""
    import hashlib
    kept = json.loads((REPO / "experiments/release-draft/release/manifest.json").read_text(encoding="utf-8"))["inputs"]
    rows = kept.items() if isinstance(kept, dict) else [(r.get("path") or r.get("file"), r["sha256"]) for r in kept]
    old = [p for p, h in rows if (REPO / p).exists() and hashlib.sha256((REPO / p).read_bytes()).hexdigest() != (h["sha256"] if isinstance(h, dict) else h)]
    print(f"changed since the build: {old}" if old else f"{len(list(rows))} inputs as built")
    return 1 if old else 0


def one(check):
    begun = time.time()
    env = {**os.environ, "PYTHONPATH": str(REPO / "src")}
    r = subprocess.run(check[1], cwd=REPO, env=env, capture_output=True, text=True)
    lines = [x.replace(f"{REPO}/", "") for x in (r.stdout + "\n" + r.stderr).splitlines() if x.strip()]
    return {"check": check[0], "ok": r.returncode == 0, "last": lines[-1][:200] if lines else "", "seconds": round(time.time() - begun, 1), "all": lines}


def findings(d):
    """How many things a check of the map leaves to look at."""
    text = "\n".join(d["all"])
    if "no territory" in d["check"]:
        return text.count('"kind": "none"')
    if "overlap" in d["check"]:
        return text.count("'resolved': \"no")
    return text.count("{'check': ")


def main():
    with ThreadPoolExecutor(4) as pool:
        done = list(pool.map(one, CHECKS + (MAP if "--map" in sys.argv else [])))
    for d in done:
        if d["check"] in [m[0] for m in MAP] and d["ok"]:
            d["look"] = findings(d)
            d["last"] = f"{d['look']} findings to look at"
        print(f"{'FAILS' if not d['ok'] else 'look ' if d.get('look') else 'ok   '} {d['check']:58} {d['last'][:110]}")
        if not d["ok"]:
            print(*("        " + x for x in d["all"][-15:]), sep="\n")
    text = "\n".join(x for d in done for x in d["all"])
    number = lambda pattern: int(m[1]) if (m := re.search(pattern, text)) else 0
    clean = not subprocess.run(["git", "status", "--porcelain", "--untracked-files=no"], cwd=REPO, capture_output=True, text=True).stdout
    commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=REPO, capture_output=True, text=True).stdout.strip()
    out = REPO / "tools/report/out/checks.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps({"commit": commit, "clean": clean, "tests": number(r"(\d+) passed"), "quotes": number(r"(\d+) found"),
                               "checks": [{k: d[k] for k in ("check", "ok", "last", "look") if k in d} for d in done]}, indent=1) + "\n", encoding="utf-8")
    bad = [d for d in done if not d["ok"]]
    look = sum(d.get("look", 0) for d in done)
    print(f"{len(done) - len(bad)} of {len(done)} checks end without an error" + (f"; {look} findings of the map to look at" if look else "") + ("" if clean else "; the tree has changes that are not committed"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(inputs() if sys.argv[1:] == ["--inputs"] else main())
