# The package of the political territory set: format

What a release holds, for the program that loads it. [datapackage.json](datapackage.json) is the description a program reads: a [Frictionless Data Package](https://specs.frictionlessdata.io/data-package/) descriptor with every file, every column, its type, its allowed values, the keys and the references between files. Where another document says something else about a column, the descriptor holds. The rules behind the data are in [docs/spec.md](../../docs/spec.md) (R059, R067).

[sample/](sample) is a small package in the same format: real rows for 22 territories. It can be loaded and tested without the large file.

## Check a package

```bash
python3 experiments/release-draft/check_package.py [package folder]
```

Python's standard library is enough. The build runs the same check and stops when its output does not fit. Beyond the descriptor it checks that:

- `country`, `country_code` and `no_country_basis` agree, and a disputed territory (one with `claimants`) has no country;
- every controller and claimant is among the manifest's `parties` or is the territory's own ISO entry, and every claimant's view is in `views.csv`;
- the tree has one leaf for each territory;
- each file of `geometry/` has its rows in `membership.csv` and `geometry/sources.csv`, and holds one area, or one line with the point that tells the side;
- every territory has land;
- the added pieces, the counts and the hashes are those the manifest states;
- there is no file the descriptor does not name.

## How to read it

- **Codes.** A state is its ISO 3166-1 alpha-2 code. A de facto state without one is its `region_id` without `area/` (`transnistria`). Kosovo is `XK` (R067).
- **Whose a disputed territory is.** Only `views.csv` says. A pair that is not there is unknown. `controller` is a fact about control and no answer to that question; the package has no neutral or default view (R067).
- **What is not settled.** `control.csv` says which areas taken by force are settled, since when they are held, how many quiet years were counted and whether the conflict is active. A row with `extent` = `part` concerns land inside the territory in `region_id`: a note on it. Its outline is the file of the same name in `geometry/`; where there is none, or the file is the outline of the whole territory (`area/west-bank`), no outline of the part is stated.
- **How the land is put together.** The manifest's `membership` text: GADM's units, the own outlines, the added land, then `cut_off_D073.csv`, and last the outlines `near-places-*.geojson`, squares in which the border near a place follows a better source. Do not work out what a square cuts off: across a spit of land it divides a country in two, and both parts stay the country's. GADM's shapes are not in the package: it names units of GADM 4.1, whose file the manifest pins by hash. Some of GADM's identifiers are irregular: Ghana's districts have no dot after the country (`GHA15.4_2`), and Hong Kong and Macau are `CHN.HKG` and `CHN.MAC`.
- **Units held by nobody.** The manifest's `left_out` names each with the reason.
- **GADM's own errors.** Water units (the Great Lakes, Baikal, Lake Victoria) stay with the territory whose units they are; `areas.csv` says how much of an area they make. Land that GADM files under the wrong country was found by comparing it with World Polygons piece by piece: what mattered is corrected by an outline in `geometry/`, and `countries_check.csv` lists what was left, with the reason for every piece of 0.5 km² or more.
- **Two files are not in git:** `added_land_D081.csv` and `added_land_D081.geojson`, about 1 GB. They are cut against GADM's shapes, whose terms forbid publishing them. The manifest gives size and hash.

## Version of the format

`format` in the manifest is the descriptor's `version`, in three numbers. It is separate from the version of the data.

| Change | Number |
|---|---|
| A file or column is renamed, removed or changes its meaning; a cell that was always filled may be empty; a new value in a closed list | first |
| A new file, or a new column at the end of a table | second |
| Wording | third |

A loader refuses a first number it does not know and ignores files and columns it does not know.

A new file that is likely to come: the table of what became of each territory since the previous release. The first release has none before it, and says so in the manifest's `correspondence`.

## Change it

Edit `datapackage.json` and the build together, change the version, run `build.py`, `render_map.py` and `areas.py`, then `sample.py`, then the tests (`tests/test_package.py`).
