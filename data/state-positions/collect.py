#!/usr/bin/env python3
"""Who recognises whom, from Wikipedia's lists at pinned revisions, and how states voted on resolutions about disputed
regions, from the UN Digital Library's voting records; and what every state says about whose a region is, where two complete
lists of it exist. Writes recognition.csv, votes.csv, stated.csv and LISTS.md.

    python3 data/state-positions/collect.py --latest --date YYYY-MM-DD   # move the pins to the current revisions, then build
    python3 data/state-positions/collect.py [--check]                    # rebuild from the pins; --check only compares

One row per (entity, state), with the heading of the list it stands in: recognises, withdrew, or not_recognised. `not_recognised` rests on a list that is complete:
the state stands in its table of non-recognisers, or it is a UN member missing from a list that names every recogniser.
It says that no recognition took place, not that the state said anything. The build stops when a table, a sentence or a
country name it expects is missing; where a list's own total differs from the rows counted, LISTS.md says so.

A vote is not a statement of whose a region is. `owner` is the country that the resolution's title, or its text on the dispute itself, gives it to
("The occupied Syrian Golan"); what a yes to such a text means for a view is the owner's rule. The Assembly
votes on these texts every year: for a new edition put the newest resolution and its record into lists.json.

A row of stated.csv says that a state calls the region part of a country, and it is there only if both lists say so. Where they
differ, LISTS.md names the state: somebody opens its own statement and enters it in positions.csv, or its view stays unknown.
"""
from __future__ import annotations

import argparse
import csv
import html
import io
import json
import re
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ElementTree
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "names"))
import lists  # noqa: E402
CACHE = ROOT / "cache" / "html"
AGENT = "ctr-state-positions/0.1 (https://github.com/uncovering-world/travel-regions-extraction)"
COLUMNS = ["entity", "state", "status", "since", "withdrawn_on", "source_url", "listed_under", "quote", "read_on"]
MONTHS = {m: n for n, m in enumerate("January February March April May June July August September October November December".split(), 1)}


def api(**query) -> dict:
    url = "https://en.wikipedia.org/w/api.php?" + urllib.parse.urlencode({**query, "format": "json", "formatversion": 2})
    for wait in (3, 10, 0):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": AGENT}), timeout=40) as response:
                return json.load(response)
        except OSError:
            if not wait:
                raise
            time.sleep(wait)
    raise AssertionError


def page(revision: int) -> str:
    CACHE.mkdir(parents=True, exist_ok=True)
    kept = CACHE / f"{revision}.html"
    if not kept.exists():
        kept.write_text(api(action="parse", oldid=revision, prop="text")["parse"]["text"], encoding="utf-8")
        time.sleep(0.5)
    return kept.read_text(encoding="utf-8")


def text(markup: str) -> str:
    """The visible text, made the way verify_quotes.py makes it, so that a quote is found again."""
    markup = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", markup, flags=re.S)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", markup))).strip()


def bare(markup: str) -> str:
    """The text without footnote marks."""
    return re.sub(r"\s+", " ", re.sub(r"\[ [^\]]{1,12} \]", " ", text(markup))).strip()


def dates(cell: str) -> str:
    """The last date of a cell, as YYYY, YYYY-MM or YYYY-MM-DD; empty if it has none."""
    found = re.findall(r"(?:(?:(\d{1,2}) )?(%s) )?\b(\d{4})\b" % "|".join(MONTHS), cell)
    if not found:
        return ""
    day, month, year = found[-1]
    return "-".join([year] + ([f"{MONTHS[month]:02d}"] if month else []) + ([f"{int(day):02d}"] if day else []))


