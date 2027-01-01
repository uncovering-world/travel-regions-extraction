#!/usr/bin/env python3
"""Rebuild the canon's own geometries from the pinned inputs listed in sources.json.

Every place in sources.json names one input and the features of it that draw the place. The input is downloaded
into cache/ (gitignored) and checked against its pinned sha256; the selected features are written to the place's
GeoJSON file unmodified, except that several source features of one place are merged by a plain union, and that an
OpenStreetMap relation is assembled from its member ways (outer rings minus inner rings). An input of kind
"document-points" is a committed transcription (documents/) of the boundary points a cited document lists: its ring
is drawn with straight lines between the points, edges the document runs along a river follow a pinned OpenStreetMap
river line, and the areas the document excludes are cut out. A place whose land is divided by a line of control
(D066) is written as that line, from the member ways of a pinned OSM relation with both ends prolonged a little,
and a point on the holder's side; the consumer splits the donors' units by the line and keeps the side with the point. A place may also take only the
parts of a source feature that contain given points (an exclave inside a country polygon), or the intersection of
its source feature with a polygon of another pinned input (an island's coastline and the country it belongs to). All inputs are already in
WGS84 longitude/latitude, so nothing is reprojected. No geometry is clipped here: the clip to the substrate (GADM)
units of each place's donor regions is expressed in the release's membership and done by the consumer (D062).
Files marked "kept" are not rebuilt; only their sha256 is checked.

The script also writes sources.csv, the readable table of sources.json.

Needs shapely (2.x). Run from anywhere:
    python3 data/custom-geometries/build.py            # build and write the files
    python3 data/custom-geometries/build.py --check    # build in memory and compare with the files on disk

Environment:
    CTR_WORLDPOLYGONS_GPKG  path to an existing copy of WorldPolygons11_4.gpkg (3.5 GB); it is verified by sha256
                            and used instead of extracting it from the publisher's 2.4 GB zip by range requests.
"""
import argparse
import csv
import hashlib
import io
import json
import os
import sqlite3
import struct
import sys
import time
import urllib.parse
import urllib.request
import zipfile
import zlib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import download  # noqa: E402

from shapely import make_valid, wkb
from shapely import clip_by_rect
from shapely.geometry import LineString, Point, Polygon, box as shapely_box, mapping, shape
from shapely.ops import linemerge, polygonize, substring, unary_union

HERE = Path(__file__).resolve().parent
CACHE = HERE / "cache"
USER_AGENT = "travel-regions-extraction custom-geometries build (https://github.com/uncovering-world/travel-regions-extraction)"
CSV_COLUMNS = ["place", "region", "donors", "remnants_to", "rank", "whose_line", "publisher", "source_url", "version_or_date",
               "feature_id", "licence", "file", "notes"]


# ---------------------------------------------------------------- downloads


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1 << 22), b""):
            h.update(block)
    return h.hexdigest()


def http(url: str, data: bytes | None = None, headers: dict | None = None, timeout: int = 600, tries: int = download.TRIES) -> bytes:
    return download.get(url, data, {"User-Agent": USER_AGENT, **(headers or {})}, timeout, tries)


def http_range(url: str, start: int, end: int) -> bytes:
    return http(url, headers={"Range": f"bytes={start}-{end}"})


def zip_listing(url: str, base: int, size: int) -> dict:
    """Central directory of a zip that occupies bytes [base, base+size) of the remote file: name -> entry."""
    tail = http_range(url, base + max(0, size - 300000), base + size - 1)
    j = tail.rfind(b"PK\x06\x06")
    if j >= 0:
        z = tail[j:j + 56]
        cd_size, cd_off = struct.unpack("<QQ", z[40:56])
    else:
        i = tail.rfind(b"PK\x05\x06")
        cd_size, cd_off = struct.unpack("<II", tail[i + 12:i + 20])
    cd = http_range(url, base + cd_off, base + cd_off + cd_size - 1)
    out, p = {}, 0
    while p < len(cd):
        (_, _, _, _, method, _, _, _, csize, usize, fnl, exl, cml, _, _, _, lho) = struct.unpack(
            "<IHHHHHHIIIHHHHHII", cd[p:p + 46])
        name = cd[p + 46:p + 46 + fnl].decode()
        extra, q = cd[p + 46 + fnl:p + 46 + fnl + exl], 0
        while q < len(extra):
            hid, hs = struct.unpack("<HH", extra[q:q + 4])
            if hid == 1:
                vals, k = extra[q + 4:q + 4 + hs], 0
                if usize == 0xFFFFFFFF:
                    usize = struct.unpack("<Q", vals[k:k + 8])[0]; k += 8
                if csize == 0xFFFFFFFF:
                    csize = struct.unpack("<Q", vals[k:k + 8])[0]; k += 8
                if lho == 0xFFFFFFFF:
                    lho = struct.unpack("<Q", vals[k:k + 8])[0]; k += 8
            q += 4 + hs
        out[name] = {"method": method, "csize": csize, "usize": usize, "lho": lho}
        p += 46 + fnl + exl + cml
    return out


