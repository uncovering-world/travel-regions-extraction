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
}


def rule(tmp_path, recognition=(), votes=(), statements=()):
    folder = tmp_path / "data" / "state-positions"
    folder.mkdir(parents=True)
    for (name, head), rows in zip(HEADS.items(), (recognition, votes, statements)):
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


def test_a_claim_to_a_whole_entry_is_a_claim_to_its_parts():
    """R067: a territory by an entry rule that nobody claims by itself is seen as the ISO entry it lies in is seen."""
    regions, views = {r["region_id"]: r for r in rows("regions.csv")}, {}
    for v in rows("views.csv"):
        views.setdefault(v["region_id"], {})[v["view"]] = v["country"]
    inside = [(rid, r["controller"]) for rid, r in regions.items() if r["basis"] == "entry rule" and r["controller"]
              and regions.get(r["controller"], {}).get("claimants")]
    assert inside
    for rid, whole in inside:
        assert views[rid] == views[whole] and regions[rid]["claimants"] == regions[whole]["claimants"], rid
    for rid, r in regions.items():
        if r["basis"] == "entry rule" and r["country_code"]:
            assert not regions.get(r["country_code"], {}).get("claimants"), rid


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
