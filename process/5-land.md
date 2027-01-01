# Step 5: find the land of each territory

**Tried as a whole by run 5 on 2027-01-01; the line near a place was mended after it.**

You start from `catalogue.csv`, `countries.csv`, `places.csv`, `facts.csv` and `decided.csv`. The result is a map of the world's countries, and an outline for each place that this map does not draw as you need it. You never draw a line yourself: every line comes from a source.

## 1. The base map

Take one published dataset that draws the land of the whole world as polygons, one or more for each country. Among those you find, take the one with the most vertices that has all of this (the script needs about five times the size of the GeoJSON file in memory; if your computer has less, say so in the report, with the map that you left out):

1. it covers all land, Antarctica too, and ends at the coast, not at sea borders;
2. its terms allow you to publish what you make from it;
3. its publisher names its version and says how its borders were made;
4. it draws disputed land as polygons of its own instead of giving it silently to one side;
5. it has land for every entry of `countries.csv`; up to five missing ones may come from another dataset: an outline in `land.csv` with the entry's code in `to`, and in `from` the country within which the base map draws it.

Write `base.geojson` (longitude and latitude, WGS 84), each feature with a property `feature` that is unique, and `base.csv`: `feature,name,to,why`, one row for each feature. `to` is a code of `countries.csv`. For a feature that is not simply a country's land, `to` is the code of its holder by `facts.csv`, and `why` says how you know; if the holder has no code, the state from which the land broke away; if nobody holds it, a neighbour. In these two cases it needs an outline below.

## 2. The outlines

Go through every row of `places.csv`:

| The place | What to do |
|---|---|
| is all the land of an entry of `countries.csv` | a row in `land.csv` with `source` = `entry` and the code in `to`; no outline |
| is a territory by `decided.csv` | an outline; `to` = the place's name |
| is not, "… a place of the consumer lies there: it needs an outline" | look for an outline beyond the list too; `to` = the place's name |
| is not, for another reason, and the base map gives its land to somebody else than `drawn_with` in `decided.csv` says | an outline; `to` = that code |
| any other | nothing |

Whose land is a place that is no territory? `drawn_with` names a holder or claimant. If that party has a territory of its own beside the place (Ladakh beside Siachen), the land goes to that territory and not to the entry: `to` is the name of the territory of that party with the longest common border. The same holds for land of a dependency that has an entry of its own. If `drawn_with` is empty, or if no source has a line around the place, the land stays as the base map has it. Name these places in the report.

If no source on the list below has a polygon of a place that step 4 calls a territory, add two rows for it to `facts.csv` and run step 4 again: `drawn` = `no`, with "no outline found" in `doubt`; and `places` = `yes` if a place of `catalogue.csv` lies within 2 km of the point in `places.csv`, or if the claim is known to cover one, otherwise `no`. A place without a row `drawn` counts as drawn. List these places in the report.

- *For `no` (invented):* a treaty between Ruritania and Graustark describes the edge of the Orsa valley by streams and hilltops. No source on the list has the valley as a polygon, and no place of `catalogue.csv` is there: `drawn` = `no`, `places` = `no`. The valley stays with its holder.
- *Against (invented):* the ruins of Karsk, which the catalogue has, stand in the same valley: `places` = `yes`. An outline has to be found.

**It must be the land that is claimed.** A river, a shore or a ridge may be taken from an open map of nature where a party states that very line ("up to the river"). A feature that only bears the same name is not it: compare as told below.

Take the outline from the first of these that has a polygon of the place. This is the whole list: do not look further, unless a place of Track Your Regions lies in the land. Name the version of each source in the report. A rough outline is enough where no such place lies in or near the land.

1. the outlines of the edition before, if there is one;
2. the base map;
3. the World Polygons of the US State Department: they draw the land between two claimed lines as polygons of its own;
4. the disputed areas of Natural Earth at 1:10 million;
5. GADM: its units, where the claim names them;
6. OpenStreetMap, as it was at a stated moment. Take it from a copy that is offered for download by programs and names the version of its objects (Overture Maps does), not from its public query servers, which refuse programs. An island is its coast there.

