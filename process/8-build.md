# Step 8: build the set and check it

**Tried as a whole by run 5 on 2027-01-01.**

`python3 process/8-build.py build --day <the day>` (needs Python 3.11 or later and the package shapely 2) reads the tables of steps 1 to 7 and writes the folder `set/`:

- `territories.csv`: name, country, holder, claimants, why it is a territory, area;
- `views.csv`: for each disputed territory and each state that has a known view, whose it is and how that is known;
- `territories.geojson`: the land.

It cuts the outlines out of the base map, the largest first, so that a small place inside a large one stays whole. It takes land only from the countries in `from`. An entry of which the outlines leave nothing has no row. If it says that a place is like the whole entry it is a part of (rule 12), take the rows of this place out of `facts.csv` and run step 4 again; that changes no answer of step 3. It stops with the list of what is wrong if a table lacks a row, a territory has no land or two territories overlap.

## Check

1. The script ends without an error.
2. Look at the map of the world, and at each territory that is not an entry of `countries.csv`, one picture each.
3. For ten towns, islands and border crossings chosen at random from an open list of places, five of them inside a territory that is not an entry and five outside, within 20 km of one, look up whose the land is, and compare.
4. Read once more every `doubt` that names another answer, for the places where that answer would change `decided.csv`. Write `report.md`: the day, the sources with their versions, the number of territories of each kind, what stayed unknown, and which words of these pages left you undecided.
