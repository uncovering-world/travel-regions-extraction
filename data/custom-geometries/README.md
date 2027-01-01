# The project's own geometries

Outlines the project needs where the substrate (GADM 4.1) cannot represent a place (R047, D059, D062): one GeoJSON file per place, each with its source, whose line it is, and its licence in its properties. **Status: a draft built on 2026-10-04 for review; the choices marked below are proposals, not decisions.**

## The rule (D062, R047)

Sources are ranked by whose line they draw:

1. a line one of the parties publishes itself (an official national boundary dataset, a map annexed to a treaty or ceasefire agreement);
2. a line the parties agreed, drawn precisely by a neutral publisher (here: the US Department of State's World Polygons);
3. OpenStreetMap;
4. Natural Earth v5.1.2.

A place takes the highest-ranked source that has a polygon of it. The files are the source's geometry unmodified: every input is already WGS84 longitude/latitude, so nothing is reprojected; where a source draws a place as several features they are merged by a plain union; an OpenStreetMap relation is assembled from its member ways (outer rings minus inner rings). Nothing is cut out of a larger feature and nothing is clipped. Two exceptions are explicit in `sources.json`: an outline drawn from the boundary points a document lists (a transcription in `documents/`, straight lines between the points, river edges along a pinned OSM river line, the areas the document excludes cut out), and a line of control (D066): where no party publishes the line up to which a holder holds, the file is the best available line of control with a point on the holder's side, and the consumer splits the donors' units by it and keeps the side with the point.

**Clipping is the consumer's job.** GADM's licence forbids redistribution, so the clip to the substrate is not done in these files. `donors` lists the political territories (ids of `experiments/release-draft/release/regions.csv`) whose GADM units a place may take land from. The consumer keeps the part of a geometry that lies on the donors' GADM units or on the receiving political territory's own units, plus the part of `land/<file>` that lies on no GADM unit at all (land GADM lacks, such as islets), and drops the rest. So a place never takes land from a neighbour that is not a donor, and never adds sea: an administrative outline (an OpenStreetMap boundary relation, for one) often includes the territorial sea. `land/<file>` is the outline intersected with World Polygons 11.4, a land-only source, written by `build.py`; a file with no land companion (a line of control) adds nothing. An empty `donors` means the place only adds land where GADM has none.

## Files

- `sources.json` — the maintained input: pinned inputs (URL, sha256, version, licence, date read) and, per place, the input and features used, the rank, whose line it is, and notes.
- `sources.csv` — the same per-place table, readable; written by `build.py`.
- `<place>.geojson` — one per place; properties repeat the row and add the sha256 of the input, the operation applied and the source features' own attributes.
- `near_places.py` → `near_places.json` — the squares near places of the consumer in which the border between two countries follows World Polygons (D106); `build.py` makes one file `near-places-<country>.geojson` of them for each country that gains land. An outline of another territory, looked at by somebody, comes first; the squares are applied last, and nothing outside them moves. `near_places_left_out.csv` names the places left out, with the reason. Run it again when the consumer has new places near a border; it needs the consumer's list of points, which is not here.
- `build.py` — rebuilds the GeoJSON files and `sources.csv` from the pinned inputs. Inputs are downloaded into `cache/` (gitignored) and checked against their sha256; a changed upstream file stops the build. OpenStreetMap is read by an Overpass attic query at 2026-10-04T06:57:51Z and cached in a canonical form (elements sorted, the server's run-time header dropped), so a fresh download hashes the same. The State Department's 3.5 GB `WorldPolygons11_4.gpkg` is extracted from its 2.4 GB zip by HTTP range requests, or taken from `CTR_WORLDPOLYGONS_GPKG` after its sha256 is checked. `koalou.geojson` is kept as accepted (D061) and only its sha256 is checked.

```bash
python3 data/custom-geometries/build.py           # needs shapely 2
python3 data/custom-geometries/build.py --check   # rebuild in memory, compare byte for byte
```

Built and checked with shapely 2 / GEOS from the project's scratch environment; a different GEOS may write the unions' vertices in a different order.

## Places

| Rank | Place → political territory | Whose line | Licence |
|---|---|---|---|
| 1 | `koalou` → area/koalou | Burkina Faso's and Benin's national outlines: the land both include (D061) | CC BY-IGO |
| 1 | `baikonur` → area/baikonur | the lease treaty's Appendix 2 (Plot No. 1, 31 boundary points, as restated in 2017), transcribed in `documents/`; river edges along OSM's Syr Darya | official treaty text; river edges ODbL 1.0 |
| 2 | `armistice-no-mans-lands` → area/armistice-no-mans-lands | 1949 armistice lines, US DoS | US government work |
| 2 | `korean-dmz` → area/korean-dmz | 1953 Armistice MDL and DMZ limits, US DoS | US government work |
| 2 | `undof-zone` → area/undof-zone | 1974 disengagement lines A and B, US DoS | US government work |
| 2 | `guantanamo-bay` → area/guantanamo-bay | lease boundary, US DoS | US government work |
| 2 | `bir-tawil` → area/bir-tawil, `halaib-triangle` → EG | the political boundary (Egypt's) and the administrative boundary (Sudan's), US DoS | US government work |
| 2 | `ilemi-triangle` → area/ilemi-triangle (a territory of its own again in the 2026 edition: South Sudan pressed the claim in 2021 and 2026, D071) | Kenya–South Sudan administrative and provisional boundaries, US DoS | US government work |
| 2 | 14 islets: `sapodilla-cayes`, `hans-island`, `doumeira-island`, `bassas-da-india`, `europa-island`, `glorioso-islands`, `juan-de-nova`, `matthew-hunter`, `mbanie`, `biot`, `senkaku`, `dokdo`, `scarborough-shoal`, `wake` | the coastline, US DoS | US government work |
| 2 | `abyei` → area/abyei | the limits of the Abyei Area, US DoS (10,422 km²; GADM's district of that name is 30,160 km²) | US government work |
| 2 | `abyei-south-sudan-side` → SS | South Sudan beside the Abyei Area, US DoS: land GADM files in Sudan between the Area and South Sudan | US government work |
| 2 | land GADM files under the wrong country: `big-diomede`, `victoria-island-arctic` → RU; `saint-martins-island` → BD; `surin-islands` → TH; `preparis` → MM, `mm-coco-islands` → rule/mm-coco-islands; `nukumanu`, `bougainville-islets` → PG; `reitoru` → PF; `petit-saint-vincent` → VC; `juncal-islands` → UY; `turtle-islands` → PH; `northwestern-hawaiian-islands` → US; `kuril-islets` → its area; `kinmen-matsu-islets` → TW (Kinmen and Matsu are no territory of their own since D098) | the coastline, US DoS | US government work |
| 2 | towns and exclaves GADM never cut out: `campione-ditalia` → IT; `dhekelia-enclaves` (Ormidhia, Xylotymbou) → CY; `sankovo-medvezhye` → RU; `baarle-belgian-parcels` → BE, `baarle-dutch-parcels` → NL; `macao-bridge-port` → MO | the border nobody contests, US DoS | US government work |
| 2 | stretches where GADM's coarse border puts a town or a catalogue point in the next country (R060): `tornio` → FI; `gorizia-slovenian-side` → SI; `solinka-polish-side` → PL; `rozok-slovak-side` → SK; `jolfa-iranian-bank` → IR; `hamat-gader` → IL | the border as drawn by US DoS, inside a box | US government work |
| 2 | `near-places-…` → the country of that code: the border within 1 km of every place of the consumer (D106), 78 files | the uncontested border, US DoS, inside squares | US government work |
| 2 | `west-bank` → area/west-bank, `west-bank-israeli-side` → IL; `dan-israeli-side` → IL; `snezka-polish-side` → PL, `pojejena-romanian-side` → RO, `yalu-broken-bridge-chinese-side` → CN: GADM's line puts a catalogue place on the wrong side (R060) | the 1949 armistice line and the uncontested borders, US DoS | US government work |
| 3 | `ghajar` → area/ghajar | the village, OSM, north of the Lebanon–Israel line, US DoS | ODbL 1.0; US government work |
| 1 | `east-jerusalem` → area/east-jerusalem | the land both lines include: Israel's municipal boundary (OSM) and the 1949 line (US DoS) | ODbL 1.0; US government work |
| 2 | islands with an entry rule of their own (R075: no territories since the edition of 2026, so not used): `er-dahlak`, `ir-kharg`, `it-gorgona`, `mm-mergui` → the entry rule of the same name | the coastline, US DoS | US government work |
| 3 | `al-fashaga`, `fourteen-mile-area` → areas of the same name: the land between a river and the border | the rivers as OSM draws them; the border side is the donors' own | ODbL 1.0 |
| 3 | `sabah-east` → area/sabah | the land of the grant of 1878, which the Philippines claim: the two rivers it names, joined by the straight line of a Wikimedia Commons map | CC0 1.0 |
| 3 | `sool-boocame` → area/sool-sanaag-cayn (the rest of it is districts of GADM) | the south-eastern corner of the land Somaliland claims, OSM | ODbL 1.0 |
| 3 | `cyprus-buffer-zone`, `northern-cyprus`, `south-ossetia`, `gornja-siga`, `kuril-islands`, `somaliland`, `kalapani` → IN | OpenStreetMap mappers (`northern-cyprus` and `south-ossetia` as of 2026-12-22) | ODbL 1.0 |
| 3 | `siachen` → area/indian-jammu-kashmir-ladakh, `demchok` → area/demchok (what is left of the sector is area/demchok-china) | OSM (`siachen` is a line of control, D066: OSM's India–Pakistan Line of Control ways north of the agreed line, along the Saltoro Ridge to the China border, with the glacier as the holder's point; Demchok is OSM's India-controlled western sector) | ODbL 1.0 |
| 3 | `belize-south-of-sibun` → area/belize-guatemala-claim | OSM: the northern limit of Guatemala's land claim (30 ways of relation 13573970), a line that divides Belize (D066); the islands are drawn by `belize-cayes` | ODbL 1.0 |
| 2 | `belize-cayes` → area/belize-guatemala-claim | the coastline, US DoS: every island of Belize but Saint George's Caye, as Guatemala's letter of 1999 claims them (D114) | US government work |
| 3 | `sakteng` → area/sakteng | OSM: the wildlife sanctuary (relation 7094760) | ODbL 1.0 |
| 3 | `puntland` → rule/so-puntland | OSM: the state (relation 13702728): Bari and Nugaal; the north of Mudug, which Puntland also holds in part, is not in it | ODbL 1.0 |
| 3 | `bhutan-china-north` → BT | OSM: Bhutan-controlled part of the northern disputed area | ODbL 1.0 |
| 3 | `bajo-nuevo`, `serranilla` → CO; `penon-de-alhucemas` → ES; `rockall` → GB; `bird-island` → VE | OSM coastlines | ODbL 1.0 |
| 1 | `kafia-kingi` → area/kafia-kingi | the land both parties' lines include: South Sudan's 1956 line as the State Department draws it, and Sudan's official boundary (COD-AB), as for Koalou (D061) | US government work; CC BY-IGO |
| 2 | `artsvashen` → its area, `karki`, `gazakh-exclaves` → AZ (Armenia holds them and says that they are Azerbaijan's) | the exclave parts of the State Department's Armenia and Azerbaijan polygons | US government work |
| 3 | `essequibo`, `la-guera`, `moldovan-held-left-bank`, `lawa-headwaters`, `tigri` → their areas | OSM: Venezuela's claim area; Morocco's commune of La Güera; the communes Moldova holds that Transnistria claims; the Lawa and Tigri areas between both parties' lines | ODbL 1.0 |
| 2 | land held in parts, one outline per holder (R048): `spratly-vietnam`, `spratly-philippines` → their areas; `itu-aba` → area/spratly-taiwan, `hughes-reef` → area/spratly-china, `mariveles-reef` → area/spratly-malaysia | the coastline, US DoS | US government work |
| 2 | `kwajalein-leased-islands` → area/kwajalein-leased-islands: the eleven islands of the atoll that the United States lease | the coastline, US DoS | US government work |
| 3 | `ankoko-island` → its area | OSM's island outline intersected with the State Department's Guyana polygon | ODbL 1.0; US government work |
| 3 | `golan-heights-north` → area/golan-heights | OSM: Israel's Golan Subdistrict cut by the State Department's Israel–Lebanon line: Israeli-held land GADM files in Lebanon | ODbL 1.0; US government work |
| 4 | `junagadh` → area/junagadh | Natural Earth editors: the princely state of Junagadh with Manavadar, as Pakistan claims it, without Diu (OSM) | public domain; ODbL 1.0 |
| 3 | `diu` → IN | the district of Diu, which `junagadh` leaves out; without an outline of its own the island, cut off from India, would go to Junagadh as a cut-off part (D073) | ODbL 1.0 |
| 4 | `shebaa-farms`, `western-sahara-moroccan-controlled` | Natural Earth editors | public domain |

An outline of a place that is no territory goes with the country that holds the place: `lawa-headwaters` → GF; `rincon-de-artigas` lies in Brazil anyway and is not used (`experiments/release-draft/own_outlines.py`).

Each row of `sources.csv` gives the publisher, URL, version, feature ids and notes. Where a place combines inputs, `licence` and `publisher` list them in the same order, separated by "; ", so every licence has its holder (TYR request 35); a ";" never appears inside one holder or licence.

### Licences

- **ODbL 1.0** (OpenStreetMap contributors; share-alike — a database made from these files must stay under ODbL): `bajo-nuevo`, `bhutan-china-north`, `bird-island`, `cyprus-buffer-zone`, `demchok`, `gornja-siga`, `kalapani`, `kuril-islands`, `penon-de-alhucemas`, `rockall`, `serranilla`, `siachen`, `south-ossetia`, `somaliland`; the river edges of `baikonur`.
- **US government work**, not subject to US copyright (17 U.S.C. § 105; World Polygons metadata): the files of rank 2, unless their row in `sources.csv` names another licence beside it.
- **CC BY-IGO** (HDX COD-AB; attribution required): `kafia-kingi`, `koalou`.
- **Official treaty text**, no licence stated: the boundary points of `baikonur`.
- **Public domain** (Natural Earth): `east-jerusalem`, `shebaa-farms`, `western-sahara-moroccan-controlled`.

## Readings of the rule to review

- **Rank 2 for the State Department.** Its World Polygons are used where the line is an armistice, disengagement or lease line, and for islets, where the line is the coastline nobody contests. Bir Tawil, Halayib and Ilemi are bounded by two lines where, on this reading, the parties dispute which one is the boundary rather than where each runs; they are ranked 2 on that reading, which is not verified. Its polygons for Siachen, Demchok and Kalapani are its own lines between unagreed claims, so they are not used. For Guantanamo and Wake the United States is a party, but the dataset disclaims being the US view, so they stay at rank 2.
- **No cutting.** Where the State Department draws a place only as a part of a bigger polygon (the southern Kurils inside Japan, Bajo Nuevo and Serranilla inside Colombia, Rockall inside the United Kingdom, Aves inside Venezuela, Peñón de Alhucemas inside the plazas de soberanía, the Mount Scopus enclave inside Israel), that part was not cut out; the next rank was used. The Mount Scopus enclave is its own file, `mount-scopus-enclave`: a separate part of the State Department's Israel polygon (1.045 km²), closed exactly by its LSIB lines, taken by its point (added 2026-10-04).
- **Not used as constructions:** Somalia's five north-western regions as Somaliland; OSM's Western Sahara minus the SADR-held part as the Moroccan-controlled part.

## Contradictions and open places

- **Two parties, two lines** — the project does not choose; it cuts along both (R045). Checked on 2026-10-04:
  - East Jerusalem: the area between Israel's municipal boundary (Ministry of Interior layer `muni_il`) and the 1949 line (US State Department) is 67.1 km², within 1% of the Natural Earth polygon used here (66.6 km²); inhabited. Kept as is; the municipal layer's licence is not stated, so it is not copied here.
  - Dragonja: the 2017 award puts the boundary on the river, which is also Croatia's line; on land the two lines differ only by slivers about 9 m wide. The Natural Earth strip, which moved 0.58 km² from Slovenia to Croatia, was removed; GADM's units stand.
  - Kalapani: Nepal's 2020 line (geoBoundaries' digitisation, CC BY 4.0) and India's line (State Department) enclose 415 km² with seasonal villages (Gunji, Kuti, Nabi). How it is treated is the owner's question (a line dispute under D044, but a supported point of view, Nepal's, puts it in Nepal).
- **Bhutan (northwest valleys):** Natural Earth's polygon lies where the State Department has China and overlaps none of OSM's Bhutan–China disputed areas. The file is OSM's Bhutan-held northern disputed area; it lies in GADM's Bhutan already, so the 1,220 km² of Tibet stay with Tibet. That it is the register's Pasamlung/Jakarlung is unverified.
- **Demchok:** the project's input gives Natural Earth's whole 2,268 km² "Demchok" to India's political territory; the register says each side holds its side of the Line of Actual Control. The file is OSM's India-controlled western sector (533 km²); the whole sector (OSM relation 2713466, about 1,474 km²) is the alternative.
- **Natural Earth's names swapped:** its "Bajo Nuevo" feature lies at Serranilla and its "Serranilla" at Bajo Nuevo. The membership rows of the two Natural Earth ids should be swapped when they point to these files.
- **Assignments the register contradicts:** Hans Island has been split between Canada and Greenland since 2022 (the project gives all of it to GL); Mbanié belongs to Equatorial Guinea per the ICJ's 2025 judgment (the project gives it to GA).

## Checks

`build.py --check` after emptying `cache/` re-downloaded every input except the World Polygons file (taken from a verified local copy), matched every pinned sha256, and reproduced all files byte for byte.