def zip_data_start(url: str, base: int, lho: int) -> int:
    h = http_range(url, base + lho, base + lho + 29)
    fnl, exl = struct.unpack("<HH", h[26:30])
    return base + lho + 30 + fnl + exl


def fetch_nested_zip_member(url: str, members: list, dest: Path) -> None:
    """Extract members[-1] from a chain of zips nested in the remote file, by HTTP range requests only."""
    head = urllib.request.Request(url, method="HEAD", headers={"User-Agent": USER_AGENT})
    size = int(download.patiently(url, lambda: urllib.request.urlopen(head, timeout=120)).headers["Content-Length"])
    base = 0
    for depth, name in enumerate(members):
        entry = zip_listing(url, base, size)[name]
        start = zip_data_start(url, base, entry["lho"])
        if depth < len(members) - 1:
            if entry["method"] != 0:
                raise SystemExit(f"{name}: nested zip is compressed; cannot range-read it")
            base, size = start, entry["csize"]
            continue
        tmp = dest.with_suffix(dest.suffix + ".part")
        req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT,
                                                   "Range": f"bytes={start}-{start + entry['csize'] - 1}"})

        def unpack() -> None:
            inflater = zlib.decompressobj(-15) if entry["method"] == 8 else None
            with urllib.request.urlopen(req, timeout=600) as r, tmp.open("wb") as f:
                for block in iter(lambda: r.read(1 << 22), b""):
                    f.write(inflater.decompress(block) if inflater else block)
                if inflater:
                    f.write(inflater.flush())
        download.patiently(url, unpack)
        tmp.rename(dest)


def overpass(endpoints: list, query: str) -> dict:
    last = None
    for attempt in range(8):
        for ep in endpoints:
            try:
                body = http(ep, data=urllib.parse.urlencode({"data": query}).encode(), timeout=900, tries=1)
                return json.loads(body)
            except Exception as e:  # busy servers answer 429/504 or an HTML error page
                last = e
                print(f"  overpass {ep}: {e}; retrying", file=sys.stderr)
        time.sleep(min(300, 20 * 2 ** attempt))
    raise SystemExit(f"Overpass failed: {last}")