def grid(body: str) -> list[tuple[str, list[str]]]:
    """The rows of a table as (row markup, cells); a cell that spans rows or columns is repeated in each."""
    rows, open_cells = [], {}                        # open_cells: column -> (rows still to fill, cell)
    for row in re.findall(r"<tr.*?</tr>", body, re.S):
        fresh, cells = re.findall(r"<t[dh](?=[ >]).*?</t[dh]>", row, re.S), []
        while fresh or len(cells) in open_cells:
            if len(cells) in open_cells:
                left, cell = open_cells.pop(len(cells))
                if left > 1:
                    open_cells[len(cells)] = (left - 1, cell)
                cells.append(cell)
                continue
            cell = fresh.pop(0)
            tag = cell[:cell.index(">")]
            down, across = (int(m[1]) if (m := re.search(r'%s="?(\d+)' % name, tag)) else 1 for name in ("rowspan", "colspan"))
            for _ in range(across):
                if down > 1:
                    open_cells[len(cells)] = (down - 1, cell)
                cells.append(cell)
        rows.append((row, cells))
    return rows


def tables(markup: str) -> list[tuple[str, list[str], list[tuple[str, list[str]]]]]:
    """Every wikitable: the heading above it, its column names, and its rows as (row markup, cells)."""
    heads = [(m.start(), bare(m[2])) for m in re.finditer(r"<h([2-6])[^>]*>(.*?)</h\1>", markup, re.S)]
    result = []
    for m in re.finditer(r'<table[^>]*class="[^"]*wikitable', markup):
        rows = grid(markup[m.start():markup.find("</table>", m.start())])
        above = [h for at, h in heads if at < m.start()]
        result.append((above[-1] if above else "", [bare(c) for c in rows[0][1]], [r for r in rows[1:] if "<td" in r[0]]))
    return result


class Codes:
    def __init__(self, config: dict):
        names = lists.cldr()
        self.known = {self.key(n): c[:2] for c, n in names.items() if re.match(r"[A-Z]{2}(-|$)", c)}
        self.known |= {self.key(n): c for n, c in config["names"].items()}

    @staticmethod
    def key(name: str) -> str:
        name = name.replace("’", "'").replace("&", "and").replace("St.", "Saint")
        return re.sub(r"\s*\(.*\)$", "", name).strip().lower() if not name.startswith("Taiwan") else name.lower()

    def __call__(self, name: str) -> str | None:
        return self.known.get(self.key(name))


def link(article: str, config: dict) -> str:
    return ("https://en.wikipedia.org/w/index.php?title=" + urllib.parse.quote(article.replace(" ", "_"), safe="/:_")
            + f"&oldid={config['revisions'][article]}")


def quoted(sentence: str, page_text: str, where: str) -> str:
    if sentence not in page_text:
        raise SystemExit(f"{where}: the sentence is no longer in the article: {sentence!r}")
    return sentence


