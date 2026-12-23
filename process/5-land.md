# Step 5: find the land of each territory

**Not tested yet.**

You start from `countries.csv`, `places.csv`, `facts.csv` and `decided.csv`. The result is a map of the world's countries, and an outline for each place that this map does not draw as you need it. You never draw a line yourself: every line comes from a source.

## 1. The base map

Take one published dataset that draws the land of the whole world as polygons, one or more for each country. Among those you find, take the first that has all of this; if several have, the one with the most vertices that your computer can handle:

1. it covers all land, Antarctica too, and ends at the coast, not at sea borders;
2. its terms allow you to publish what you make from it;
3. its publisher names its version and says how its borders were made;
4. it draws disputed land as polygons of its own instead of giving it silently to one side.

Write `base.geojson` (longitude and latitude, WGS 84), each feature with a property `feature` that is unique, and `base.csv`: `feature,name,to,why`, one row for each feature. `to` is a code of `countries.csv`. For a feature that is not simply a country's land, `to` is the code of its holder by `facts.csv`, and `why` says how you know; if nobody holds it, any neighbour that claims it, and it needs an outline below.

## 2. The outlines

Go through every row of `places.csv`:

| The place | What to do |
|---|---|
| is all the land of an entry of `countries.csv` | a row in `land.csv` with `source` = `entry` and the code in `to`; no outline |
| is a territory by `decided.csv` | an outline; `to` = the place's name |
| is not, "claimed, but nobody is known to live there and it is small" | an outline, to measure it; `to` = the place's name |
| is not, for another reason, and the base map gives its land to somebody else than `drawn_with` in `decided.csv` says | an outline; `to` = that code |
| any other | nothing |

Take the outline from the first of these that has a polygon of the place:

1. a line that one of the parties published: an official dataset of boundaries, or a list of points in a treaty or law;
2. the base map, or another dataset whose publisher is not a party, if it has a feature for this place;
3. an open map that everybody can edit, as it was at a stated moment;
4. for an island: its coast in the most detailed dataset you have.

If the parties state two lines, the place is the land between them. If the holders have a line of control that has not moved since a ceasefire, the land is divided along it.

Before you take an outline, compare it with a source on the place: its area, and two or three towns, hills or islets that must be inside or outside. If the area differs by more than a tenth, find out why, or take the next source.

Save each as `outlines/<file>.geojson`, one feature, unchanged except that parts of one place are joined.

`land.csv`: `file,place,to,from,adds,source,url,version,whose_line,doubt`

- `from`: codes of the countries whose land on the base map it may cut into, separated by spaces. It never takes land from any other country.
- `adds`: `yes` if the outline is a coast, so that it may add land which the base map lacks; otherwise `no`, and parts in the sea are dropped.
- `whose_line`: who says that the line runs there.

## 3. Measure

`python3 process/8-build.py measure` writes `areas.csv`. For each place that `decided.csv` calls small, add its area to `facts.csv` as a row with the field `area_km2`, and run step 4 again. If a place is not a territory now, set `to` in `land.csv` to what `drawn_with` says.

## Check

- `python3 process/8-build.py measure` ends without an error: every feature of the base map has its row, every territory its land, every file its row.
- Look at each outline drawn over the base map, one picture each. It must lie where the place is, and must not leave thin strips along its edges.
