#!/usr/bin/env python3
"""Re-open the source of every manual fact and check that its quoted passage is on the page.

Writes VERIFICATION.md. Exit code 1 if any passage is missing from a page that could be read.
A page that cannot be fetched is reported as unchecked, not as a failure.

    python3 data/disputed-areas/verify_quotes.py
"""
from __future__ import annotations

import csv
import gzip
import html
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import unicodedata
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CACHE = ROOT / "cache" / "pages"
AGENT = "ctr-disputed-areas/0.1 (https://github.com/uncovering-world/travel-regions-extraction)"
FAILED: dict[str, str] = {}  # url -> why it could not be read in this run


def squash(text: str) -> str:
    text = unicodedata.normalize("NFKC", html.unescape(text))
    text = text.translate(str.maketrans({"’": "'", "‘": "'", "“": '"', "”": '"', "–": "-", "—": "-", " ": " "}))
    text = re.sub(r"\[\s*(?:\d+|citation needed)\s*\]", "", text)  # page_text turns tags into spaces: "[ 12 ]"
    text = re.sub(r"\s+", " ", text)
    return re.sub(r"(?<=[^\W\d_]) (?=[.,;:])", "", text).strip().lower()                        # and a link before a full stop: "Interior ."


def is_text(text: str) -> bool:
    """False for an empty copy, and for bytes of a PDF or a compressed page that were kept as if they were text."""
    start = text[:20000]
    return bool(start.strip()) and "%PDF-" not in start[:40] and start.count("\ufffd") < len(start) / 50


def scanned(body: bytes) -> str:
    """The text of a PDF that has only pictures of its pages, read by tesseract (English), at most 60 pages."""
    with tempfile.TemporaryDirectory() as folder:
        subprocess.run(["pdftoppm", "-r", "200", "-gray", "-l", "60", "-png", "-", f"{folder}/p"], input=body, check=True, timeout=300)
        read = lambda p: subprocess.run(["tesseract", str(p), "-", "-l", "eng"], capture_output=True, timeout=120,
                                        env={**os.environ, "OMP_THREAD_LIMIT": "1"}).stdout.decode("utf-8", "replace")
        with ThreadPoolExecutor(2) as pool:
            return "\n".join(pool.map(read, sorted(Path(folder).glob("*.png"))))


def page_text(url: str) -> str | None:
    CACHE.mkdir(parents=True, exist_ok=True)
    cached = CACHE / (re.sub(r"[^A-Za-z0-9]+", "_", url)[:150] + ".txt")
    if cached.exists() and is_text(kept := cached.read_text()):
        return kept
    try:
        match = re.search(r"//([a-z-]+)\.wikipedia\.org/.*[?&]oldid=(\d+)", url)
        if match:
            api = f"https://{match.group(1)}.wikipedia.org/w/api.php?" + urllib.parse.urlencode(
                {"action": "parse", "oldid": match.group(2), "prop": "text", "format": "json", "formatversion": 2})
            with urllib.request.urlopen(urllib.request.Request(api, headers={"User-Agent": AGENT}), timeout=30) as response:
                raw = json.load(response)["parse"]["text"]
            time.sleep(0.5)
        else:
            ask = urllib.request.Request(url, headers={"User-Agent": AGENT, "Accept": "*/*", "Accept-Encoding": "gzip"})
            with urllib.request.urlopen(ask, timeout=60) as response:
                body = response.read()
            if body[:2] == b"\x1f\x8b":                # some servers and archives send gzip whatever was asked for
                body = gzip.decompress(body)
            if body[:5] == b"%PDF-":  # read the text layer of a PDF, not its bytes
                # -layout keeps table rows together, the plain order keeps the columns of a page apart: read both
                done = [subprocess.run(["pdftotext", *how, "-", "-"], input=body, capture_output=True, timeout=120)
                        for how in (["-layout"], [])]
                raw = "\n".join(d.stdout.decode("utf-8", "replace") for d in done)
                raw = html.escape(raw if raw.strip() else scanned(body))
            else:
                raw = body.decode("utf-8", "replace")
    except Exception as error:  # noqa: BLE001 - any failure to read means "unchecked"
        FAILED[url] = str(error) or type(error).__name__
        return None
    text = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", raw, flags=re.S)
    text = re.sub(r"<[^>]+>", " ", text)
    cached.write_text(text)
    return text


def main() -> int:
    with (ROOT / "sources.csv").open(newline="") as handle:
        url = {r["source_id"]: r["url"] for r in csv.DictReader(handle)}
    with (ROOT / "facts.csv").open(newline="") as handle:
        facts = [f for f in csv.DictReader(handle) if f["origin"] == "manual"]
    found, missing, unchecked = 0, [], []
    for f in facts:
        texts = [page_text(url[s]) for s in f["source_ids"].split()]
        readable = [squash(t) for t in texts if t is not None]
        if not readable:
            unchecked.append(f)
        elif any(squash(f["quote"]) in t for t in readable):
            found += 1
        else:
            missing.append(f)
    lines = ["# Verification of quoted passages", "", "Generated by `verify_quotes.py`; do not edit.", "",
             f"Manual facts: {len(facts)}. Passage found in its source: {found}. Passage not found: {len(missing)}. "
             f"Source could not be read: {len(unchecked)}.", "", "## Passage not found on the page", ""]
    lines += [f"- {f['area_id']} / {f['field']} ({f['source_ids']})" for f in missing]
    lines += ["", "## Source could not be read (check by hand)", ""]
    lines += [f"- {f['area_id']} / {f['field']} ({f['source_ids']})" for f in unchecked]
    (ROOT / "VERIFICATION.md").write_text("\n".join(lines).rstrip("\n") + "\n")
    print(f"{found} found, {len(missing)} not found, {len(unchecked)} unchecked")
    return 1 if missing else 0


if __name__ == "__main__":
    raise SystemExit(main())
