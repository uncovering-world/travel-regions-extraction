#!/usr/bin/env python3
"""Build a release of the political territory set from the sources, every step in order.

    python experiments/release-draft/make.py --clean      # delete every derived file first, then build
    python experiments/release-draft/make.py              # build over what is there; the caches make it faster
    python experiments/release-draft/make.py --from render_map.py   # go on after a stop: this step's group and the rest
    python experiments/release-draft/make.py --tables     # after a change of facts that moves no border: minutes, not hours
    python experiments/release-draft/make.py --compare    # only compare what is on disk with the committed package

What goes in: the committed tables (facts, judgements) and what the steps download and check by sha256: GADM 4.1, World
Polygons 11.4, Natural Earth 5.1.2, UCDP 26.1, OpenStreetMap, OCHA's boundaries, ISO 3166-1, CLDR. docs/release-process.md
tells what a person or an agent does before this script, and what to do when a download fails.
What comes out: release/, the outputs/ of the steps, data/custom-geometries/*.geojson and the schema's sample. At the
end every derived file is compared with the committed one, byte by byte; added_land_D081.*, which is not in git, by the
hashes in the committed manifest. Exit code 1: something differs.

Needs Python 3.11 or later, requirements.txt, about 12 GB of disk and 8 GB of memory. GADM is read from $GADM_GPKG,
else from ../track-your-regions/deployment/gadm_410.gpkg, else downloaded into cache/ (GADM's terms: academic and other
non-commercial use, no redistribution).
"""
from __future__ import annotations

import argparse
import contextlib
import fcntl
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(REPO / "data"))
import download  # noqa: E402

RELEASE = HERE / "release"
GADM_URL = "https://geodata.ucdavis.edu/gadm/gadm4.1/gadm_410-gpkg.zip"
GADM_SHA256 = "5a85ef31541c85e12eed7eabfebe59c88c05881367101696d86abef56bfb4ec2"
D = "experiments/release-draft"
# Steps of one group do not depend on each other and run side by side.
STEPS = [
    ["experiments/stage1-world-draft/run.py"],                      # ISO 3166-1 and Natural Earth's points of view
    ["data/disputed-areas/build.py", "data/custom-geometries/build.py", "experiments/expedition-regions/run.py"],
    ["experiments/claim-activity/run.py", "experiments/stage1-list/run.py"],              # the list of territories
    ["experiments/gadm-binding/run.py", "experiments/outline-sources/run.py --items"],
    [f"{D}/build.py --first-pass"],
    [f"{D}/added_land_D081.py --workers @", f"{D}/overlaps_D078.py"],                    # the long one
    [f"{D}/build.py --first-pass"],
    [f"{D}/render_map.py"],
    [f"{D}/areas.py", f"{D}/export_viewer_data.py", f"{D}/check_cover.py", f"{D}/check_custom.py"],
    [f"{D}/check_countries.py", f"{D}/check_display.py"],
    [f"{D}/build.py"],                                              # the package itself, with every hash
    [f"{D}/sample.py", "experiments/stage1-list/to_facts.py"],       # the second compares its answers with the package
]
LAND = {"added_land_D081.py", "overlaps_D078.py", "render_map.py", "areas.py", "export_viewer_data.py", "check_cover.py",
        "check_custom.py", "check_countries.py", "check_display.py"}             # what --tables leaves out
OUTPUTS = ["experiments/stage1-world-draft/outputs", "experiments/claim-activity/outputs", "experiments/stage1-list/outputs",
           "experiments/expedition-regions/outputs", "data/custom-geometries/land", "schemas/political-territory-set/sample",
           "data/disputed-areas/pages"]
FILES = ["experiments/gadm-binding/outputs/bindings.csv", "experiments/gadm-binding/outputs/summary.json",
         "experiments/outline-sources/outputs/items.csv", "data/disputed-areas/registry.csv", "data/disputed-areas/REPORT.md",
         "data/custom-geometries/sources.csv"]


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1 << 22), b""):
            h.update(block)
    return h.hexdigest()


def git(*args: str) -> str:
    return subprocess.run(["git", *args], cwd=REPO, check=True, capture_output=True, text=True).stdout


def kept_geometries() -> set[str]:
    """Own geometries that build.py keeps as committed instead of drawing them again: they are inputs."""
    places = json.loads((REPO / "data" / "custom-geometries" / "sources.json").read_text(encoding="utf-8"))["places"]
    return {p["file"] for p in places if p["select"].get("kind") == "kept"}


def derived() -> list[str]:
    """Every committed file that this script writes."""
    keep = kept_geometries()
    out = git("ls-files", *OUTPUTS, *FILES, f"{D}/release").splitlines()
    out += [f for f in git("ls-files", "data/custom-geometries").splitlines()
            if f.count("/") == 2 and f.endswith(".geojson") and Path(f).name not in keep]
    return sorted(set(out))


def clean() -> None:
    for f in derived():
        (REPO / f).unlink(missing_ok=True)
    for name in ("added_land_D081.csv", "added_land_D081.geojson"):
        (RELEASE / name).unlink(missing_ok=True)
    (HERE / "cache" / "added_land_pieces.pkl").unlink(missing_ok=True)
    (HERE / "cache" / "gadm_row_areas.pickle").unlink(missing_ok=True)
    shutil.rmtree(HERE / "cache" / "map", ignore_errors=True)
    for d in OUTPUTS:                                         # some steps expect their folder
        (REPO / d).mkdir(parents=True, exist_ok=True)


