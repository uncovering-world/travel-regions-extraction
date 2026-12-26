"""Whose land the project's own outlines are, given the territories of the set.

data/custom-geometries/sources.csv says for which place an outline was made and from whose land it is taken. A place
that is no territory (its claim is not kept up, its entry rule concerns a few states only) has no land of its own: it
lies in the country that holds it. So its outline goes with that country, and an outline that was taken from it is
taken from that country. An outline with nobody left to take land from says nothing and is left out.
"""
from __future__ import annotations


def country_of(place: str, attribution: dict[str, dict], census: dict[str, dict]) -> str:
    """The ISO entry in which a place lies that is no territory."""
    code = attribution.get(place, {}).get("code") or census.get(place.removeprefix("rule/"), {}).get("iso_code", "")
    if not code:
        raise SystemExit(f"{place} is no territory, and inputs/attribution.csv does not say in which country it lies")
    return code


def resolve(rows: list[dict], territories: set[str], attribution: dict[str, dict], census: dict[str, dict]) -> list[dict]:
    """The rows of sources.csv with every place that is no territory replaced by the country it lies in."""
    def land(place: str) -> str:
        return place if place in territories or "/" not in place else country_of(place, attribution, census)

    found = []
    for r in rows:
        named = r["donors"].replace(";", " ").split()
        region = land(r["region"])
        if region == r["region"] and named == [land(d) for d in named]:
            found.append(r)
            continue
        donors = [d for d in dict.fromkeys(map(land, named)) if d != region]
        if named and not donors:
            continue
        pairs = [tuple(map(land, p.split(">"))) for p in (r.get("remnants_to") or "").split()]
        found.append({**r, "region": region, "donors": " ".join(donors),
                      "remnants_to": " ".join(f"{a}>{b}" for a, b in pairs if a != b)})
    return found
