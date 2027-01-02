#!/usr/bin/env python3
"""Takes what ERP needs out of a cut of OpenStreetMap: cache/osm_<country>.json for erp.py. (c) OpenStreetMap contributors, ODbL.

    python3 experiments/travel-canon/osm_points.py <cut.osm.pbf> it th      # boxes of bases.BOX

  points   [kind, tag, level, lon, lat]: worship (religion or "christian/<denomination>"), food (cuisine), night, beach, view, beds,
           hub (3 international airport, 2 airport with an IATA code, 1 station, bus station, ferry terminal)
  ferries  {"at": [[lon, lat], ...], "ways": [[from, to, hours], ...], "ends": [...]}: every stretch of a
           ferry line, so lines that meet at sea join; a ferry is boarded only where a line ends

A way counts at the middle of its box. The cut keeps the members of relations; a place drawn as a relation counts at the first
of its ways. Only the eight working countries have a box: the control countries stay closed (#42)."""
import json
import math
import re
import sys
from collections import Counter
from pathlib import Path

import osmium

from bases import BOX

HERE = Path(__file__).resolve().parent
SPEED = 30                                                                     # km/h, a ferry without a known duration


def kinds(t):
    a = t.get("amenity")
    if a == "place_of_worship":
        faith = (t.get("religion") or "").strip().lower()
        yield "worship", f"christian/{t.get('denomination', '').strip().lower()}" if faith == "christian" else faith, 0
    if a == "restaurant":
        yield "food", (t.get("cuisine") or "").lower(), 0
    if a in ("bar", "pub", "nightclub"):
        yield "night", "", 0
    if t.get("natural") == "beach" or t.get("leisure") == "beach_resort":
        yield "beach", "", 0
    if t.get("tourism") == "viewpoint":
        yield "view", "", 0
    if t.get("tourism") in ("hotel", "hostel", "guest_house", "motel", "resort"):
        yield "beds", "", 0
    if t.get("aeroway") == "aerodrome" and t.get("iata"):
        wide = "international" in (t.get("aerodrome"), t.get("aerodrome:type")) or "international" in (t.get("name:en") or t.get("name") or "").lower()
        yield "hub", t["iata"], 3 if wide else 2
    if (t.get("railway") == "station" and t.get("station") not in ("subway", "light_rail", "monorail", "funicular")) or a in ("bus_station", "ferry_terminal"):
        yield "hub", "", 1


def hours(text):
    m = re.fullmatch(r"(?:PT)?(\d+)(?::|H)(\d+)(?:M|:\d+)?", text or "")
    return int(m[1]) + int(m[2]) / 60 if m else int(m[1]) / 60 if (m := re.fullmatch(r"(?:PT)?(\d+)M?", text or "")) else None


def km(a, b):
    return math.hypot((a[1] - b[1]) * 111.2, (a[0] - b[0]) * 111.3 * math.cos(math.radians((a[1] + b[1]) / 2)))


def main(path, names):
    out = {n: {"points": [], "at": [], "ways": [], "ends": set()} for n in names}
    number = {n: {} for n in names}

    def put(x, y, what):
        for n in names:
            west, east, south, north, _ = BOX[n]
            if west <= x <= east and south <= y <= north:
                out[n]["points"] += [[*w, round(x, 5), round(y, 5)] for w in what]

    wanted, lines = {}, {}
    for o in osmium.FileProcessor(path, osmium.osm.RELATION):
        t = dict(o.tags)
        ways = [m.ref for m in o.members if m.type == "w"]
        if t.get("route") == "ferry":
            lines |= {w: t.get("duration") if len(ways) == 1 else None for w in ways}
        elif ways and (what := list(kinds(t))):
            wanted.setdefault(ways[0], []).extend(what)
    for o in osmium.FileProcessor(path, osmium.osm.NODE | osmium.osm.WAY).with_locations():
        if o.is_node():
            if len(o.tags) and (what := list(kinds(dict(o.tags)))):
                put(o.location.lon, o.location.lat, what)
            continue
        t = dict(o.tags)
        ferry = t.get("route") == "ferry" or o.id in lines
        what = list(kinds(t)) + wanted.get(o.id, [])
        if not ferry and not what:
            continue
        at = [(p.ref, p.location.lon, p.location.lat) for p in o.nodes if p.location.valid()]
        if what and at:
            x, y = [p[1] for p in at], [p[2] for p in at]
            put((min(x) + max(x)) / 2, (min(y) + max(y)) / 2, what)
        if ferry and len(at) > 1:
            far = sum(km(a[1:], b[1:]) for a, b in zip(at, at[1:]))
            long = hours(t.get("duration") or lines.get(o.id))
            speed = far / long if long and 5 <= far / long <= 90 else SPEED
            for n in names:
                west, east, south, north, _ = BOX[n]
                if not all(west <= x <= east and south <= y <= north for _, x, y in at):
                    continue
                for ref, x, y in at:
                    if ref not in number[n]:
                        number[n][ref] = len(out[n]["at"])
                        out[n]["at"].append([round(x, 5), round(y, 5)])
                out[n]["ends"] |= {number[n][at[0][0]], number[n][at[-1][0]]}
                out[n]["ways"] += [[number[n][a[0]], number[n][b[0]], round(km(a[1:], b[1:]) / speed, 5)] for a, b in zip(at, at[1:])]
    for n, r in out.items():
        r = {"points": r["points"], "ferries": {"at": r["at"], "ways": r["ways"], "ends": sorted(r["ends"])}}
        (HERE / f"cache/osm_{n}.json").write_text(json.dumps(r, ensure_ascii=False))
        print(n, dict(Counter(p[0] for p in r["points"])), "ferry stretches", len(r["ferries"]["ways"]))
        print("   ", Counter(p[1].split("/")[0] for p in r["points"] if p[0] == "worship").most_common(8))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