def build(config: dict) -> tuple[list[dict], list[str]]:
    codes, rows, notes, unnamed = Codes(config), [], [], []
    un_table = max(tables(page(config["revisions"][config["un_members"]["article"]])), key=lambda t: len(t[2]))
    members = {codes(bare(cells[0])): bare(cells[0]) for _, cells in un_table[2]}
    if None in members or len(members) != config["un_members"]["count"]:
        raise SystemExit(f"UN members: {len(members)} read; without a code: {[bare(c[0]) for _, c in un_table[2] if not codes(bare(c[0]))]}")
    for spec in config["lists"]:
        entity, article = spec["entity"], spec["article"]
        markup, url = page(config["revisions"][article]), link(article, config)
        got: dict[str, dict] = {}

        def put(state: str, status: str, quote: str, source: str = url, since: str = "", withdrawn: str = "",
                heading: str = "") -> None:
            if state in got and got[state]["status"] != status:
                raise SystemExit(f"{entity} / {state}: both {got[state]['status']} and {status}")
            got[state] = {"entity": entity, "state": state, "status": status, "since": since, "withdrawn_on": withdrawn,
                          "source_url": source, "listed_under": heading, "quote": quote, "read_on": config["read_on"]}

        waiting = {h: list(s) for h, s in spec.get("tables", {}).items()}
        for heading, columns, body in tables(markup):
            letter = "letter" if re.fullmatch(r"[A-Z]|Other states and entities", heading) else heading
            if not waiting.get(letter):
                continue
            status = waiting[letter][0] if letter == "letter" else waiting[letter].pop(0)
            at = next(n for n, c in enumerate(columns) if re.match(r"(State|Country|Name)\b", c))
            for markup_row, cells in body:
                name = re.sub(r"\s*\(.*\)$", "", bare(cells[at]))
                if name in config["not_a_state"]:
                    continue
                named = [n for n in ("Abkhazia", "South Ossetia") if n in name] if spec.get("named") else []
                states = [codes(n) for n in named] if len(named) == 2 else [codes(name)]
                if None in states:
                    unnamed.append(f"{entity}: {name!r} under {heading!r}")
                    continue
                when = bare(cells[at + 1]) if status != "not_recognised" else ""
                if spec.get("named"):       # one table for two entities: the date cell says which, if not both
                    if "(" in when and spec["named"] not in when:
                        continue
                    part = re.search(r"([^()]*)\(%s\)" % spec["named"], when)
                    when = part[1] if part else when
                until = dates(bare(cells[at + 2])) if status == "withdrew" and not spec.get("named") else ""
                for state in states:
                    if state != entity:
                        put(state, status, text(markup_row)[:240].strip(), since=dates(when), withdrawn=until, heading=heading)
        missing = [h for h, left in waiting.items() if left and (h != "letter" or "not_recognised" not in {g["status"] for g in got.values()})]
        if missing:
            raise SystemExit(f"{entity}: tables not found in {article}: {missing}")
        if "sentence" in spec:
            status, states, sentence = spec["sentence"]
            for state in states:
                put(state, status, quoted(sentence, text(markup), entity))
        if "rest" in spec:
            status, sentence, *other = spec["rest"]
            source = other[0] if other else article
            quote = quoted(sentence, text(page(config["revisions"][source])), entity)
            for state in members:
                if state not in got and state not in spec["party"] and state != entity:
                    put(state, status, quote, link(source, config))
        for state in spec["party"]:        # the parties' own claims are in the register of disputed areas
            got.pop(state, None)
        count = {s: sum(g["status"] == s and g["state"] in members for g in got.values()) for s in ("recognises", "withdrew", "not_recognised")}
        notes.append(f"- `{entity}`: UN members — {count['recognises']} recognise, {count['withdrew']} withdrew, "
                     f"{count['not_recognised']} have not recognised; {len(got) - sum(count.values())} others listed.")
        if "stated" in spec:
            source = spec.get("stated_in", article)
            stated = re.search(spec["stated"], text(page(config["revisions"][source])))
            if not stated:
                raise SystemExit(f"{entity}: the total is no longer stated in {source}")
            if int(stated[1]) != count["recognises"]:
                notes.append(f"  - **differs**: “{source}” says {stated[1]}.")
        lacking = sorted(set(members) - set(got) - set(spec["party"]) - {entity})
        if lacking:
            notes.append(f"  - UN members the lists do not mention: {', '.join(lacking)}.")
        rows += sorted(got.values(), key=lambda r: r["state"])
    if unnamed:
        raise SystemExit("names without a code; add them to names in lists.json:\n" + "\n".join(unnamed))
    return rows, notes


MARC = {"m": "http://www.loc.gov/MARC21/slim"}
VOTES = {"Y": "yes", "N": "no", "A": "abstain", None: "absent"}


