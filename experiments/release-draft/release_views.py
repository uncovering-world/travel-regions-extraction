"""Whose each political territory is under each party's point of view, read from a release package the way a consumer
reads it: views.csv for a disputed territory (one with claimants), "unknown" where no row says; the territory's own
country for every other one, "none" where it has none."""
from __future__ import annotations

import csv
import json
from pathlib import Path


def by_party(release: Path) -> dict[str, dict[str, str]]:
    def rows(name: str) -> list[dict]:
        with (release / name).open(encoding="utf-8", newline="") as handle:
            return list(csv.DictReader(handle))
    parties = json.loads((release / "manifest.json").read_text(encoding="utf-8"))["parties"]
    known = {(v["region_id"], v["view"]): v["country"] for v in rows("views.csv")}
    return {r["region_id"]: {p: known.get((r["region_id"], p), "unknown") if r["claimants"] else r["country_code"] or "none"
                             for p in parties} for r in rows("regions.csv")}
