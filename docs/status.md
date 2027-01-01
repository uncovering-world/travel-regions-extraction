# Status

Updated: 2027-01-01.

## Focus

The first release of the political territory set (Stage 1; names: R068) for Track Your Regions (TYR): **the 2026 edition**, cutoff 2026-12-31; the next one is the end of 2027 (D049). It is what TYR needs to build points of view. The rules are decided (D038–D113 in [decisions.md](decisions.md), R045–R079 in [spec.md](spec.md)); the agent decides on further ones by the criteria of [deciding.md](deciding.md) (D111). The [release candidate](../experiments/release-draft/README.md) can be inspected on a local map ([tools/map-viewer](../tools/map-viewer/)). Issue [#31](https://github.com/uncovering-world/travel-regions-extraction/issues/31).

## State of the candidate

- **314 territories** by the [requirements of Track Your Regions](https://github.com/uncovering-world/track-your-regions/blob/main/docs/vision/political-territory-set.md) (D104, R076; adopted 2026-12-31, to be tried): 249 entries of ISO, 58 where states disagree whose the land is, 5 zones of their own, 2 that nobody claims. An entry rule makes no territory (D101), nor does a lease (D105). By name, against the 342 of 27 December: [2026-changes.md](releases/2026-changes.md).
- One page of rules, [process/rules.md](../process/rules.md), and `process/4-decide.py` decide the list. The format of the package is 2.0.0.
- Claims were searched at the places of the consumer and at the best-known lands. 67 lands are "not checked" and stand with their holder; about 35 of them have an outline, none of those holds a place.
- A place at the land, but no outline of the land in any source: Preah Vihear and David Gareja. The temple and the monastery themselves stand in the right country.
- Catalogue places near a border: the 60 that GADM and the State Department put into different countries were gone through (TYR's session measured them, [track-your-regions#3387](https://github.com/uncovering-world/track-your-regions/issues/3387)); outlines were added where GADM was wrong. Bridges and tunnels stand in two countries by nature. Within 1 km of a place the border follows the State Department (D106), by a script, for 276 places; eight beside disputed land are left to its outlines.
- Known gaps for the release notes: in the [package's README](../experiments/release-draft/README.md#known-gaps-of-the-2026-edition).

## Experiment at work

- [Run 5](../experiments/from-nothing/README.md#run-5-the-whole-set-stage-by-stage), the whole set from nothing by one version of the pages (D110): stages A and B passed on 2027-01-01. The words mended by D112 and D113 are tried on the lands they touch; then stage C (outlines, views of the states, the package).
- [from-nothing](../experiments/from-nothing/README.md) and the trial of 2026-12-30 on 11 countries ([#49](https://github.com/uncovering-world/travel-regions-extraction/issues/49)): two separate collectors gave the same answer to "who holds it, who claims it" for 39 of 41 lands, one short of the bar. **The second trial, 2026-12-31, on 11 other countries with the mended page: 23 of 23 lands with places the same, the bar is passed** ([part 3](../experiments/per-place-questions/README.md#part-3-the-second-trial-with-the-mended-page-done-2026-12-31)). The third, the same day, on the six lands that nobody had been asked about: 8 of 9 parts the same, passed by the one difference allowed ([trial-3.md](../experiments/per-place-questions/trial-3.md)). Reproducibility is measured by these answers for land with places (D103), and by the points of view (99.6% in run 4).

## Waiting for the owner

- Nothing on the rules. At the end of run 5: the rules on one page, whom to ask as the person from outside, and the word that the package is released (D094).
- The consumer's page of requirements says that only an act in force ends a claim; D112 adds the word of the claimant's own government. The session that keeps that page asks the owner.
- A set for a past year. The owner asked on 2027-01-01 whether the world of about 2020 could be made, so that people who were in Nagorno-Karabakh can mark it. First look: `process/2-lists.py --day 2020-09-01` finds it in four lists, and Natural Earth 4.1.0 has its outline; the pages speak of "the day of the edition" everywhere. Not tried: who said what by that day (steps 3 and 6), the base map and the ISO list of that time. The end of 2019 would do for the owner. To be settled: how the consumer shows two years side by side. Not now: the release of 2026 comes first (owner, 2027-01-01).
- When the search for the travel canon's method starts ([#28](https://github.com/uncovering-world/travel-regions-extraction/issues/28), #33–#45); it does not need the release to be tagged.
- Open questions: Q013, Q015, Q016, Q018, Q019, Q020; Q024 items 1–6 belong to [#44](https://github.com/uncovering-world/travel-regions-extraction/issues/44).

## Next step

**Reproducibility comes first (D094).**

1. The [fourth trial](../experiments/per-place-questions/trial-4.md) (20 hard lands, the page frozen, a second model) is done: both finders gave the same answer on 20 of 20. Three of the common answers differ from the edition: Kashmir (settled by D109 on 2027-01-01: Pakistan is a claimant, as in the edition; the page says now what a claim is), the Korean zone and the ridge of David Gareja (both mended on 2027-01-01: the North, which by its constitution of 2026 claims nothing south of the demarcation line, is no claimant of the zone, so its view of the zone is not given; cutting the zone along that line would give the view for each half, but R052 forbids it. Georgia keeps up its claim to the ridge, which has no outline). Then the owner's word that reproducibility is shown. The two lands on which both collectors of the second trial differed from the edition were read again on 2026-12-31, and the edition was corrected: Estonia keeps up no claim to Pechory and Ivangorod, the Philippines claim the east of Sabah only. So was the British base areas in Cyprus, on which both collectors of the first trial had differed: Cyprus calls them colonial but does not say that the land is its own (all three made by the agent under the owner's delegation; the owner was told on 2026-12-31). In the third trial both collectors saw no Spanish claim to the Rock, because the page said that a treaty ends a claim and not that a later demand is a new one; the edition keeps the claim, and the page is mended (how rule 11 is read, by the agent; for the owner's look at the rules).
2. The owner reviews the rules ([process/rules.md](../process/rules.md)); a person from outside reads five to ten places by them; release. The trials show that the answers repeat, not that they are right (on Gibraltar both collectors agreed on a wrong one); the review and that person are the check of right. Gibraltar, the west of Sabah and Pechory are to be among the places, since they were changed last. The task for that person is ready: eight places of the catalogue, among them those three, three more hard ones and two drawn by lot where nobody disputes the land; rules, places and questions without our answers, for about an hour. It names places, so it is kept outside the repository (`~/.cache/ctr-from-nothing/outside-reader/`). The owner is shown only the rules where another choice is possible, one at a time, in the conversation (the agent read the page through on 2027-01-01: four such rules, 2, 5, 10 and 23).
3. For the next edition: the United States and Greenland. Words of a claim were found for one year, 2026; a second year would make it one ([trial-6.md](../experiments/per-place-questions/trial-6.md)).
4. The rest of the unchecked claims, those with an outline first; lower than the above, since nobody goes there.

Work that needs no decision, in this order:

1. Archive copies: 8 of the 21 missing ones were made on 2026-12-31; 13 pages are refused by the archive or by our reader (`archive_sources.py --dry-run` lists them).
2. Third states' views are done for this edition: Taiwan, Kashmir and Western Sahara by their sources; the part of Belize that Guatemala claims by a vote of 1980 (D107, made by the agent under the owner's delegation; the owner is to be told); for the other 14 territories with places no list of states was found, so their views stay unknown ([what was searched](../data/state-positions/README.md)).

Also:

1. News before the cutoff, read on 2026-12-31 at 00:40: the daily summaries of the English Wikipedia ([Portal:Current events](https://en.wikipedia.org/wiki/Portal:Current_events/December_2026)) for 20 to 30 December name no annexation, no border treaty in force, no new recognition and no land handed over. The war in Ukraine goes on (a Christmas ceasefire of a few days expired; Ukraine reports three villages retaken on 21 December), and so do the fighting in Yemen, Sudan and eastern Congo. Nothing was found on Kafia Kingi or on a further reading of the Israeli bills; the searches brought only older pages. The summary of 31 December, read on 2027-01-01 at 00:05, names nothing of the kind either (mines in the Red Sea, an air strike in Gedaref); it may still be added to.
2. After the release, additions that break no loader: special places with their shapes and holders, markers, the table from the previous release ([#48](https://github.com/uncovering-world/travel-regions-extraction/issues/48)).

## Good to know

- How precise a border must be: exact within 1 km of a place, with the source named (D106); borders inside a country and coasts are open ([track-your-regions#3387](https://github.com/uncovering-world/track-your-regions/issues/3387)); no hand work on strips that meet none of its conditions.
- UCDP's conflict data end in 2025: 2026 is unknown, not quiet.
- Known GADM defects for Stage 2: Lake Erie filed wholly under Ohio on the United States' side, Uttarakhand and Himachal Pradesh listed three times each, a Ukrainian unit named "?" (#45).
- Tools: Python with shapely and pyproj is `~/.cache/ctr-env/py314/bin/python` (3.14, installed by uv; the system went to 3.15 on 2026-12-23, and the older environments broke). Which territory every place of the consumer stands in, at full precision: `check_points.py <points.tsv> <placed.csv>`. Drawing the map takes about ten minutes and goes through `~/.cache/tyr-heavy.lock`; TYR shares the machine. Catalogue points are a read-only snapshot under `~/tyr-scratch/real-points/`; OpenStreetMap extracts come from the Syncer session, one request per planet pass.
- Long term: a release for every year from 2000 ([#30](https://github.com/uncovering-world/travel-regions-extraction/issues/30)).
