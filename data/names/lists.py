"""The two published lists of names the build uses, downloaded once into cache/ (not in git) and checked by sha256.

    from lists import iso, cldr      # with data/names on sys.path
    iso()    # ISO 3166-1 as Debian's iso-codes 4.20.1 publishes it: [{"alpha_2", "alpha_3", "name", "common_name"?, ...}]
    cldr()   # Unicode CLDR 48.0.0, English: {"AD": "Andorra", ..., "HK-alt-short": "Hong Kong"}
"""
from __future__ import annotations

import hashlib
import json
import urllib.request
from pathlib import Path

CACHE = Path(__file__).resolve().parent / "cache"
SOURCES = {
    "iso_3166-1.json": {
        "url": "https://salsa.debian.org/iso-codes-team/iso-codes/-/raw/v4.20.1/data/iso_3166-1.json",
        "sha256": "f01b812b57fba9f31ff621bf33e7c7570a01964dbeb5be2167e94decf538c89f",
        "licence": "LGPL-2.1+"},
    "cldr-territories-en.json": {
        "url": "https://raw.githubusercontent.com/unicode-org/cldr-json/48.0.0/cldr-json/cldr-localenames-full/main/en/territories.json",
        "sha256": "158c1d575308f7e46912edbeda435c8fe2ef5dad280798231f3a432e406b1807",
        "licence": "Unicode License v3"},
}


def load(name: str):
    path, source = CACHE / name, SOURCES[name]
    if not path.exists():
        CACHE.mkdir(exist_ok=True)
        request = urllib.request.Request(source["url"], headers={"User-Agent": "travel-regions-extraction names"})
        with urllib.request.urlopen(request, timeout=120) as answer:
            path.write_bytes(answer.read())
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != source["sha256"]:
        raise SystemExit(f"{path}: not the pinned file ({source['url']})")
    return json.loads(data)


def iso() -> list[dict]:
    return load("iso_3166-1.json")["3166-1"]


def cldr() -> dict[str, str]:
    return load("cldr-territories-en.json")["main"]["en"]["localeDisplayNames"]["territories"]
