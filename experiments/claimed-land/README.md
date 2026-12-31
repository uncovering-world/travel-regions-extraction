# Claimed land that is no territory yet: which of it can change the set?

**Question.** By the [requirements of Track Your Regions](https://github.com/uncovering-world/track-your-regions/blob/main/docs/vision/political-territory-set.md) (D104, R076) land whose claim is kept up is a territory, unless it holds no place, none is expected, and no known source has its outline. 101 of our 120 special places have a claimant other than the holder. For which of them does the claim have to be looked into?

**Related.** R050, R051, R069, R070, R076; D104, D105.

**What would change our mind.** A place of the catalogue inside land that is listed here as having none, or an outline in one of the sources below that was missed.

## Method

1. *Sources of outlines*, and no others (2026-12-31): our own (`data/custom-geometries`); Natural Earth 10m, disputed areas, the copy in `experiments/stage1-world-draft/cache` read 2026-10-03; World Polygons of the US State Department 11.4; GADM 4.1; OpenStreetMap, by the Wikidata id of the land (data of 2026-12-31 10:51 UTC) and the outlines cut from it in run 4 (Overture Maps 2026-12-16.0).
2. `inputs/outlines.csv`: for each land the source and the feature, matched by hand.
3. `count.py`: the catalogue's 24,784 places (2026-12-31) and the 3,967 expected ones that have a point, within 2, 10 and 30 km of the point that we have for the land. Where the outline was at hand, the places inside it were counted too.

## Result

| | lands |
|---|---|
| an outline in one of the sources | 57 |
| no outline, but a place in or at it: David Gareja, Preah Vihear, Ta Muen Thom and its neighbours | 3 |
| no outline, and too large or too vague for a point to say whether it holds a place: the Durand Line, KaNgwane and Ingwavuma, the Libyan claims in Algeria and Niger, the other stretches between Sudan and South Sudan | 5 |
| neither outline nor place: stays with its holder, marked with its claimants "not checked" | 36 |

Inside an outline lie two places: a bridge at Olivenza and the reserve of the Sapodilla Cayes.

## What it does not show

- Eleven lands have no point (`places.csv` is empty there). Five of them have an outline, two are among the large ones above; for Kpéaba, the island in the mouth of the Ntem, Sabanerwa and Sindabezi nobody has looked for a place.
- The expected places come from 37 surveyed regions, nearly all far from this land. That none was found near it says little.
- An outline "in a source" may be rough or cover a part only; the column `note` says where. For reefs that the sea covers it is open whether there is land at all.
- Whether the claim is kept up is not asked here. It is the next step, for 65 lands.

**Status:** concluded for this question, 2026-12-31.
