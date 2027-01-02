#!/usr/bin/env python3
"""Release an edition of the political territory set: four commands, in this order.

    python tools/release.py clean DIR         clone the repository into DIR and build everything there from nothing (hours)
    python tools/release.py mark 2026         name the edition, set its status to "release", rebuild what says so; then commit
    python tools/release.py pack DIR          every check, the report, and the files of the release in dist/<tag>/
    python tools/release.py publish DIR       the same, then the tag and the release on GitHub. Only after the owner's word

`pack` changes nothing outside dist/ and tools/report/out/. It stops when the tree has changes, when the package is not the
one that DIR built from nothing, when a check fails, or when the page docs/releases/<edition>.md still calls itself a
candidate. `publish` is the only command that somebody else sees; what it made public cannot be called back.

Needs $GADM_GPKG or GADM where make.py looks for it, Node.js and Chrome for the try-out of the report, and for `publish`
the GitHub program `gh`, signed in.
"""
import datetime
import hashlib
import json
import os
import re
import subprocess
import sys
import zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
PY = sys.executable
PACKAGE = "experiments/release-draft/release"
BUILD = REPO / "experiments/release-draft/build.py"
GITHUB = "uncovering-world/travel-regions-extraction"
NAMED = {"release", "status", "correspondence"}             # what `mark` changes in the manifest, and nothing else
SHARED_LOCK = Path.home() / ".cache/tyr-heavy.lock"
LINE = re.compile(r'"release": "([^"]+)", "status": "([^"]+)"')


def run(*command, cwd=REPO, **more):
    return subprocess.run([str(c) for c in command], cwd=cwd, check=True, text=True, **more)


def git(*args, cwd=REPO):
    return run("git", *args, cwd=cwd, capture_output=True).stdout.strip()


def manifest(root=REPO):
    return json.loads((root / PACKAGE / "manifest.json").read_text(encoding="utf-8"))


def tag_of(edition):
    return f"political-territory-set-{edition}"


def clean(folder):
    """A build from nothing of the commit that is here now."""
    if folder.exists():
        sys.exit(f"{folder} exists: a build from nothing begins in a new folder")
    if git("status", "--porcelain"):
        sys.exit("commit first: the clone has only what is committed")
    if "changed_since_full_run" in (REPO / "experiments/release-draft/release/added_land_D081.json").read_text():
        sys.exit("the added land comes from a partial run (--changed), which a full one does not repeat byte for byte: "
                 "run experiments/release-draft/added_land_D081.py whole, then build.py and sample.py, and commit")
    run("git", "clone", "-q", REPO, folder)
    lock = ["--lock", SHARED_LOCK] if SHARED_LOCK.exists() else []
    gadm = os.environ.get("GADM_GPKG") or REPO.parent / "track-your-regions/deployment/gadm_410.gpkg"
    env = {**os.environ, **({"GADM_GPKG": str(Path(gadm).resolve())} if Path(gadm).exists() else {})}
    run("make", "from-scratch", "ARGS=" + " ".join(map(str, ["--workers", 4, *lock])), cwd=folder, env=env)


def mark(edition):
    """Name the edition and say that it is a release, in the build, the package and the page."""
    page = REPO / f"docs/releases/{edition}.md"
    text, n = re.subn(r"^\*\*Release candidate\..*$", f"**Released on {datetime.date.today().isoformat()}**, tag `{tag_of(edition)}`.",
                      page.read_text(encoding="utf-8"), count=1, flags=re.M)
    if n != 1:
        sys.exit(f"{page} has no line that begins with **Release candidate.")
    source, n = LINE.subn(f'"release": "{edition}", "status": "release"', BUILD.read_text(encoding="utf-8"))
    if n != 1:
        sys.exit("build.py does not name the edition in one place")
    if not manifest()["cutoff"].startswith(edition):
        sys.exit(f"the package describes {manifest()['cutoff']}, not {edition}")
    BUILD.write_text(source, encoding="utf-8")
    page.write_text(text, encoding="utf-8")
    run(PY, BUILD)
    run(PY, "experiments/release-draft/sample.py")
    print("now look at `git diff`, commit and push; then `pack`")


