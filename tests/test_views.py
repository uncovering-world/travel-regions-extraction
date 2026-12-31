"""Views of third states on disputed regions (R065-R067; D084-D086): the rule on made-up rows, and the built release."""
import csv
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "experiments" / "release-draft"))
import positions  # noqa: E402

HEADS = {
    "recognition.csv": "entity,state,status,source_url",
    "votes.csv": "region_id,state,vote,owner_in_title,source_url",
    "positions.csv": "region_id,state,position,country,voice,regime,stated_on,evidence,source_url",
    "stated.csv": "region_id,state,country,source_url",
}


def rule(tmp_path, recognition=(), votes=(), statements=(), listed=()):
    folder = tmp_path / "data" / "state-positions"
    folder.mkdir(parents=True)
    for (name, head), rows in zip(HEADS.items(), (recognition, votes, statements, listed)):
        (folder / name).write_text("\n".join([head, *rows]) + "\n", encoding="utf-8")
    return positions.Positions(tmp_path, {"area/e": "e"})


def country(p, region, state, sides, holder):
    return p.view(region, state, sides, holder)[:2]


def test_breakaway(tmp_path):
    p = rule(tmp_path, ["area/e,AA,recognises,u", "area/e,BB,not_recognised,u", "area/e,CC,withdrew,u"])
    sides = {"area/e": "area/e", "XX": "XX"}
    assert country(p, "area/e", "AA", sides, "area/e") == ("e", "recognises")
    assert country(p, "area/e", "BB", sides, "area/e") == ("XX", "not_recognised")
    assert country(p, "area/e", "CC", sides, "area/e") == ("XX", "not_recognised")
    assert country(p, "area/e", "DD", sides, "area/e") == ("unknown", "")
    # land the holder keeps from an entity nobody recognises
    held = {"area/e": "area/e", "XX": "XX"}
    assert country(p, "area/f", "BB", held, "XX") == ("XX", "not_recognised")
    assert country(p, "area/f", "AA", held, "XX") == ("unknown", "")


def test_votes_and_statements(tmp_path):
    votes = [f"area/z,{s},{v},YY,u" for s, v in (("AA", "yes"), ("BB", "no"), ("CC", "abstain"), ("DD", "absent"),
                                                 ("EE", "yes"), ("FF", "yes"), ("GG", "yes"))]
    said = ["area/z,EE,belongs_to,XX,own,same,2020-01-01,primary,u",
            "area/z,FF,belongs_to,XX,own,same,2020-01-01,primary,u", "area/z,FF,no_position,,own,same,2024-01-01,primary,u",
            "area/z,GG,belongs_to,XX,own,fallen,2020-01-01,primary,u"]
    p = rule(tmp_path, votes=votes, statements=said)
    sides = {"XX": "XX", "YY": "YY"}
    got = {s: country(p, "area/z", s, sides, "XX") for s in ("AA", "BB", "CC", "DD", "EE", "FF", "GG")}
    assert got == {"AA": ("YY", "vote"), "BB": ("unknown", ""), "CC": ("unknown", ""), "DD": ("unknown", ""),
                   "EE": ("XX", "statement"), "FF": ("unknown", ""), "GG": ("YY", "vote")}


def test_what_two_lists_report_counts_unless_the_statement_was_opened(tmp_path):
    p = rule(tmp_path, ["YY,AA,not_recognised,u", "YY,BB,recognises,u"], listed=["YY,AA,XX,u", "YY,CC,XX,u", "YY,DD,XX,u"],
             statements=["YY,CC,no_position,,own,same,2024-01-01,primary,u", "YY,DD,belongs_to,YY,own,fallen,2020-01-01,primary,u"])
    sides = {"XX": "XX", "YY": "YY"}
    got = {s: country(p, "YY", s, sides, "YY") for s in ("AA", "BB", "CC", "DD", "EE")}
    assert got == {"AA": ("XX", "statement"), "BB": ("YY", "recognises"), "CC": ("unknown", ""), "DD": ("XX", "statement"),
                   "EE": ("unknown", "")}


def rows(name):
    with (REPO / "experiments" / "release-draft" / "release" / name).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def test_release():
    regions = {r["region_id"]: r for r in rows("regions.csv")}
    views = {(v["region_id"], v["view"]): v for v in rows("views.csv")}
    assert len(views) == len(rows("views.csv"))
    for (rid, view), v in views.items():
        assert v["country"] not in ("", "unknown") and v["basis"], (rid, view)
        assert v["basis"] == "party" or v["source_url"], (rid, view)
        assert regions[rid]["country"] == "none", rid
    for rid, r in regions.items():
        assert (r["no_country_basis"] != "") == (r["country"] == "none"), rid
        for party in r["claimants"].split():                 # a claimant's own view is known
            assert (rid, party) in views, (rid, party)


def test_party_spelling():
    """R067: a two-letter code, or the region id without its area/ prefix, everywhere."""
    regions = rows("regions.csv")
    slugs = {r["region_id"].split("/", 1)[1] for r in regions if r["region_id"].startswith("area/")}
    manifest = json.loads((REPO / "experiments" / "release-draft" / "release" / "manifest.json").read_text())
    used = set(manifest["parties"])
    used |= {v[k] for v in rows("views.csv") for k in ("view", "country")}
    for r in regions:
        used |= {r["controller"], *r["claimants"].split()}
    assert not {u for u in used - {"", "none", "unknown"} if not (len(u) == 2 and u.isupper()) and u not in slugs}