If a place lies in the land, a line that one of the parties published goes before all of these: an official dataset of boundaries, or a list of points in a treaty or law.

If the parties state two lines, the place is the land between them. If the holders have a line of control that has not moved since a ceasefire, the land is divided along it.

Before you take an outline, compare it with a source on the place: its area, and two or three towns, hills or islets that must be inside or outside. If the area differs by more than a tenth, find out why, or take the next source. If several areas are published, the one of whoever published the line counts, then the one of the holder. If none is published, or none is meant for the same land, the towns, hills and islets decide alone; say so in `doubt`. Compare with the land that is claimed, not with a province of the same name: if the claim reaches only a part of the province, a smaller outline is the right one.

**A place near a disputed line.** Natural Earth's lines may be some kilometres off. If a place of `catalogue.csv` lies within 5 km of an outline taken from there, take the outline of this land from OpenStreetMap, if it has one of the same land. Then look at each place of `catalogue.csv` within 1 km of any disputed outline, also one from another source: a source on the place says on which side it stands. If the outline puts it on the other side, take the next source that has it right. If none has, cut a square of 1 km each way around the place out of the outline, or add it, and say so in `doubt`. If the place is the border itself (a bridge, a tunnel, a pass), leave it.

Save each as `outlines/<file>.geojson`, one feature, unchanged except that parts of one place are joined, and that a piece of the base map thinner than the difference between the two maps, which the outline leaves over along its own edge, is joined to it (say so in `doubt`). If an agreement gives the edge as a width along a line, reckon it from that line.

**The border near a place.** Where a place of Track Your Regions stands within 1 km of a border between two countries that neither disputes, on the base map or by World Polygons, compare the two in a square of 1 km each way around it. If they differ, the polygon of the country that World Polygons names, cut to the square, is an outline like the others: `to` = that country, `from` = its neighbours, `adds` = `yes`. A script does it for all places at once. Where this puts a place into another country, a second source says whose the place is; if the point is wrong and not the line, leave the square out and say so. Elsewhere the border of the base map is good enough.

If the parties agree that only a part of an area named in a treaty is open, the place is that part, not the whole area.

`land.csv`: `file,place,to,from,adds,source,url,version,whose_line,doubt`

- `from`: codes of the countries whose land on the base map it may cut into, separated by spaces. It never takes land from any other country.
- `adds`: `yes` if the outline is a coast, so that it may add land which the base map lacks; otherwise `no`, and parts in the sea are dropped. `replaces` if it is the finer coast of islands that the base map draws too coarsely: every island of the countries in `from` that it touches goes, and the outline takes its place. It has to be the whole coast of these islands.
- `whose_line`: who says that the line runs there.

## 3. Measure

`python3 process/8-build.py measure` writes `areas.csv`: for each outline, and each entry that has a row in `land.csv`, the area of its largest unbroken piece. It decides nothing; compare it with a published area.

## Check

- `python3 process/8-build.py measure` ends without an error: every feature of the base map has its row, every territory its land, every file its row.
- The area of every entry of `countries.csv` on the base map is within a tenth of a published one. Where it is not, find out why; if the base map is too coarse there, an outline of its coast from a finer dataset replaces it (`adds` = `replaces`). An outline cannot take away land that the base map has in excess, such as an inland sea: cut that out of `base.geojson` and say so in the report.
- The same command names features of two countries that lie on each other on the base map. Find out which one is right before you cut: behind an overlap there may be a missing island.
- No published area shows that a small island is missing. Take an open list of the world's towns and islands with their coordinates, write it as `points.csv` (`name,lat,lon`, more columns are allowed), and run the command again: `no_land.csv` then has the points that are away from all land. Every inhabited place and every island of 1 km² or more in it needs land: a row in `land.csv` with its coast from a finer dataset, `adds` = `yes`, `to` = whose it is. If it lies in a unit that is a territory of its own, or in any other place that you have drawn, give its coast a row of its own with that territory in `to`: an outline made before the island was found leaves it with the country. For the others say in `doubt` of the report why they have none (a wrong point, a station on ice, a reef).
- Look at each outline drawn over the base map, one picture each. It must lie where the place is, and must not leave thin strips along its edges.