def roll_calls(config: dict, fresh: bool) -> tuple[list[dict], list[str]]:
    """The UN Digital Library's voting records: MARC field 967 is one member state ($c its ISO 3166-1 alpha-3 code, $d its
    vote, absent if it did not vote), 996 the totals, 791 the resolution, 992 the day."""
    codes, rows, notes = Codes(config), [], []
    un_table = max(tables(page(config["revisions"][config["un_members"]["article"]])), key=lambda t: len(t[2]))
    members = {codes(bare(cells[0])) for _, cells in un_table[2]}
    alpha2 = {r["alpha_3"]: r["alpha_2"] for r in lists.iso()}
    for spec in config["votes"]:
        kept = CACHE / (spec["resolution"].replace("/", "-") + ".xml")
        if fresh or not kept.exists():
            CACHE.mkdir(parents=True, exist_ok=True)
            with urllib.request.urlopen(urllib.request.Request(spec["url"] + "/export/xm", headers={"User-Agent": AGENT}), timeout=40) as response:
                kept.write_bytes(response.read())
        record = ElementTree.fromstring(kept.read_bytes())

        def field(tag: str, code: str) -> str:
            return record.findtext(f".//m:datafield[@tag='{tag}']/m:subfield[@code='{code}']", "", MARC).strip()
        title, day = field("245", "a").rstrip(" :"), field("992", "a")
        if (field("791", "a"), title) != (spec["resolution"], spec["title"]):
            raise SystemExit(f"{spec['resolution']}: the record is {field('791', 'a')} {title!r}")
        voted: dict[str, str] = {}
        former: list[str] = []
        for state in record.findall(".//m:datafield[@tag='967']", MARC):
            cell = {x.get("code"): x.text for x in state}
            if cell["c"] in spec.get("former", []):          # a member of that day whose code is no state's today: counted, no row
                former.append(VOTES[cell.get("d")])
                continue
            code = config["continued"].get(cell["c"]) or alpha2.get(cell["c"])   # the state that continued the same membership
            if not code or code in voted:
                raise SystemExit(f"{spec['resolution']}: no code for {cell} or a second row")
            voted[code] = VOTES[cell.get("d")]
        then = spec.get("members_then")                      # an old roll call: fewer members, each of them known by number
        if len(voted) + len(former) != then or not set(voted) <= members if then else set(voted) != members:
            raise SystemExit(f"{spec['resolution']}: the roll call and the UN members differ: {sorted(set(voted) ^ members)}")
        counts = {vote: sum(v == vote for v in [*voted.values(), *former]) for vote in VOTES.values()}
        stated = {vote: int(field("996", code) or 0) for vote, code in zip(VOTES.values(), "bcde")}
        if counts != stated:
            raise SystemExit(f"{spec['resolution']}: {counts} counted, {stated} stated")
        rows += [{"region_id": region, "state": state, "vote": voted[state], "resolution": spec["resolution"], "title": spec["title"],
                  "owner": spec["owner"], "voted_on": day, "source_url": spec["url"], "read_on": config["read_on"]}
                 for region in spec["regions"] for state in sorted(voted)]
        total = ", ".join(f"{count} {vote}" for vote, count in counts.items())
        notes.append(f"- {spec['resolution']}, {day} ({', '.join(f'`{x}`' for x in spec['regions'])}): {total}."
                     + (f" The title is neutral; the text says whose the land is ({spec['text_url']}): \"{spec['text']}\"." if "text" in spec else ""))
    return rows, notes


def grouped(markup: str, spec: dict) -> dict[str, str]:
    """The table whose heading rows are the groups of a list and whose other cells are its members: name -> group."""
    for table in re.findall(r"<table.*?</table>", markup, re.S):
        heads = [bare(h) for h in re.findall(r"<th.*?</th>", table, re.S)]
        if heads[::2] == list(spec["groups"]) and heads[1::2] == [f"{n} UN member states" for n in spec["groups"].values()]:
            break
    else:
        raise SystemExit(f"{spec['name']}: no table with the groups {spec['groups']}")
    group, found = "", {}
    for kind, cell in re.findall(r"<t([hd])(?=[ >])(.*?</t[hd]>)", table, re.S):
        name = bare("<x" + cell)
        if kind == "h":
            group = name if name in spec["groups"] else group
        elif name:
            found[name] = group
    counts = {g: sum(x == g for x in found.values()) for g in spec["groups"]}
    if counts != spec["groups"]:
        raise SystemExit(f"{spec['name']}: {counts} counted, {spec['groups']} stated")
    return found


