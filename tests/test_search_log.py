"""The log of searches: what a run looked for, where, and what came of it."""
import csv
import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "data" / "search-log" / "collect.py"


def test_a_run_is_added_once_and_an_empty_search_is_kept(tmp_path):
    run, log = tmp_path / "run", tmp_path / "log"
    run.mkdir(), log.mkdir()
    (run / "searches.csv").write_text("place,who,query,made\nP,XB,ministry P,yes\nP,XC,parliament P,yes\nP,XB,refused,no\nP,civilians,families P,yes\n")
    (run / "facts.csv").write_text("place,field,value,source_url,quote,doubt\nP,act,XB 2029-01-02,https://a.example,q,\n"
                                   "P,act,XB 2028,https://a.example,q,\nP,civilians,unknown,,,\nP,holder,XA,https://a.example,q,\n")
    for _ in range(2):
        subprocess.run([sys.executable, str(SCRIPT), str(run), "--run", "r", "--day", "2030-01-01", "--log", str(log)], check=True)
    searches = {(r["about"], r["found"]) for r in csv.DictReader((log / "searches.csv").open())}
    assert searches == {("XB", "acts of 2028 2029"), ("XC", "nothing"), ("civilians", "unknown")}
    assert [r["fields"] for r in csv.DictReader((log / "pages.csv").open())] == ["act holder"]
