#!/usr/bin/env python3
"""Find or ask for an archived copy of every live page that facts.csv rests on, and note it in archived.csv.

Only pages that our own reader could open are asked for: a site that refuses programs is left alone. The work is done
by the functions of data/disputed-areas/archive_sources.py. Rows that are there stay; run it again for what failed.

    python3 data/entry-rules/archive_sources.py [--dry-run]
"""
from __future__ import annotations

import csv
import sys
import time
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "disputed-areas"))
import archive_sources as archive  # noqa: E402
from verify_quotes import page_text  # noqa: E402

TABLE = ROOT / "archived.csv"


def rows(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def main() -> int:
    done = {r["url"]: r["archived"] for r in rows(TABLE)}
    urls = sorted({f["source_url"] for f in rows(ROOT / "facts.csv")} - set(done))
    todo = [u for u in urls if not any(p.search(u) for p in archive.PINNED)]
    print(f"{len(todo)} live pages without an archived copy", flush=True)
    if "--dry-run" in sys.argv:
        print("\n".join(todo))
        return 0
    failed = []
    for n, url in enumerate(todo, 1):
        snapshot, why = None, ""
        try:
            if page_text(url) is None:
                why = "our reader could not open the page"
            else:
                snapshot = archive.recent_snapshot(url, date.today())
                if not snapshot:
                    time.sleep(archive.PAUSE)
                    snapshot = archive.save(url)
        except Exception as error:  # the archive refuses some sites and times out on others; report and go on
            why = f"{type(error).__name__}: {error}"
        if snapshot:
            done[url] = snapshot
            with TABLE.open("w", encoding="utf-8", newline="") as handle:
                w = csv.writer(handle, lineterminator="\n")
                w.writerow(["url", "archived"])
                w.writerows(sorted(done.items()))
        else:
            failed.append(url)
        print(f"[{n}/{len(todo)}] {'ok' if snapshot else 'FAILED ' + why} {url}", flush=True)
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
