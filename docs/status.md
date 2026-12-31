# Status

Updated: 2026-12-31.

## Focus

The first release of the political territory set (Stage 1; names: R068) for Track Your Regions (TYR): **the 2026 edition**, cutoff 2026-12-31; the next one is the end of 2027 (D049). It is what TYR needs to build points of view. The rules are decided (D038–D106 in [decisions.md](decisions.md), R045–R076 in [spec.md](spec.md)). The [release candidate](../experiments/release-draft/README.md) can be inspected on a local map ([tools/map-viewer](../tools/map-viewer/)). Issue [#31](https://github.com/uncovering-world/travel-regions-extraction/issues/31).

## State of the candidate

- **317 territories** by the [requirements of Track Your Regions](https://github.com/uncovering-world/track-your-regions/blob/main/docs/vision/political-territory-set.md) (D104, R076; adopted 2026-12-31, to be tried): 249 entries of ISO, 61 where states disagree whose the land is, 5 zones of their own, 2 that nobody claims. An entry rule makes no territory (D101), nor does a lease (D105). By name, against the 342 of 27 December: [2026-changes.md](releases/2026-changes.md).
- One page of rules, [process/rules.md](../process/rules.md), and `process/4-decide.py` decide the list. The format of the package is 2.0.0.
- Claims were searched at the places of the consumer and at the best-known lands. 67 lands are "not checked" and stand with their holder; about 35 of them have an outline, none of those holds a place.
- A place at the land, but no outline of the land in any source: Preah Vihear and David Gareja. The temple and the monastery themselves stand in the right country.
- Catalogue places near a border: the 60 that GADM and the State Department put into different countries were gone through (TYR's session measured them, [track-your-regions#3387](https://github.com/uncovering-world/track-your-regions/issues/3387)); outlines were added where GADM was wrong. Bridges and tunnels stand in two countries by nature. Within 1 km of a place the border follows the State Department (D106), by a script, for 276 places; eight beside disputed land are left to its outlines.
- Known gaps for the release notes: in the [package's README](../experiments/release-draft/README.md#known-gaps-of-the-2026-edition).

## Experiment at work

- [from-nothing](../experiments/from-nothing/README.md) and the trial of 2026-12-30 on 11 countries ([#49](https://github.com/uncovering-world/travel-regions-extraction/issues/49)): two separate collectors gave the same answer to "who holds it, who claims it" for 39 of 41 lands, one short of the bar. Reproducibility is measured by these answers for land with places (D103), and by the points of view (99.6% in run 4).

## Waiting for the owner

- The word to start the next trial, once the page for collectors is mended and the allowed number of differences is written down.
- After reproducibility is shown: the review of the rules, then the word that the package is released (D094). Then manifest `status` `release`, a tag, and a message to TYR's Syncer session. `added_land_D081` (1 GB, derived from GADM) stays out of git and is handed over on this machine.
- May a roll call count by the text of the resolution when its title is neutral (R066 looks at the title)? The case: the part of Belize that Guatemala claims, [A/RES/35/20](https://digitallibrary.un.org/record/629380) of 1980-11-11, 139 for, none against; the text reaffirms Belize's territorial integrity. The vote is 46 years old, so its date would have to stand beside it. Holds up nothing.
- When the search for the travel canon's method starts ([#28](https://github.com/uncovering-world/travel-regions-extraction/issues/28), #33–#45); it does not need the release to be tagged.
- Open questions: Q013, Q015, Q016, Q018, Q019, Q020; Q024 items 1–6 belong to [#44](https://github.com/uncovering-world/travel-regions-extraction/issues/44).

## Next step

**Reproducibility comes first (D094).**

1. The page for collectors is mended ([page-2.md](../experiments/per-place-questions/page-2.md)). The trial of it, on other countries, half of them without a known dispute; the bar is written down before.
2. The owner reviews the rules ([process/rules.md](../process/rules.md)); a person from outside reads five to ten places by them; release.
3. The rest of the unchecked claims, those with an outline first; lower than the above, since nobody goes there.

Work that needs no decision, in this order:

1. The daily summary of 31 December, once the day is over. The archive copies that failed are being asked for again.
2. Third states' views are done for this edition: Taiwan, Kashmir and Western Sahara by their sources; for the other 16 territories with places no list of states was found, so their views stay unknown ([what was searched](../data/state-positions/README.md)).

Also:

1. News before the cutoff, read on 2026-12-31 at 00:40: the daily summaries of the English Wikipedia ([Portal:Current events](https://en.wikipedia.org/wiki/Portal:Current_events/December_2026)) for 20 to 30 December name no annexation, no border treaty in force, no new recognition and no land handed over. The war in Ukraine goes on (a Christmas ceasefire of a few days expired; Ukraine reports three villages retaken on 21 December), and so do the fighting in Yemen, Sudan and eastern Congo. Nothing was found on Kafia Kingi or on a further reading of the Israeli bills; the searches brought only older pages. The summary of 31 December is to be read after that day.
2. After the release, additions that break no loader: special places with their shapes and holders, markers, the table from the previous release ([#48](https://github.com/uncovering-world/travel-regions-extraction/issues/48)).

## Good to know

- How precise a border must be: exact within 1 km of a place, with the source named (D106); borders inside a country and coasts are open ([track-your-regions#3387](https://github.com/uncovering-world/track-your-regions/issues/3387)); no hand work on strips that meet none of its conditions.
- UCDP's conflict data end in 2025: 2026 is unknown, not quiet.
- Known GADM defects for Stage 2: Lake Erie filed wholly under Ohio on the United States' side, Uttarakhand and Himachal Pradesh listed three times each, a Ukrainian unit named "?" (#45).
- Tools: Python with shapely and pyproj is `~/.cache/ctr-env/py314/bin/python` (3.14, installed by uv; the system went to 3.15 on 2026-12-23, and the older environments broke). Which territory every place of the consumer stands in, at full precision: `check_points.py <points.tsv> <placed.csv>`. Drawing the map takes about ten minutes and goes through `~/.cache/tyr-heavy.lock`; TYR shares the machine. Catalogue points are a read-only snapshot under `~/tyr-scratch/real-points/`; OpenStreetMap extracts come from the Syncer session, one request per planet pass.
- Long term: a release for every year from 2000 ([#30](https://github.com/uncovering-world/travel-regions-extraction/issues/30)).
