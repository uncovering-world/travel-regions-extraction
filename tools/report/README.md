# The interactive report

One HTML file with the whole political territory set in it, for somebody who knows nothing of the project: a map of the world, and for each disputed land who runs it, who claims it and in which years, what every state says, the facts with their sources and quotes; then the list, the rules, the second build and its differences, and what all this does not show. Russian and English, light and dark, phone and desk. It needs no network and may be passed on: its map is made of open sources and holds nothing of GADM and nothing of the consumer's catalogue but counts.

```bash
make report                                           # the checks, the page, and a try-out of the page in Chrome
python tools/report/build.py --lang ru --reader FILE  # the version for a person from outside: answers first, map afterwards
node tools/report/look.mjs tools/report/out/reader.html tools/report/out/pictures-reader
```

Commit before `make report`: the page shows the results of the checks only if they were made on the same commit.

| File | What it is |
|---|---|
| `build.py` | gathers the tables of the edition and of the last run from nothing into one page; stops when a row is missing |
| `page.html`, `page.css`, `page.js` | the page |
| `texts.json` | every sentence of the page, Russian and English side by side. `rules`, `check_ours` and `not` speak of this edition: read them again for the next one |
| `names_ru.csv`, `causes_ru.csv` | Russian names of the lands without an ISO code; the causes of the differences in Russian |
| `land.py` → `land.json` | the land, from open sources; made again only when the territories or their outlines change |
| `land.csv` | which open source draws the lands that the edition takes from GADM |
| `look.mjs` | uses the page as a reader does and names what is wrong; leaves pictures |
| `out/` | the results; not in git |

`land.json` contains information from OpenStreetMap (© OpenStreetMap contributors, ODbL 1.0), World Polygons of the US Department of State and Natural Earth (both public domain).