def gadm() -> Path:
    path = Path(os.environ.get("GADM_GPKG", REPO.parent / "track-your-regions" / "deployment" / "gadm_410.gpkg"))
    if not path.exists():
        path = HERE / "cache" / "gadm_410.gpkg"
    if not path.exists():
        path.parent.mkdir(exist_ok=True)
        print(f"downloading GADM 4.1 (1.4 GB) from {GADM_URL}", flush=True)
        archive = path.with_suffix(".zip")
        download.save(GADM_URL, archive)
        with zipfile.ZipFile(archive) as z:
            z.extract("gadm_410.gpkg", path.parent)
        archive.unlink()
    if sha256(path) != GADM_SHA256:
        raise SystemExit(f"{path} is not the pinned file of GADM 4.1")
    return path


def run(step: str, env: dict, workers: int) -> float:
    t0 = time.time()
    log = HERE / "cache" / "make" / (step.split()[0].replace("/", "_") + ".log")
    log.parent.mkdir(parents=True, exist_ok=True)
    with log.open("w", encoding="utf-8") as out:
        code = subprocess.run([sys.executable, *step.replace("@", str(workers)).split()], cwd=REPO, env=env, stdout=out,
                              stderr=subprocess.STDOUT).returncode
    print(f"{'ok    ' if code == 0 else 'FAILED'} {time.time() - t0:6.0f} s  {step.split(' --workers')[0]}", flush=True)
    if code:
        print("\n".join(log.read_text(encoding="utf-8").splitlines()[-15:]))
        raise SystemExit(f"stopped; the whole log: {log}")
    return time.time() - t0


@contextlib.contextmanager
def turn(lock: Path | None):
    """Hold the lock file of a shared machine for one group of steps, so that others get their turn between groups."""
    if lock is None:
        yield
        return
    with lock.open("a") as handle:
        fcntl.flock(handle, fcntl.LOCK_EX)
        yield
    time.sleep(3)                # who waits for the lock wakes up now; without the pause the next group takes it first


def groups_from(script: str) -> list[list[str]]:
    """The groups of steps from the first one that runs this script."""
    for i, group in enumerate(STEPS):
        if any(Path(step.split()[0]).name == script for step in group):
            return STEPS[i:]
    raise SystemExit(f"no step runs {script}")


def land_moved() -> list[str]:
    """What --tables must not pass over: the built files that say which land a territory has, where they left the committed ones."""
    return git("diff", "--name-only", "HEAD", "--", f"{D}/release/membership.csv", f"{D}/release/geometry",
               "data/custom-geometries/land", "data/custom-geometries/*.geojson").splitlines()


def compare() -> int:
    files = derived()
    differ = [f for f in files if not (REPO / f).exists()
              or git("hash-object", f).strip() != git("rev-parse", f"HEAD:{f}").strip()]
    new = git("ls-files", "--others", "--exclude-standard", *OUTPUTS, f"{D}/release", "data/custom-geometries").splitlines()
    pinned = json.loads(git("show", f"HEAD:{D}/release/manifest.json"))["added_land"]
    for name, want in ((pinned["file"], pinned["sha256"]), (pinned["table"], pinned["table_sha256"])):
        files.append(name)
        if not (RELEASE / name).exists() or sha256(RELEASE / name) != want:
            differ.append(f"{D}/release/{name} (against the committed manifest)")
    print(f"{len(files) - len(differ)} of {len(files)} derived files are byte for byte the committed ones")
    for f in differ:
        print("  differs:", f)
    for f in new:
        print("  not in git:", f)
    return 1 if differ or new else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--clean", action="store_true", help="delete every derived file and cache first")
    ap.add_argument("--compare", action="store_true", help="build nothing, only compare")
    ap.add_argument("--tables", action="store_true", help="leave out the land and the map; stops if the change moved a border")
    ap.add_argument("--from", dest="start", metavar="SCRIPT", help="go on after a stop: begin with the first group of "
                    "steps that runs this script; what the steps before it wrote is taken as it is")
    ap.add_argument("--workers", type=int, default=6, help="processes of the added-land step, about 1 GB of memory each")
    ap.add_argument("--lock", type=Path, help="lock file (flock) to hold during each group of steps, on a shared machine")
    args = ap.parse_args()
    if args.compare:
        return compare()
    if args.start and args.clean:
        ap.error("--from goes on with what is there, --clean deletes it")
    steps = groups_from(args.start) if args.start else STEPS
    if args.tables:
        if args.clean:
            ap.error("--clean deletes the land, --tables does not build it")
        steps = [kept for group in steps if (kept := [s for s in group if Path(s.split()[0]).name not in LAND])]
    t0 = time.time()
    env = {**os.environ, "GADM_GPKG": str(gadm()), "PYTHONPATH": str(REPO / "src")}
    if args.clean:
        clean()
    for group in steps:
        with turn(args.lock), ThreadPoolExecutor(len(group)) as pool:
            list(pool.map(lambda s: run(s, env, args.workers), group))
        if args.tables and any("--first-pass" in s for s in group) and (moved := land_moved()):
            print("this change moved land, or a territory came or went: run `make package`. (Did you only take back a change that "
                  "was committed? Commit, then `git diff <the commit before it> -- " + D + "/release`: nothing there, nothing to "
                  "build.) Changed:", *moved[:10], sep="\n  ")
            return 1
    print(f"built in {(time.time() - t0) / 60:.0f} min")
    return compare()


if __name__ == "__main__":
    sys.exit(main())