def osm_canonical(data: dict, date: str) -> bytes:
    """The cached form of an Overpass answer: its elements, sorted, without the server's run-time header and without who
    made the last edit: contributors rename their accounts, and an old state is then answered with the new name."""
    elements = sorted(({k: v for k, v in e.items() if k not in ("user", "uid")} for e in data["elements"]),
                      key=lambda e: (e["type"], e["id"]))
    doc = {"overpass_date": date, "copyright": data.get("osm3s", {}).get("copyright"), "elements": elements}
    return (json.dumps(doc, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n").encode()


def osm_pbf_canonical(pbf: Path, relations: list) -> bytes:
    """An OSM extract (.osm.pbf) in the cached form of an Overpass "out meta geom" answer, for the listed relations:
    each with its tags, version, timestamp and its way members' geometry. Needs pyosmium."""
    import osmium
    want = set(relations)
    rels, ways = {}, {}

    class Rels(osmium.SimpleHandler):
        def relation(self, r):
            if r.id in want:
                rels[r.id] = {"type": "relation", "id": r.id, "version": r.version,
                              "timestamp": r.timestamp.strftime("%Y-%m-%dT%H:%M:%SZ"), "tags": dict(r.tags),
                              "members": [{"type": {"n": "node", "w": "way", "r": "relation"}[m.type], "ref": m.ref,
                                           "role": m.role} for m in r.members]}
    Rels().apply_file(str(pbf))
    need = {m["ref"] for r in rels.values() for m in r["members"] if m["type"] == "way"}

    class Ways(osmium.SimpleHandler):
        def way(self, w):
            if w.id in need:
                ways[w.id] = [{"lat": round(n.lat, 7), "lon": round(n.lon, 7)} for n in w.nodes]
    Ways().apply_file(str(pbf), locations=True)
    for r in rels.values():
        for m in r["members"]:
            if m["type"] == "way" and m["ref"] in ways:
                m["geometry"] = ways[m["ref"]]
    missing = want - set(rels)
    if missing:
        raise SystemExit(f"{pbf}: relations {sorted(missing)} not in the extract")
    doc = {"copyright": "The data included in this document is from www.openstreetmap.org. "
                        "The data is made available under ODbL.", "elements": [rels[i] for i in sorted(rels)]}
    return (json.dumps(doc, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n").encode()


def ensure_input(key: str, spec: dict) -> Path:
    CACHE.mkdir(exist_ok=True)
    path = CACHE / spec["cache_file"]
    if spec["kind"] == "worldpolygons-gpkg" and not path.exists() and os.environ.get("CTR_WORLDPOLYGONS_GPKG"):
        src = Path(os.environ["CTR_WORLDPOLYGONS_GPKG"])
        if sha256_file(src) != spec["sha256"]:
            raise SystemExit(f"{src}: sha256 differs from the pinned {spec['sha256']}")
        path.symlink_to(src.resolve())      # the later steps read the file from the cache
        return path
    if spec["kind"] == "document-points":
        path = HERE / spec["path"]
    elif not path.exists():
        print(f"fetching {key} …", file=sys.stderr)
        if spec["kind"] == "worldpolygons-gpkg":
            fetch_nested_zip_member(spec["url"], spec["zip_members"], path)
        elif spec["kind"] == "osm-pbf-extract":
            pbf = CACHE / spec["extract_file"]
            if not pbf.exists() or sha256_file(pbf) != spec["extract_sha256"]:
                raise SystemExit(f"{key}: put the extract {spec['extract_file']} (sha256 {spec['extract_sha256']}) "
                                 f"into {CACHE}; {spec['extract_how']}")
            path.write_bytes(osm_pbf_canonical(pbf, spec["elements"]["relation"]))
        elif spec["kind"] == "osm-overpass":
            q = "".join(f"{t}(id:{','.join(str(i) for i in ids)});" for t, ids in spec["elements"].items())
            query = f'[out:json][timeout:800][date:"{spec["date"]}"];({q});out meta geom;'
            path.write_bytes(osm_canonical(overpass(spec["endpoints"], query), spec["date"]))
        elif "hdx" in spec:                 # HDX gives every new edition a new address; the dataset and the file keep theirs
            found = json.loads(http(f"https://data.humdata.org/api/3/action/package_show?id={spec['hdx']['dataset']}"))
            path.write_bytes(http(next(r["url"] for r in found["result"]["resources"] if r["name"] == spec["hdx"]["file"])))
        else:
            path.write_bytes(http(spec["url"]))
    digest = sha256_file(path)
    if digest != spec["sha256"]:
        raise SystemExit(f"{key}: {path} has sha256 {digest}, pinned {spec['sha256']}. "
                         "The publisher's file changed: compare the outlines it gives and re-pin it in sources.json "
                         "(docs/release-process.md, When a source has changed).")
    return path


# ---------------------------------------------------------------- readers


def gpkg_geometry(blob: bytes):
    flags = blob[3]
    envelope = {0: 0, 1: 32, 2: 48, 3: 48, 4: 64}[(flags >> 1) & 7]
    return wkb.loads(bytes(blob[8 + envelope:]))


def read_gpkg(path: Path, sel: dict) -> list:
    db = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    cols = [r[1] for r in db.execute(f'pragma table_info("{sel["layer"]}")')]
    out = []
    for fid in sel["fids"]:
        row = db.execute(f'select * from "{sel["layer"]}" where fid=?', (fid,)).fetchone()
        rec = dict(zip(cols, row))
        attrs = {k: rec[k] for k in sel["attributes"]}
        g = gpkg_geometry(rec["geom"])
        if "squares" in sel:                # cut at once: a whole country is slow to carry through every step
            g = polygons_of(unary_union([make_valid(clip_by_rect(g, *q)) for q in sel["squares"]]))
        out.append((f"{sel['layer']} fid {fid}", attrs, g, None))
    return out


def read_geojson_features(data: dict, sel: dict) -> list:
    wanted = [str(v) for v in sel["values"]]
    found = {}
    for f in data["features"]:
        v = str(f["properties"].get(sel["property"]))
        if v in wanted:
            found[v] = f
    out = []
    for v in wanted:
        f = found[v]
        attrs = {k: f["properties"].get(k) for k in sel["attributes"]}
        out.append((f"{sel.get('member', '')} {sel['property']}={v}".strip(), attrs, shape(f["geometry"]), f["geometry"]))
    return out


def read_geojson(path: Path, sel: dict) -> list:
    if "member" in sel:
        with zipfile.ZipFile(path) as z:
            data = json.loads(z.read(sel["member"]))
    else:
        data = json.loads(path.read_bytes())
    return read_geojson_features(data, sel)


def osm_polygon(e: dict):
    if e["type"] == "way":
        return Polygon([(p["lon"], p["lat"]) for p in e["geometry"]])
    outer, inner = [], []
    for m in e["members"]:
        if m["type"] != "way" or "geometry" not in m:
            continue
        line = LineString([(p["lon"], p["lat"]) for p in m["geometry"]])
        (inner if m["role"] == "inner" else outer).append(line)

    def faces(lines):
        if not lines:
            return Polygon()
        noded = unary_union(lines)
        return unary_union(list(polygonize(list(getattr(noded, "geoms", [noded])))))

    o, i = faces(outer), faces(inner)
    return o.difference(i) if not i.is_empty else o


def read_osm(path: Path, sel: dict) -> list:
    data = json.loads(path.read_bytes())
    index = {(e["type"], e["id"]): e for e in data["elements"]}
    out = []
    for etype, eid, version in sel["elements"]:
        e = index[(etype, eid)]
        if e.get("version") != version:
            raise SystemExit(f"OSM {etype} {eid}: version {e.get('version')} in the input, pinned {version}")
        tags = e.get("tags", {})
        attrs = {"osm": f"{etype}/{eid}", "version": e["version"], "timestamp": e["timestamp"],
                 **{k: tags[k] for k in sel.get("attributes", []) if k in tags}}
        drawn = LineString([(p["lon"], p["lat"]) for p in e["geometry"]]) if "river_ring" in sel else osm_polygon(e)
        out.append((f"{etype} {eid} v{version}", attrs, drawn, None))
    return out


def dms(text: str) -> float:
    """Degrees, minutes and seconds as a document prints them ("45 42 10" or "45 44 14,16")."""
    d, m, sec = text.replace(",", ".").split()
    return float(d) + float(m) / 60 + float(sec) / 3600


def read_document(path: Path, sel: dict, inputs: dict, paths: dict) -> list:
    doc = json.loads(path.read_bytes())
    ring = doc[sel["ring"]]
    pts = [(dms(p["lon"]), dms(p["lat"])) for p in ring["points"]]
    along = {tuple(e) for e in ring.get("along_river", [])}
    river, river_ids = None, []
    if along:
        data = json.loads(paths[sel["river"]["input"]].read_bytes())
        ways = {e["id"]: e for e in data["elements"] if e["type"] == "way"}
        for wid, version in sel["river"]["ways"]:
            if ways[wid].get("version") != version:
                raise SystemExit(f"OSM way {wid}: version {ways[wid].get('version')} in the input, pinned {version}")
        river = linemerge([LineString([(p["lon"], p["lat"]) for p in ways[w]["geometry"]]) for w, _ in sel["river"]["ways"]])
        if river.geom_type != "LineString":
            raise SystemExit("the pinned river ways do not join into one line")
        river_ids = [f"way {w} v{v}" for w, v in sel["river"]["ways"]]
    coords = []
    for i, p in enumerate(pts):
        coords.append(p)
        a, b = i + 1, (i + 1) % len(pts) + 1
        if (a, b) in along:  # the document runs this edge along the river bank: follow the river line
            seg = substring(river, river.project(Point(p)), river.project(Point(pts[b - 1])))
            coords.extend(list(seg.coords)[1:-1])
    outer = Polygon(coords)
    holes = {name: Polygon([(dms(q["lon"]), dms(q["lat"])) for q in points]) for name, points in doc[sel["holes"]].items()}
    geom = outer.difference(unary_union(list(holes.values())))
    if not geom.is_valid:
        raise SystemExit(f"{path.name}: the outline is not valid")
    attrs = {"document": doc["document"], "locator": doc["locator"], "file_sha256": doc["file_sha256"],
             "points": len(pts), "along_river": sorted(map(list, along)), "cut_out": sorted(holes),
             "river": river_ids, "not_drawn": doc.get("not_drawn", "")}
    return [(f"{path.name} {sel['ring']}", attrs, geom, None)]


# ---------------------------------------------------------------- build


def prolonged(line, step: float) -> list:
    """The line's points, with each end prolonged straight along its last segment by step degrees."""
    c = list(line.coords)

    def beyond(a, b):
        dx, dy = a[0] - b[0], a[1] - b[1]
        n = (dx * dx + dy * dy) ** 0.5
        return (round(a[0] + dx / n * step, 7), round(a[1] + dy / n * step, 7))

    return [beyond(c[0], c[1])] + c + [beyond(c[-1], c[-2])]


def control_line(path: Path, sel: dict) -> tuple[dict, str]:
    """A line of control (D066) from the member ways of a pinned OSM relation, joined into one line; each end is
    prolonged straight along its last segment by prolong_deg so that the line crosses the substrate's own line."""
    data = json.loads(path.read_bytes())
    (etype, eid, version), = sel["elements"]
    rel = next(e for e in data["elements"] if e["type"] == etype and e["id"] == eid)
    if rel.get("version") != version:
        raise SystemExit(f"OSM {etype} {eid}: version {rel.get('version')} in the input, pinned {version}")
    members = {m["ref"]: m for m in rel["members"] if m["type"] == "way"}
    line = linemerge([LineString([(p["lon"], p["lat"]) for p in members[w]["geometry"]]) for w in sel["control_line"]["ways"]])
    if line.geom_type != "LineString":
        raise SystemExit(f"{etype} {eid}: the control-line ways do not join into one line")
    step = sel["control_line"]["prolong_deg"]
    line = LineString(prolonged(line, step))
    ways = ", ".join(str(w) for w in sel["control_line"]["ways"])
    return mapping(line), (f"line of control (D066): ways {ways} of the relation joined into one line, each end prolonged "
                           f"by {step}° along its last segment; split the donors by it and keep the side with holder_point")


def river_ring(path: Path, sel: dict) -> tuple[dict, str]:
    """The land between a river and a border: the pinned OSM ways joined into one line, prolonged at both ends as a line
    of control is, and closed through points that lie beyond the border. The consumer clips it to the donors, so the
    border side of the outline is the donors' own border and the closing points draw nothing."""
    ways = {e["id"]: e for e in json.loads(path.read_bytes())["elements"] if e["type"] == "way"}
    for _, eid, version in sel["elements"]:
        if ways[eid].get("version") != version:
            raise SystemExit(f"OSM way {eid}: version {ways[eid].get('version')} in the input, pinned {version}")
    line = linemerge([LineString([(p["lon"], p["lat"]) for p in ways[eid]["geometry"]]) for _, eid, _ in sel["elements"]])
    if line.geom_type != "LineString":
        raise SystemExit("the river's ways do not join into one line")
    c, through = prolonged(line, sel["river_ring"]["prolong_deg"]), [tuple(q) for q in sel["river_ring"]["close_through"]]
    ring = Polygon(c + through)
    if not ring.is_valid:
        raise SystemExit("the river and its closing points cross each other")
    return mapping(ring), (f"the river's ways joined into one line, each end prolonged by {sel['river_ring']['prolong_deg']}° along "
                           f"its last segment, closed beyond the border through {sel['river_ring']['close_through']}; clip to the donors")


def polygons_of(g):
    """The polygons of a geometry, without the lines and points that a cut leaves."""
    return unary_union([p for p in getattr(g, "geoms", [g]) if p.geom_type in ("Polygon", "MultiPolygon")])


def build_place(place: dict, inputs: dict, paths: dict, built: list = ()) -> bytes:
    sel = place["select"]
    path = paths[place["input"]]
    kind = inputs[place["input"]]["kind"]
    if kind == "worldpolygons-gpkg":
        feats = read_gpkg(path, sel)
    elif kind == "document-points":
        feats = read_document(path, sel, inputs, paths)
    elif kind in ("osm-overpass", "osm-pbf-extract"):
        feats = read_osm(path, sel)
    else:
        feats = read_geojson(path, sel)
    if len(feats) == 1 and feats[0][3] is not None:
        geometry, operation = feats[0][3], "none (the source feature's geometry as published)"
    elif len(feats) == 1:
        geometry = mapping(feats[0][2])
        operation = ("assembled from the OSM element's member ways (outer minus inner)" if kind in ("osm-overpass", "osm-pbf-extract")
                     else "the document's points joined by straight lines, river edges along the pinned river line, "
                          "excluded areas cut out" if kind == "document-points"
                     else "none (the source feature's geometry as published)")
    else:
        geometry = mapping(unary_union([f[2] for f in feats]))
        operation = f"union of the {len(feats)} source features"
    for how in ("intersect_with", "without"):
        # the land both sources include: e.g. an island's coastline and the country polygon of the side it belongs to;
        # or the land of the first without that of the second: a claimed state without the neighbour's town in it
        if how not in sel:
            continue
        for other in sel[how] if isinstance(sel[how], list) else [sel[how]]:
            kind2 = inputs[other["input"]]["kind"]
            feats2 = (read_gpkg if kind2 == "worldpolygons-gpkg" else read_osm if kind2 in ("osm-overpass", "osm-pbf-extract") else read_geojson)(
                paths[other["input"]], other)
            cutter = unary_union([f[2] for f in feats2])
            geometry = mapping(shape(geometry).intersection(cutter) if how == "intersect_with" else shape(geometry).difference(cutter))
            operation += f"; {'intersected with' if how == 'intersect_with' else 'without'} {other['input']} " + ", ".join(f[0] for f in feats2)
            feats = feats + feats2
    if "part_at" in sel:
        # only the polygon parts of the source feature that contain the given points (an exclave of a country)
        whole = shape(geometry)
        points = [Point(xy) for xy in sel["part_at"]]
        parts = [g for g in getattr(whole, "geoms", [whole]) if any(g.contains(pt) for pt in points)]
        if len(parts) != len(points):
            raise SystemExit(f"{place['place']}: {len(parts)} parts contain the {len(points)} points")
        geometry = mapping(unary_union(parts))
        operation += f"; only the parts that contain the points {sel['part_at']}"
    if "parts_without" in sel:
        # every polygon part of the source feature but those that contain the given points (the islands of a country)
        whole = shape(geometry)
        points = [Point(xy) for xy in sel["parts_without"]]
        out = [g for g in getattr(whole, "geoms", [whole]) if any(g.contains(pt) for pt in points)]
        if len(out) != len(points):
            raise SystemExit(f"{place['place']}: {len(out)} parts contain the {len(points)} points to leave out")
        geometry = mapping(unary_union([g for g in getattr(whole, "geoms", [whole]) if g not in out]))
        operation += f"; without the parts that contain the points {sel['parts_without']}"
    if "parts_in" in sel:
        # only the islands of the source feature that lie wholly inside a box: an archipelago without a list of its own
        whole = shape(geometry)
        geometry = mapping(unary_union([g for g in getattr(whole, "geoms", [whole]) if shapely_box(*sel["parts_in"]).contains(g)]))
        operation += f"; only the parts that lie wholly inside the box {sel['parts_in']}"
    if "box" in sel:
        # only the part of the source feature inside a box: a stretch of a country beside another outline of ours
        geometry = mapping(shape(geometry).intersection(shapely_box(*sel["box"])))
        operation += f"; only the part inside the box {sel['box']}"
    if "squares" in sel:
        operation += f"; only the parts inside {len(sel['squares'])} squares"
    if "without_other_outlines" in sel:
        # an outline of another territory that somebody looked at comes first
        x0, y0, x1, y1 = shape(geometry).bounds
        others = [g for r, g in built if r != place["region"] and g.intersects(shapely_box(x0, y0, x1, y1))]
        geometry = mapping(polygons_of(shape(geometry).difference(unary_union(others))))
        operation += "; without the outlines of other territories"
    if "without_box" in sel:
        # the source feature without its part inside a box: a corner that belongs to another outline of ours
        geometry = mapping(shape(geometry).difference(shapely_box(*sel["without_box"])))
        operation += f"; without the part inside the box {sel['without_box']}"
    if "control_line" in sel:
        # D066: the land is divided by a line of control, not outlined: the file is that line, with a point on the
        # holder's side; the consumer splits the donors' substrate units by it and keeps the side with the point
        geometry, operation = control_line(path, sel)
    if "river_ring" in sel:
        geometry, operation = river_ring(path, sel)
    if shape(geometry).is_empty:
        raise SystemExit(f"{place['place']}: the outline is empty")
    geometry = json.loads(json.dumps(geometry))  # tuples -> lists
    props = {k: place[k] for k in CSV_COLUMNS if k not in ("file", "notes", "remnants_to")}
    if "holder_point" in sel:
        props["holder_point"] = sel["holder_point"]
    props.update({"notes": place["notes"], "input_sha256": inputs[place["input"]]["sha256"],
                  "operation": operation, "crs": "WGS84 longitude/latitude, as in the source (no reprojection)",
                  "source_features": [{"id": f[0], **f[1]} for f in feats]})
    doc = {"type": "FeatureCollection",
           "features": [{"type": "Feature", "properties": props, "geometry": geometry}]}
    return (json.dumps(doc, ensure_ascii=False, separators=(",", ":")) + "\n").encode()


LAND_INPUT = "dos-worldpolygons-11.4"


def land_part(geometry: dict, path: Path) -> dict:
    """The part of an outline that is land: its intersection with World Polygons 11.4, a land-only source (D074 (4):
    land the substrate lacks is added; the sea an administrative outline includes is not)."""
    geom = shape(geometry)
    if geom.geom_type not in ("Polygon", "MultiPolygon"):
        return None
    db = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    minx, miny, maxx, maxy = geom.bounds
    land = [gpkg_geometry(b) for b, in db.execute(
        'select geom from "DoS_WP_11_4" where fid in (select id from "rtree_DoS_WP_11_4_geom" '
        'where maxx>=? and minx<=? and maxy>=? and miny<=?)', (minx, maxx, miny, maxy))]
    # only the neighbourhood matters: a union of whole countries (Russia and the United States for one island) takes minutes
    land = [clip_by_rect(g, minx - 0.1, miny - 0.1, maxx + 0.1, maxy + 0.1) for g in land]
    part = make_valid(geom).intersection(unary_union(land)) if land else Polygon()
    part = unary_union([g for g in getattr(part, "geoms", [part]) if g.geom_type in ("Polygon", "MultiPolygon")])
    return json.loads(json.dumps(mapping(part)))


def land_file(place: dict, built: bytes, path: Path) -> bytes:
    doc = json.loads(built)
    # squares of World Polygons are land already
    geometry = doc["features"][0]["geometry"] if "squares" in place["select"] else land_part(doc["features"][0]["geometry"], path)
    if geometry is None:
        return None
    props = {"place": place["place"], "region": place["region"],
             "operation": f"{place['file']} intersected with {LAND_INPUT} (land only)",
             "outline_sha256": hashlib.sha256(built).hexdigest()}
    out = {"type": "FeatureCollection", "features": [{"type": "Feature", "properties": props, "geometry": geometry}]}
    return (json.dumps(out, ensure_ascii=False, separators=(",", ":")) + "\n").encode()


def near_places(spec: dict) -> list:
    """The outlines that make a border exact near a place (D106): per country, its World Polygons polygon in the squares that
    near_places.py listed. No file of that name: none."""
    path = HERE / "near_places.json"
    if not path.exists():
        return []
    dos = spec["inputs"][LAND_INPUT]
    version = next(p["version_or_date"].split(";")[0] for p in spec["places"] if p["input"] == LAND_INPUT)
    out = []
    for c in json.loads(path.read_text(encoding="utf-8"))["countries"]:
        name = f"near-places-{c['region'].lower()}"
        out.append({
            "place": name, "region": c["region"], "donors": ";".join(c["donors"]), "remnants_to": "", "rank": 2,
            "whose_line": "the uncontested border as drawn by the US Department of State",
            "publisher": dos["publisher"], "source_url": dos["url"], "version_or_date": version,
            "feature_id": f"DoS_WP_11_4 fid {c['fid']}", "licence": "US government work, not subject to US copyright (17 U.S.C. § 105)",
            "file": name + ".geojson", "input": LAND_INPUT,
            "notes": f"The border within 1 km of the consumer's places, in {len(c['squares'])} squares (D106).",
            "select": {"layer": "DoS_WP_11_4", "fids": [c["fid"]], "attributes": ["WP_Name", "GENC_3"],
                       "squares": c["squares"], "without_other_outlines": True}})
    return out


def sources_csv(places: list) -> bytes:
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=CSV_COLUMNS, lineterminator="\n")
    w.writeheader()
    for p in places:
        w.writerow({k: p[k] for k in CSV_COLUMNS})
    return buf.getvalue().encode()


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--check", action="store_true", help="compare with the files on disk instead of writing")
    args = ap.parse_args()
    spec = json.loads((HERE / "sources.json").read_text())
    inputs, places = spec["inputs"], spec["places"] + near_places(spec)
    needed = {p["input"] for p in places if p["input"] in inputs}
    needed |= {p["select"]["river"]["input"] for p in places if "river" in p["select"]}
    needed |= {o["input"] for p in places for k in ("intersect_with", "without") if k in p["select"]
               for o in (p["select"][k] if isinstance(p["select"][k], list) else [p["select"][k]])}
    needed.add(LAND_INPUT)
    paths = {k: ensure_input(k, inputs[k]) for k in sorted(needed)}
    outputs = {"sources.csv": sources_csv(places)}
    failures, built = [], []       # built: (territory, outline) of the places so far, for those that give way to all others
    for p in places:
        if p["select"].get("kind") == "kept":
            digest = sha256_file(HERE / p["file"])
            if digest != p["select"]["sha256"]:
                failures.append(f"{p['file']}: sha256 {digest}, pinned {p['select']['sha256']}")
        else:
            outputs[p["file"]] = build_place(p, inputs, paths, built)
        g = shape(json.loads(outputs.get(p["file"]) or (HERE / p["file"]).read_bytes())["features"][0]["geometry"])
        if g.geom_type in ("Polygon", "MultiPolygon"):
            built.append((p["region"], make_valid(g)))
    for p in places:
        # the land of every outline, kept or built: the consumer adds only this where no substrate unit lies
        land = land_file(p, outputs.get(p["file"]) or (HERE / p["file"]).read_bytes(), paths[LAND_INPUT])
        if land is not None:
            outputs["land/" + p["file"]] = land
    if not args.check:             # a country that needs no square any more leaves its file behind
        for old in [*HERE.glob("near-places-*.geojson"), *(HERE / "land").glob("near-places-*.geojson")]:
            if str(old.relative_to(HERE)) not in outputs:
                old.unlink()
    for name, data in outputs.items():
        target = HERE / name
        if args.check:
            if not target.exists() or target.read_bytes() != data:
                failures.append(f"{name}: differs from a fresh build")
        else:
            target.parent.mkdir(exist_ok=True)
            target.write_bytes(data)
    for f in failures:
        print("FAIL", f, file=sys.stderr)
    print(f"{'checked' if args.check else 'wrote'} {len(outputs)} files; {len(failures)} failures", file=sys.stderr)
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