def same_as_clean(folder):
    """The package is, byte for byte, the one built from nothing; only the edition's name and status may differ."""
    if subprocess.run([PY, "experiments/release-draft/make.py", "--compare"], cwd=folder).returncode:
        sys.exit(f"the build from nothing in {folder} did not give what was committed there")
    run("git", "merge-base", "--is-ancestor", git("rev-parse", "HEAD", cwd=folder), "HEAD")
    here, there = (set(git("ls-files", PACKAGE, cwd=root).splitlines()) for root in (REPO, folder))
    differ = sorted(here ^ there) + [f for f in sorted(here & there) if not f.endswith("/manifest.json")
                                     and (REPO / f).read_bytes() != (folder / f).read_bytes()]
    a, b = manifest(), manifest(folder)
    differ += [f"manifest: {k}" for k in sorted(a.keys() | b.keys()) if k not in NAMED and a.get(k) != b.get(k)]
    if differ:
        sys.exit("not the package that was built from nothing:\n  " + "\n  ".join(differ[:20]))
    print(f"{len(here)} files of the package are the ones built from nothing")


def notes(edition):
    """The page of the edition, with links that work outside the repository."""
    at = REPO / "docs/releases"
    text = (at / f"{edition}.md").read_text(encoding="utf-8")
    if "Release candidate" in text or "Not released" in text:
        sys.exit("the page of the edition still calls it a candidate")

    def whole(m):
        picture, label, target = m.groups()
        if re.match(r"https?:|#", target):
            return m.group(0)
        path, _, part = target.partition("#")
        file = (at / path).resolve().relative_to(REPO)
        if not (REPO / file).exists():
            sys.exit(f"the page links to {target}, which is not there")
        base = f"https://raw.githubusercontent.com/{GITHUB}" if picture else f"https://github.com/{GITHUB}/{'tree' if (REPO / file).is_dir() else 'blob'}"
        return f"{picture}[{label}]({base}/{tag_of(edition)}/{file}{'#' + part if part else ''})"
    text = re.sub(r"(!?)\[([^\]]*)\]\(([^)\s]+)\)", whole, text)
    return re.sub(r"\A# .*\n+", "", text)


def pack(folder):
    edition, status = manifest()["release"], manifest()["status"]
    if status != "release":
        sys.exit("the package says that it is a draft: `mark` first")
    if git("status", "--porcelain"):
        sys.exit("the tree has changes: commit them first")
    text = notes(edition)
    same_as_clean(folder)
    run(PY, "tools/check_all.py", "--map")
    run(PY, "tools/report/build.py")
    run("node", "tools/report/look.mjs")
    out = REPO / "dist" / tag_of(edition)
    out.mkdir(parents=True, exist_ok=True)
    package, report = out / f"{tag_of(edition)}.zip", out / f"report-{edition}.html"
    with zipfile.ZipFile(package, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:      # only what is in git: no shape of GADM
        for f in git("ls-files", PACKAGE).splitlines():
            z.write(REPO / f, f"{tag_of(edition)}/{Path(f).relative_to(PACKAGE)}")
        z.write(REPO / "schemas/political-territory-set/README.md", f"{tag_of(edition)}/README.md")
        z.write(REPO / "schemas/political-territory-set/datapackage.json", f"{tag_of(edition)}/datapackage.json")
        z.write(REPO / "process/rules.md", f"{tag_of(edition)}/rules.md")
    report.write_bytes((REPO / "tools/report/out/report.html").read_bytes())
    sums = out / "SHA256SUMS"
    sums.write_text("".join(f"{hashlib.sha256(f.read_bytes()).hexdigest()}  {f.name}\n" for f in (package, report)))
    (out / "notes.md").write_text(text, encoding="utf-8")
    for f in (package, report, sums):
        print(f"{f.relative_to(REPO)}: {f.stat().st_size / 1e6:.1f} MB")
    return edition, [package, report, sums], out / "notes.md"


def publish(folder):
    run("git", "fetch", "-q", "origin", "main", "--tags")
    if git("rev-parse", "HEAD") != git("rev-parse", "origin/main"):
        sys.exit("push first: the release stands on a commit that everybody sees")
    edition, files, text = pack(folder)
    tag = tag_of(edition)
    if not git("tag", "--list", tag):
        run("git", "tag", "-a", tag, "-m", f"Political territory set, {edition} edition")
    elif git("rev-list", "-n1", tag) != git("rev-parse", "HEAD"):        # the same commit: a stopped publish goes on
        sys.exit(f"{tag} exists on another commit: an edition is released once")
    run("git", "push", "origin", tag)
    run("gh", "release", "create", tag, *files, "--repo", GITHUB, "--verify-tag",
        "--title", f"Political territory set, {edition} edition", "--notes-file", text)


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("clean", "mark", "pack", "publish"):
        sys.exit(__doc__)
    what, arg = sys.argv[1:]
    {"clean": clean, "pack": pack, "publish": publish}.get(what, mark)(arg if what == "mark" else Path(arg).resolve())
