"""Downloads for the build steps: a server that is busy or drops the line is asked again, with longer and longer waits.

    from download import get, save      # with data/ on sys.path
Whoever calls checks the sha256.
"""
from __future__ import annotations

import http.client
import shutil
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

AGENT = "travel-regions-extraction (https://github.com/uncovering-world/travel-regions-extraction)"
TRIES = 7                                        # the waits add up to about ten minutes
BUSY = {408, 425, 429, 500, 502, 503, 504}


def patiently(name: str, action, tries: int = TRIES):
    """The result of action(), called again while the server is busy or the line drops."""
    for attempt in range(1, tries + 1):
        try:
            return action()
        except (OSError, http.client.HTTPException) as error:     # URLError and TimeoutError are OSErrors
            if attempt == tries or (isinstance(error, urllib.error.HTTPError) and error.code not in BUSY):
                raise
            wait = 10 * 2 ** (attempt - 1)
            print(f"{name}: {error}; again in {wait} s", file=sys.stderr, flush=True)
            time.sleep(wait)


def get(url: str, data: bytes | None = None, headers: dict | None = None, timeout: int = 600, tries: int = TRIES) -> bytes:
    def ask() -> bytes:
        request = urllib.request.Request(url, data=data, headers={"User-Agent": AGENT, **(headers or {})})
        with urllib.request.urlopen(request, timeout=timeout) as answer:
            return answer.read()
    return patiently(url, ask, tries)


def save(url: str, path: Path, timeout: int = 600) -> None:
    """For a large file: written beside its place and moved there when it is whole."""
    part = path.with_name(path.name + ".part")

    def ask() -> None:
        request = urllib.request.Request(url, headers={"User-Agent": AGENT})
        with urllib.request.urlopen(request, timeout=timeout) as answer, part.open("wb") as handle:
            shutil.copyfileobj(answer, handle, 1 << 22)
    patiently(url, ask)
    part.rename(path)
