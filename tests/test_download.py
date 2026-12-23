"""A download waits for a server that is busy and gives up at once where waiting does not help."""
import io
import sys
import urllib.error
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "data"))
import download  # noqa: E402


def server(monkeypatch, *answers):
    asked, waits, left = [], [], list(answers)

    def urlopen(request, timeout):
        asked.append(request.full_url)
        answer = left.pop(0)
        if isinstance(answer, int):
            raise urllib.error.HTTPError(request.full_url, answer, "no", {}, None)
        if isinstance(answer, Exception):
            raise answer
        return io.BytesIO(answer)
    monkeypatch.setattr(download.urllib.request, "urlopen", urlopen)
    monkeypatch.setattr(download.time, "sleep", waits.append)
    return asked, waits


def test_a_busy_server_is_asked_again(monkeypatch):
    asked, waits = server(monkeypatch, 503, urllib.error.URLError("reset"), TimeoutError(), b"file")
    assert download.get("https://example.org/a") == b"file"
    assert len(asked) == 4 and waits == sorted(waits) and len(waits) == 3


def test_a_missing_file_is_not_asked_for_again(monkeypatch):
    asked, waits = server(monkeypatch, 404)
    with pytest.raises(urllib.error.HTTPError):
        download.get("https://example.org/a")
    assert len(asked) == 1 and waits == []


def test_it_gives_up_in_the_end(monkeypatch):
    asked, _ = server(monkeypatch, *[503] * 20)
    with pytest.raises(urllib.error.HTTPError):
        download.get("https://example.org/a")
    assert len(asked) == download.TRIES


def test_a_file_is_there_only_when_it_is_whole(monkeypatch, tmp_path):
    server(monkeypatch, 503, b"whole")
    download.save("https://example.org/a", tmp_path / "a")
    assert (tmp_path / "a").read_bytes() == b"whole" and [p.name for p in tmp_path.iterdir()] == ["a"]