def what_states_say(config: dict, fresh: bool) -> tuple[list[dict], list[str]]:
    """The states that both of two complete lists report as calling a region part of a country."""
    codes, rows, notes = Codes(config), [], []

    def coded(names, where: str) -> dict[str, str]:
        lost = [n for n in names if not codes(n) and n not in config["not_a_state"]]
        if lost:
            raise SystemExit(f"{where}: names without a code; add them to names in lists.json: {lost}")
        return {codes(n): n for n in names if codes(n)}

    for spec in config["stated"]:
        other = spec["compared_with"]
        kept = CACHE / other["cache_file"]
        if fresh or not kept.exists():
            CACHE.mkdir(parents=True, exist_ok=True)
            with urllib.request.urlopen(urllib.request.Request(other["url"], headers={"User-Agent": AGENT}), timeout=60) as response:
                kept.write_bytes(response.read())
        groups = grouped(kept.read_text(encoding="utf-8"), other)
        second = {s: groups[n] for s, n in coded(groups, other["name"]).items()}
        table = [body for heading, _, body in tables(page(config["revisions"][spec["article"]])) if heading == spec["table"]]
        if len(table) != 1:
            raise SystemExit(f"{spec['article']}: {len(table)} tables under {spec['table']!r}")
        cells = {re.sub(r" \d+$", "", bare(c[0])): bare(c[1]) for _, c in table[0]}       # "Afghanistan 3": a note's number
        first = {s: cells[n] for s, n in coded(cells, spec["article"]).items()}
        yes = {s for s, g in second.items() if g in other["say_so"]}
        rows += [{"region_id": spec["region"], "state": s, "country": spec["country"], "source_url": link(spec["article"], config),
                  "quote": first[s][:600].strip(), "compared_with": other["url"], "group": second[s], "read_on": config["read_on"]}
                 for s in sorted(yes & set(first))]
        names = lambda states: ", ".join(sorted(states)) or "none"  # noqa: E731
        notes += [f"- `{spec['region']}`, part of {spec['country']}: {len(yes & set(first))} states by both lists, "
                  f"“{spec['article']}” and {other['name']}.",
                  f"  - Only the first: {names(set(first) - yes)}.", f"  - Only the second: {names(yes - set(first) - {spec['country']})}."]
    return rows, notes


def rendered(rows: list[dict]) -> str:
    out = io.StringIO()
    writer = csv.DictWriter(out, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return out.getvalue()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--latest", action="store_true")
    parser.add_argument("--date", help="the day the articles are read, with --latest")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    config = json.loads((ROOT / "lists.json").read_text(encoding="utf-8"))
    pins = ROOT / "pins.json"
    if not args.latest:
        config |= json.loads(pins.read_text(encoding="utf-8"))
    if args.latest:
        if not re.fullmatch(r"\d{4}-\d\d-\d\d", args.date or ""):
            parser.error("--latest needs --date YYYY-MM-DD")
        titles = {config["un_members"]["article"]} | {s[k] for s in config["lists"] for k in ("article", "stated_in") if k in s}
        titles |= {s["article"] for s in config["stated"]}
        titles |= {s["rest"][2] for s in config["lists"] if len(s.get("rest", [])) > 2}
        config["revisions"] = {p["title"]: p["revisions"][0]["revid"] for p in api(
            action="query", prop="revisions", rvprop="ids", titles="|".join(sorted(titles)))["query"]["pages"]}
        config["read_on"] = args.date
    rows, notes = build(config)
    votes, vote_notes = roll_calls(config, args.latest)
    stated, stated_notes = what_states_say(config, args.latest)
    report = "\n".join(["# Recognition lists and votes", "", "Generated by `collect.py`; do not edit.", "",
                        f"Read {config['read_on']}, at the revisions in `pins.json`. {len(rows)} rows.", "", *notes, "",
                        "## Votes", "", *vote_notes, "",
                        "## What states say, by two complete lists", "", *stated_notes]) + "\n"
    made = {"recognition.csv": rendered(rows), "votes.csv": rendered(votes), "stated.csv": rendered(stated), "LISTS.md": report}
    if args.check:
        stale = [n for n, body in made.items() if not (ROOT / n).exists() or (ROOT / n).read_text(encoding="utf-8") != body]
        print(f"out of date: {', '.join(stale)}" if stale else "up to date")
        return 1 if stale else 0
    for name, body in made.items():
        (ROOT / name).write_text(body, encoding="utf-8")
    if args.latest:
        body = json.dumps({k: config[k] for k in ("read_on", "revisions")}, ensure_ascii=False, indent=2, sort_keys=True)
        pins.write_text(body + "\n", encoding="utf-8")
    print("\n".join(notes + vote_notes + stated_notes))
    return 0


if __name__ == "__main__":
    sys.exit(main())
