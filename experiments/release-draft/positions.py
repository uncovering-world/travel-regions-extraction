"""What a state that is not a party to a dispute says about a region, turned into its view (R065, R066; D084, D085).

In this order, the first that applies:
1. statement      — its latest statement (positions.csv) that the region belongs to a country; a later statement that it
                    takes no side makes the view unknown. Words of a fallen regime, or known only through a party, do not count.
                    Where nobody opened its statement: what two complete lists both report it to say (stated.csv).
2. recognises     — it recognises the entity that holds the region, or whose own ISO entry the region is: the entity's.
3. not_recognised — it does not recognise the breakaway entity: the country that claims the region (R065); and where an
                    unrecognised entity is the only claimant, the holder.
4. vote           — it voted for a UN resolution whose title, or whose text on the dispute itself, names the owner.
Otherwise the view is unknown.
"""
from __future__ import annotations

import csv
from pathlib import Path

ENTITY = {"XK": "area/kosovo"}                        # the state's code -> the region that is the state


class Positions:
    def __init__(self, repo: Path, names: dict[str, str]):
        def rows(name: str) -> list[dict]:
            with (repo / "data" / "state-positions" / name).open(encoding="utf-8", newline="") as handle:
                return list(csv.DictReader(handle))
        self.names = names
        self.recognition = {(r["entity"], r["state"]): r for r in rows("recognition.csv")}
        self.votes = {(r["region_id"], r["state"]): r for r in rows("votes.csv") if r["vote"] == "yes"}
        self.statements: dict[tuple[str, str], list[dict]] = {}
        for r in rows("positions.csv"):
            if r["position"] in ("belongs_to", "no_position") and r["regime"] == "same" and r["voice"] != "relayed":
                self.statements.setdefault((r["region_id"], r["state"]), []).append(r)
        self.listed = {(r["region_id"], r["state"]): r for r in rows("stated.csv")}
        self.viewers = {s for _, s in self.recognition} | {r["state"] for r in rows("votes.csv")}

    def name(self, party: str) -> str:
        return self.names.get(party, party.split("/", 1)[-1])

    def view(self, region: str, state: str, sides: dict[str, str], holder: str) -> tuple[str, str, str, str]:
        """(country, basis, evidence, source) of the region under the state's view; `sides` are the parties."""
        said = max(self.statements.get((region, state), []), key=lambda r: r["stated_on"], default=None)
        if said:
            if said["position"] == "no_position":
                return "unknown", "", "", ""
            return self.name(said["country"]), "statement", said["evidence"], said["source_url"]
        listed = self.listed.get((region, state))
        if listed:
            return self.name(listed["country"]), "statement", "secondary", listed["source_url"]
        own_entry = region if region.isupper() else ""
        for entity in dict.fromkeys(e for e in (own_entry, holder) if e):
            known = self.recognition.get((entity, state))
            if known and known["status"] == "recognises":
                return self.name(entity), "recognises", "secondary", known["source_url"]
        others = [p for p in sides if p != holder]
        if len(others) == 1:
            breakaway = ENTITY.get(holder, holder) == region
            for entity, country in ((holder, others[0]) if breakaway else ("", ""), (others[0], holder)):
                known = self.recognition.get((entity, state))
                if known and known["status"] != "recognises" and (entity.startswith("area/") or entity in ENTITY) and country:
                    return self.name(country), "not_recognised", "secondary", known["source_url"]
        vote = self.votes.get((region, state))
        if vote:
            return self.name(vote["owner"]), "vote", "secondary", vote["source_url"]
        return "unknown", "", "", ""
