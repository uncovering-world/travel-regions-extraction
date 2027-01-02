# Methods and open data for dividing the world into travel-sized regions

Desk research by an AI helper, kept as it was returned; the [summary](../2027-01-02-how-others-divide-the-world.md) says what was checked again. All pages were read on **2027-01-02**; that is the "read" date of every claim.
"n.d." means the page showed no date. "Abstract" means only the abstract and metadata were read (via OpenAlex, api.openalex.org/works/https://doi.org/<DOI>).
Verdicts are **analysis**, marked as such. Ours: (1) official units and groupings; (2) guide-named regions built from official units; (3) named regions divided or grouped until each is worth a trip; (4) ERP; (5) a published solver on the same small areas.

## 0. Findings first (analysis)

1. No opened source gives a method that yields a flat, exhaustive, worldwide set of trip-sized tourist regions with reproducible rules. The nearest is Dietz et al.: Infomap on Twitter trips, 942 third-level regions. It is hierarchical, has data holes and rests on data that is not a published open dataset.
2. Behaviour data that is both open and worldwide is weak. The large open Meta sets measure commuting, distance from home and friendship, not trips between places.
3. The public spopt max-p code builds a full n-by-n distance matrix, which limits the number of small areas on a 30 GB machine.
4. Enriched max-p (EMP) claims several simultaneous constraints on region aggregates. This is closer to ERP's two limits than plain max-p.

## Part A. Methods

### A1. Regionalisation solvers

| Method | Reference | Inputs | What the source says |
|---|---|---|---|
| AZP | Openshaw & Rao, Env. Plan. A, 1995-03-01, https://doi.org/10.1068/a270425 (abstract) | areas, attributes, k | "Three algorithms are described" for designing census geography |
| SKATER | Assunção et al., IJGIS (Taylor & Francis), 2006-06-23, https://doi.org/10.1080/13658810600665111 (abstract) | areas, attributes, adjacency, k | "the MST partitioning problem is NP‐hard, we propose a heuristic" |
| REDCAP | Guo, IJGIS, 2008-05-07, https://doi.org/10.1080/13658810701674970 (abstract) | same | Full-order average and complete linkage "significantly outperform existing methods"; data of "10 000 or more spatial objects" |
| Max-p | Duque, Anselin, Rey, J. Regional Science, 2011-12-18, https://doi.org/10.1111/j.1467-9787.2011.00743.x (abstract) | attributes plus a minimum total per region; k is output | "maximum number of homogeneous regions such that ... a spatially extensive regional attribute is above a predefined threshold value" |
| Faster max-p | Wei, Rey, Knaap, IJGIS, 2020-05-05, https://doi.org/10.1080/13658816.2020.1759806 (abstract) | same | "This new algorithm is implemented in the open-source Python Spatial Analysis Library (PySAL)" |
| Comparison | Aydin et al., IJGIS, 2021-04-05, https://doi.org/10.1080/13658816.2021.1905819 (abstract) | AZP variants, ARISEL, REDCAP, SKATER with fixed k | "few quantitative comparisons have been conducted"; simulated data plus US ecoregions |
| SMP | Alrashid, Liu, Magdy, SIGSPATIAL 2022, https://par.nsf.gov/servlets/purl/10357505 | as max-p | "Existing approximate algorithms for MP-regions do not scale for large datasets" |
| PAGE | Alrashid et al., ACM TSAS, 2023-09, https://par.nsf.gov/servlets/purl/10494681 | as max-p | experiments on a machine with "128GB of memory", US census tracts and county subdivisions |
| EMP | ICDE 2022 (2022-05), https://doi.org/10.1109/ICDE53745.2022.00189 (abstract) | SQL-like aggregate constraints | "employ multiple constraints simultaneously" |

Code (GitHub, PyPI and CRAN APIs):

- **spopt** (PySAL): BSD-3-Clause; release 0.8.0, 2026-10-02 (https://pypi.org/pypi/spopt/json, https://github.com/pysal/spopt). Paper: Feng et al., JOSS, 2022-06-14, https://doi.org/10.21105/joss.03330. Its `maxp.py` (https://raw.githubusercontent.com/pysal/spopt/main/spopt/region/maxp.py) contains `distance_matrix = squareform(pdist(attr, metric="cityblock"))`.
- **Pyneapple** (SMP, EMP): https://github.com/MagdyLab/Pyneapple; Python over Java; last push 2024-06-07; no GitHub releases; the API reports no licence. The PyPI package `pyneapple` is an unrelated project.
- **rgeoda** 0.1.1, GPL>=2, 2026-02-19 (https://crandb.r-pkg.org/rgeoda); **pygeoda** 0.1.3, 2026-08-18; **ClustGeo** 2.1, GPL>=2, 2021-09-30. Which algorithms rgeoda/pygeoda expose was not checked.

Multi-country use: the libraries are generic; none of the opened method papers reports a worldwide regionalisation.

**Analysis.**
- Max-p (spopt): **already covered by (5)**. Two cautions. Memory: 8n² bytes for the matrix is 7 GB at 30,000 areas and 29 GB at 60,000 (our arithmetic from the code line; not measured). And it enforces a minimum only, so "one base" (a maximum) needs another mechanism.
- EMP/Pyneapple: **worth an experiment, as a variant of (5)**: it may express a lower and an upper limit together. Check range support in the paper and the licence first.
- SKATER, AZP: **not usable as the method** (k must be given for the versions compared by Aydin).
- REDCAP: **already covered by (4)**: ERP is a contiguity-constrained agglomeration. Its finding that full-order average/complete linkage beats single linkage is worth testing against closest-pair-first.

### A2. Functional regions from movement and networks

**Labour market areas (EU travel-to-work method).** Eurostat, KS-TC-20-002, 2020, https://ec.europa.eu/eurostat/documents/3888793/10992115/KS-TC-20-002-EN-N.pdf/5a6258be-6c53-64fa-971c-2b19908ab442. Inputs: commuting flows between municipalities. Conditions are on "(1) self–containment and (2) number of workers". Code: R `LabourMarketAreas` 3.4, GPL>=2, 2023-10-10 (https://crandb.r-pkg.org/LabourMarketAreas); algorithm note by Istat, n.d. (2016 upload path), https://www.istat.it/it/files/2016/03/Description-of-the-LabourMarketAreas-algorithm.pdf: "an iterative agglomerative algorithm that depends on a set of parameters", chosen by the user. Used in several European states; data differ per country.

**Communication and commuting networks.**
- Sobolevsky et al., PLOS ONE, 2013-12-18, https://doi.org/10.1371/journal.pone.0081707: phone networks of France, UK, Italy, Belgium, Portugal, Saudi Arabia, Ivory Coast; communities are "cohesive" and "similar to existing political regions in size and number". Stated limit: results "can possibly be subject to certain biases ranging from heterogeneous network coverage to data errors or quirks of the particular community detection algorithm used".
- Ratti et al., PLOS ONE, 2010-12-08, https://doi.org/10.1371/journal.pone.0014248 (abstract): Great Britain telephone data, "geographically cohesive regions".
- Dash Nelson & Rae, PLOS ONE, 2016-11-30, https://doi.org/10.1371/journal.pone.0166083: 4 million US commuter flows, Combo algorithm; "not perfect. Several cases remain where nodes have been assigned to confusing, non-contiguous communities". Needed a "122 GB of RAM" virtual machine for about 70,000 nodes.

**Community detection code.** Infomap 2.16.1, GPL-3.0-or-later, 2026-11-28 (https://pypi.org/pypi/infomap/json). leidenalg 0.12.0, GPL-3.0-or-later, 2026-05-24 (https://pypi.org/pypi/leidenalg/json). Traag et al., Scientific Reports, 2019-03-26, https://doi.org/10.1038/s41598-019-41695-z (abstract): "the Louvain algorithm may yield arbitrarily badly connected communities"; Leiden guarantees they are connected (graph-connected, not necessarily contiguous on a map: analysis).

**Global functional areas already computed.**
- Meta Commuting Zones, HDX, dataset dated to 2023-03, CC BY: https://data.humdata.org/dataset/commuting-zones. "We use a community detection algorithm to identify clusters that represent commuting zones". The CSV opened has 6,541 zones and 215 country values; by its `area` column (square kilometres per the codebook) the median zone is 4,313 km2, the middle half 1,472 to 11,829 km2, the 90th percentile 33,169 km2 (our calculation).
- Global functional urban areas: Moreno-Monroy et al., J. Urban Economics, 2020-02-15, https://doi.org/10.1016/j.jue.2020.103242 (abstract): 8,790 areas holding "53% of the world population". Download page not read.

**Analysis.**
- LMA method: **not usable as is** (daily commuting is a different scale and the data is national). Its validity function (trade-off between size and self-containment, then dismember and reassign the weakest group) is a useful rule to try inside (4).
- Community detection on commute or phone networks: **not usable** for the target (no open worldwide network; results follow administrative regions, so adds little over (1)).
- Commuting zones: **not usable as the regions** (built from where people live and work, not from travel; very uneven sizes). Possible ready-made small unit for (4)/(5), or a check on "one base". FUAs: **not usable** (cities and their commuting areas only).

### A3. Regions as people name them

- Web text: Jones et al., IJGIS, 2008-08-19, https://doi.org/10.1080/13658810701850547 (abstract): vague names co-occur with precise places inside them; "Density surface modelling" gives "approximate crisp boundaries". One named region at a time.
- Flickr tags: Hollenstein & Purves, JOSIS, 2010-07-27, https://doi.org/10.5311/JOSIS.2010.1.3: 8 million images; city names are "by far the most common" granularity; bulk tagging "may introduce bias"; Flickr was predominantly US. City cores, not trip regions.
- Geotags to footprints: Grothe & Schaab, Spatial Cognition and Computation, 2009-08-28, https://doi.org/10.1080/13875860903118307 (abstract): KDE and SVM, SVM slightly better.
- Data synthesis: Gao et al., IJGIS, 2017-01-08, https://doi.org/10.1080/13658816.2016.1273357 (abstract): Northern/Southern California; agreement with a human study.
- LLMs: "Through the eyes of the machine", Spatial Cognition and Computation, 2026-11-19, https://doi.org/10.1080/13875868.2026.2764770 (abstract): "systematic variation across scales, prompts, and models".
- **Wikivoyage** (a living rule set, not research), Wikimedia, n.d.:
  - https://en.wikivoyage.org/wiki/Wikivoyage:Geographical_hierarchy: a region is "climatically, culturally, geographically, or politically coherent"; "Regions and districts breakdowns should never leave any gaps"; "we try to avoid overlap"; "a good target is around seven items, plus or minus two".
  - https://en.wikivoyage.org/wiki/Wikivoyage:Avoid_long_lists: regions "should generally have no more than nine cities/towns/villages and nine other destinations".

No code was found for any of these (not searched exhaustively).

**Analysis.**
- Vernacular delineation from text or photos: **not usable as the partition** (one name at a time, overlapping, not exhaustive, English and US skew). Possible use: placing a guide region's border inside (2)/(3).
- LLM delineation: **not usable** (fails repeatability per the abstract).
- Wikivoyage hierarchy: **already covered by (2)/(3)**. Its no-gap, no-overlap, 7±2 and nine-destinations rules are a published size criterion worth comparing with "one trip's worth".

### A4. Tourist regions and destinations

| Study | Data, area | Method, result | Code | Stated weak points |
|---|---|---|---|---|
| Dietz, Sen, Roy, Wörndl, Inf. Technology & Tourism, 2020-01-29, https://doi.org/10.1007/s40558-020-00170-6 | Twitter trips, **world** | Infomap on a city graph; edge = co-visit flow / distance; 15,858 cities, 53 second-level and **942** third-level regions | trip mining only: https://github.com/LinusDietz/tripmining (MIT, last push 2021-12-02) | see below |
| Sen & Dietz, Frontiers in Big Data, 2019-06-12, https://doi.org/10.3389/fdata.2019.00012 | same line of work | same | as above | data "will be made available by the authors ... to any qualified researcher" |
| Kádár & Gede, Annals of Tourism Research, 2020-12-16 online, https://doi.org/10.1016/j.annals.2020.103113 (abstract) | Flickr, Danube countries | modularity; "18 regional clusters integrated into 3 strong, but separated destination systems" | none found | "national boundaries have a strong shielding effect" |
| Xu, Li, Belyi, Park, Tourism Management 82, 2021, https://yangxu-git.github.io/publication/2021_TM_Tourism%20Network.pdf | foreign visitors' phones, South Korea | community detection: 7 communities, modularity 0.429 | none found | one operator's subscribers, Wi-Fi-only visitors missed, 15 days |
| Raun, Ahas, Tiru, Tourism Management 57, 2016, https://ideas.repec.org/a/eee/touman/v57y2016icp202-212.html (abstract) | foreign visitors' phones, Estonia 2011-2013 | "smaller destination areas can be differentiated inside the whole country" | none found | not read |
| "Limits of a tourist destination according to Instagram posts", J. of Maps, 2026-07-31, https://doi.org/10.1080/17445647.2026.2695778 (abstract) | Instagram, one destination | perceived limits follow itineraries and transport axes | not checked | "many peripheral areas underrepresented" |
| Hawelka et al., CaGIS, 2014-02-26, https://doi.org/10.1080/15230406.2014.890072 (abstract) | tweets, world | communities of countries: "spatially cohesive regions" | not checked | country scale only |

Dietz et al., verbatim: "An important limitation of this approach is missing data"; where a country lacks data, clusters can "encompass the area, such as a sea"; results "might be biased towards the behavior of travelers who continuously share their location"; choosing when to stop subdividing is "an important problem"; third-level results show "varying granularities in different parts of the world"; Flickr gave "only 1254 trips out of over 48 million check-ins"; Twitter alone "threatens the generalization".

Not found: any flat worldwide tourist regionalisation with published geometry; any study using size or "worth a trip" limits on a flow graph. This is the result of a handful of searches, not a systematic review.

**Analysis.**
- Flow-graph communities: **worth an experiment of its own**, as an independent behavioural check on (2)-(4) in data-rich countries, or as a third term in ERP's distance. Not as the sole method: coverage holes, hierarchy instead of one level, no contiguity.
- Mobile-positioning studies: **not usable** (proprietary data, single country).

## Part B. Data on where travellers go together

| Data | What it says | Coverage | Terms | Size |
|---|---|---|---|---|
| Wikivoyage dumps | links between destination articles, IsPartOf, coordinates, "Go next" | world, editor coverage | CC BY-SA 4.0 | en pages-articles 134 MB bz2 (2027-01-01) |
| Wikipedia clickstream | article-to-article click counts | 40 language editions in 2026-11; **no Wikivoyage** | CC0 | enwiki 441 MB gz for 2026-11 |
| YFCC100M | CC-licensed Flickr photo metadata, about half geotagged | world, historical (published 2015) | Webscope licence agreement | about 15 GB bz2 |
| iNaturalist open data | observer, date, coordinates | world | photos CC0 / CC varying | not read |
| Foursquare check-ins (D. Yang) | 33,278,683 check-ins | 415 cities in 77 countries | "Please cite our paper"; no licence seen | about 775 MB zipped |
| Eurostat platform stays | nights via Airbnb, Booking, Expedia | EU and EFTA; NUTS 0-3 and selected cities; from 2018 | reuse with source (Eurostat policy) | not read |
| OpenStreetMap | places, tourism features, routes | world | ODbL | planet PBF 90 GB |
| OSM GPS dump | bare points | world, last 2013 | not read | 7 GB compressed |
| Meta Commuting Zones | computed zones | broad | CC BY | 16.5 MB CSV |
| Meta Movement Distribution | share of users by distance band from home | GADM 1/2 | CC BY | about 160-200 MB per half-month |
| Meta Social Connectedness Index | friendship intensity between regions | 178 countries, GADM/geoBoundaries 1/2, NUTS 1-3 | CC0 | gadm1 273 MB, geoBoundaries ADM1 465 MB; level-2 files on Google Drive |

Sources and quotes:

- **Wikivoyage**: https://dumps.wikimedia.org/enwikivoyage/latest/ (2027-01-01); licence https://en.wikivoyage.org/wiki/Wikivoyage:Copyleft ("CC-by-SA 4.0"). https://en.wikivoyage.org/wiki/Special:Statistics: 35,152 content pages. API search `insource:"Go next"` on 2027-01-02 returned 29,747 hits (a text match, not a count of filled sections). Go next is "Information about nearby destinations that would serve as a good \"next stop\"" (https://en.wikivoyage.org/wiki/Wikivoyage:Region_article_template), and may include day trips.
- **Clickstream**: https://dumps.wikimedia.org/other/clickstream/2026-11/ (2026-12-03). https://meta.wikimedia.org/wiki/Research:Wikipedia_clickstream (edited 2026-10-15): pairs "with 10 or fewer observations was removed". Licence https://dumps.wikimedia.org/legal.html: "All Analytics datasets are available under the Creative Commons Zero (CC0) public domain dedication, unless otherwise specified". The older readme naming five languages is out of date.
- **YFCC100M**: paper https://arxiv.org/abs/1503.01817 (2015-03-05): "geotagged photos and videos, about half of the dataset". Access https://multimediacommons.wordpress.com/yfcc100m-core-dataset/ (n.d.): "Use of the dataset is subject to the relevant Webscope License Agreement" and "Webscope is not currently offering access"; the page points to an AWS bucket needing an account. Registry https://registry.opendata.aws/multimedia-commons/: "Not updated"; its CC0 applies to derived features, not the metadata.
- **iNaturalist**: https://github.com/inaturalist/inaturalist-open-data (n.d.): snapshots "generated monthly"; table fields in https://raw.githubusercontent.com/inaturalist/inaturalist-open-data/main/Metadata/structure.sql include `observer_id`, `latitude`, `longitude`, `positional_accuracy`, `observed_on`; https://registry.opendata.aws/inaturalist-open-data/: "Creative Commons or Public Domain (CC0), varying by image" (said of images).
- **Foursquare**: https://sites.google.com/site/yangdingqi/home/foursquare-dataset (n.d.).
- **Eurostat**: https://ec.europa.eu/eurostat/cache/metadata/en/tour_ce_esms.htm (updated 2026-10-02): "NUTS 1, NUTS 2, NUTS 3 and selected cities"; "European Union Member States and EFTA countries". https://ec.europa.eu/eurostat/web/products-eurostat-news/w/ddn-20260108-1 (2026-01-08): Tripadvisor "no longer contributes data". Reuse https://ec.europa.eu/eurostat/help/copyright-notice. The old experimental statistics section is now "statistics under development" (https://ec.europa.eu/eurostat/web/statistics-under-development).
- **OSM**: https://www.openstreetmap.org/copyright (ODbL); https://planet.openstreetmap.org/ ("90 GB, created 2 days ago"); https://taginfo.openstreetmap.org/api/4/key/stats?key=tourism (data until 2027-01-02): 4,165,852 objects with `tourism`; GPS dump https://wiki.openstreetmap.org/wiki/Planet.gpx: "The latest version is now from 2013".
- **Meta Movement Distribution**: https://data.humdata.org/dataset/movement-distribution (latest file 2026-12-24); readme on the same page (2022-12-13): distance bands "0km", under 10 km, 10 to under 100 km, "100km or more". It has no destinations.
- **Meta SCI**: https://data.humdata.org/dataset/social-connectedness-index (updated 2027-01-02), method PDF there: "178 countries"; the dataset page says it "quantifies the relative probability that two individuals from different geographies are Facebook friends".

**Analysis.**
- Wikivoyage link graph: **worth an experiment** (open, world, trip-minded). It shows what editors call neighbouring, not what travellers do; share-alike applies to derived text and may matter for a released set.
- Clickstream: **worth a small part of the same experiment** (CC0), with a bias to readers' curiosity; only pairs over the threshold.
- YFCC100M and iNaturalist: **weak proxy**; test only as validation. Dietz's Flickr result warns that trips are few; iNaturalist covers nature observers.
- Eurostat, Movement Distribution, OSM: **not usable** for "go together" (no origin-destination pairs between places). Eurostat can weigh regions in Europe; OSM can count "things to do".
- SCI: **not travel data**, but a candidate measured, open, worldwide term for ERP's cultural distance: worth an experiment inside (4). It also reflects migration and distance.

## Not read or not confirmed

- 403, left alone: tandfonline.com (Instagram destination paper; Jones et al. full text; two requests in all), sciencedirect.com (Kádár & Gede full text), oecd.org (delineating functional areas), inaturalist.org help (so coordinate obscuring is not confirmed).
- Only abstracts: SKATER, REDCAP, AZP, max-p, Wei, Aydin, EMP, Gao, Grothe & Schaab, Ratti, Hawelka, Raun, FUA, LLM regions paper.
- Empty or unavailable: Meta commuting-zones method page (no text without scripts); GHSL FUA download page (temporarily unavailable); Eurostat Statistics Explained page on platform stays (nearly empty); pysal.org API pages (404).
- Not tried: Openshaw 1977; Montello; Zelinsky; a current YFCC100M download; GBIF; Overture or Foursquare open places; national accommodation statistics outside Eurostat; non-English tourism-regionalisation literature (Russian, German, Polish, Spanish recreational zoning), which may hold rule-based methods.
- Not measured: memory or run time of any solver on our areas.
