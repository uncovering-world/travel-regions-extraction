# How official bodies and guidebooks divide countries into regions

Desk survey by an AI helper, kept as it was returned; the [summary](../2027-01-02-how-others-divide-the-world.md) says what was checked again. All pages read **2027-01-02**. "n.d." = the page shows no date.
Quotes are copied from the opened page or PDF text (OCR and layout breaks tidied).
Items marked **[snippet]** were seen only in a search-result summary and are **not verified**.
Sections headed **Analysis** are the author's judgement, not facts from sources.

## 0. Summary table (analysis over the evidence below)

| Source | Written rule | Covers the whole country | Exclusive | Open list or geometry |
|---|---|---|---|---|
| UN Tourism SF-MST | criteria, no algorithm | no (destinations only) | yes (recommended) | asks NSOs to publish registers |
| Australia, tourism regions | "defined in consultation" | not verified | not verified | ABS layer, CC BY 4.0 |
| Brazil, Mapa do Turismo | eligibility criteria | no (voluntary) | not verified | online map; licence not found |
| Japan, kankoken | law and basic policy | no (self-nominated) | not verified | not checked |
| Japan, visitor statistics | unit = prefecture | yes (by construction) | yes | not checked |
| Thailand, development zones | Act s.17 | not verified | not verified | ministerial regulations |
| Italy | STL (2001); ISTAT commune classes | STL no; classes all communes | classes: multi-category exists | ISTAT database |
| France (INSEE) | commune typology; regional zonings | typology: communes; zonings per region | yes | not checked |
| Türkiye | designation by decree | no | not verified | list on ministry site; not checked |
| Peru | participatory method | no | not stated | not found |
| Tanzania | circuits listed in 1999 policy | no rule seen | not stated | none found |
| Canada | provinces/RTOs; StatCan map | StatCan map: yes (22 names) | yes | Ontario, Yukon open layers |
| NUTS | regulation | yes (EU members) | yes | geometry non-commercial |
| TTWA / LMA | algorithm and thresholds | yes | yes | TTWA pages OGL v3.0 |
| Wikivoyage | policy page | intended: yes, worldwide | intended: yes | text CC BY-SA 4.0 |
| Lonely Planet, Rough Guides | none found | per book | not guaranteed | copyrighted |

## Part A1. Tourism regions

### UN Tourism: Statistical Framework for Measuring the Sustainability of Tourism (SF-MST), final draft
UN Tourism, submitted to the UN Statistical Commission, 55th session (27 Feb to 1 Mar 2024); file dated 9 Feb 2024.
https://unstats.un.org/UNSDWebsite/statcom/session_55/documents/BG-4a-SF-MST-E.pdf
Endorsement by the Commission: **[snippet]** https://www.untourism.int/news/un-adopts-a-new-global-standard-to-measure-the-sustainability-of-tourism

- 2.72: "it is recommended that local tourism destinations are mutually exclusive and all local tourism connected areas are both mutually exclusive among themselves and also not overlap with local tourism destinations."
- 2.76: "Non-overlapping: These areas should not overlap and it is recommended that each area is territorially contiguous, noting the possibility of justified exceptions." Further criteria: "High concentrations of tourism supply or demand", "Internal homogeneity: ... If there is large heterogeneity, splitting the spatial area should be considered.", "Stability and flexibility", "Confidentiality", "Feasibility of measurement", "Public and private engagement".
- 2.77: "Generation of boundaries based solely on algorithms is not recommended."
- 2.73: "The registers of tourism areas should made publicly available" (sic).
- 2.75: "using administrative units for understanding the sustainability of tourism ... is likely to be analytically limiting".

**Analysis.** No thresholds, so two compilers would not get the same areas. It does not ask for the whole territory to be covered. It explicitly advises against algorithm-only boundaries, which is the opposite of our repeatability requirement.

### Australia
Tourism Research Australia (TRA) defines the regions; the Bureau of Statistics (ABS) publishes an approximation.
Layer description, ABS via Digital Atlas of Australia ("TR (2021) - ASGS Ed. 3", modified 2026):
https://www.arcgis.com/sharing/rest/content/items/3443394a732444fc9f22a8783c199cc2?f=json
- "Tourism Regions (TR) are an ABS approximation of tourism regions provided by Tourism Research Australia (TRA). They are administrative regions primarily used by Tourism Research Australia for research and policy purposes." Licence field: CC BY 4.0.

Research Data Australia record, "Tourism Regions 2020" (TRA), read through a summarising fetch tool: https://researchdata.edu.au/tourism-regions-2020/3513897
- "Tourism regions are defined in consultation with the relevant national and state/territory tourism organisations." TRA manages them between censuses and publishes revised files every other year. Licence CC BY 3.0 AU.

**[snippet]** 76 regions in ASGS Edition 3, built from whole SA2 statistical areas, not crossing state borders, "do not cover the whole of Australia"; ABS is removing Tourism Regions from ASGS Edition 4 (from July 2026), keeping correspondence files. The ABS pages returned HTTP 503 and the TRA page had an expired certificate, so none of this is verified:
https://www.abs.gov.au/statistics/standards/australian-statistical-geography-standard-asgs-edition-3/jul2021-jun2026/non-abs-structures/tourism-regions , https://www.tra.gov.au/en/regional/tourism-regions

### Brazil
Portaria MTur no. 9, 24 April 2025 (Diario Oficial, 28 April 2025), read from a copy of the official gazette pages:
https://encantosdosul.org.br/wp-content/uploads/2026/05/PORTARIA-Consolidada.pdf
- Art. 11: a tourist region must prove a regional governance body and "ser composta apenas por municipios: a) limitrofes ou proximos uns aos outros; e b) que possuam caracteristicas ou aspectos similares ou complementares que os identifiquem enquanto regiao turistica, tais como identidade historica, cultural, economica e/ou geografica." (accents dropped here)
- Art. 13: the state body "deverá evitar o excesso de Municípios em uma mesma região turística" and "deverá evitar regiões turísticas compostas por um único Município, exceção permitida para capitais".
- Art. 10: a municipality needs a tourism office, a tourism budget, at least one registered tourism provider, an active tourism council and a signed commitment.
- Art. 18: registrations "deverão ser renovados anualmente"; lapsed ones "serão automaticamente excluídos".

Ministry news, 28 Dec 2026: 3,021 municipalities in 365 tourist regions as of 24 Dec 2026.
https://www.gov.br/turismo/pt-br/assuntos/noticias/mais-de-190-cidades-ingressam-ou-renovam-cadastro-no-mapa-do-turismo-brasileiro-em-dezembro
A later act, Portaria MTur no. 1 of 30 January 2026, exists; its text was not readable, so whether it changes the articles above is unknown.

**Analysis.** Gaps by design (opt-in with yearly renewal). "Near each other and similar" cannot be repeated from the text. The list changes with municipal paperwork, not with travel geography.

### Japan
(a) "Tourism zones" (観光圏). Basic policy under the Tourism Zone Development Act, joint notice of the agriculture and transport ministries, latest amendment 23 July 2026:
https://www.mlit.go.jp/kankocho/content/001900574.pdf
- 「観光圏の区域を定めるに際しては、既存の行政区域にとらわれず、自然、歴史、文化等における観光地間の密接な関係に加え、生活圏としての関係を踏まえつつ、…中長期的に安定的かつ継続的に一体性を確保できるものかどうか、また、観光旅客による二泊三日以上の滞在に対応可能かどうかという観点から、地域において自主的に設定するものとする。」
  (Boundaries ignore administrative lines where needed, reflect close ties and daily-life areas, must be stably coherent and able to host a stay of 2 nights / 3 days, and are set voluntarily by the area.)
- Overview page (Japan Tourism Agency, updated 24 July 2026): https://www.mlit.go.jp/kankocho/page04_00024.html . Number of certified zones, 11 as of 2025: **[snippet]**.

(b) Common standard for visitor statistics, Japan Tourism Agency, December 2009: https://www.mlit.go.jp/kankocho/siryou/toukei/pdf/commonstandard02.pdf
- 「観光入込客統計は、都道府県単位での観光入込客数、観光消費額単価及び観光消費額を統計量とします。」 (The statistics are by prefecture.)

**Analysis.** (a) is a small set of self-declared areas with large gaps. The "2 nights" test is a usable size idea. (b) is just the administrative map.

### Thailand
National Tourism Policy Act B.E. 2551 (2008), section 17, copy on a marine-knowledge site, n.d.:
https://www.mkh.in.th/index.php?option=com_content&view=article&id=229&Itemid=192&lang=th
- 「คณะกรรมการอาจกำหนดให้เขตพื้นที่ใดเป็นเขตพัฒนาการท่องเที่ยวได้」「เขตพัฒนาการท่องเที่ยวตามวรรคหนึ่งจะกำหนดเป็นกลุ่มจังหวัด จังหวัด หรือพื้นที่เฉพาะก็ได้โดยให้ออกเป็นกฎกระทรวง」
  (The committee may declare any area a tourism development zone; a zone may be a group of provinces, one province or a specific area, and is set by ministerial regulation.)

The Bangkok Insight, 6 Sep 2022 (press, via summarising fetch tool): an action plan for 15 development zones. https://www.thebangkokinsight.com/news/business/941919 . "59 provinces" in those zones: **[snippet]**.

**Analysis.** "May declare" is discretion, not a partition rule. Zones can be parts of provinces. Completeness not established.

### Italy
Law 135/2001, art. 5 (copy on the environment agency's server): https://bogelso.sinanet.isprambiente.it/files/legge-135-2001.pdf
- "Si definiscono sistemi turistici locali i contesti turistici omogenei o integrati, comprendenti ambiti territoriali appartenenti anche a regioni diverse, caratterizzati dall'offerta integrata di beni culturali, ambientali e di attrazioni turistiche..." Local or private bodies promote them; regions recognise them.
- **[snippet]** The law was later repealed by legislative decree 79/2011 (Normattiva). Treat it as historical until checked.

ISTAT, classification of communes under Law 77/2020 art. 182, page header 19 Jan 2022: https://www.istat.it/it/files/2020/09/classificazione-turistica-comuni.Istat_.pdf
- The prevailing tourist category is "individuata prevalentemente sulla base di criteri geografici (vicinanza al mare, altitudine, ecc.) e antropici (grandi Comuni urbani)", subject also to minimum tourist presence; plus a density index in quintiles. Every commune is classified; 50.6% have tourism but no specific category, 21.5% are non-tourist.

**Analysis.** The ISTAT classification is repeatable and exhaustive but it labels communes; it does not form contiguous regions. Regional "ambiti" (e.g. Tuscany) were not read.

### France
INSEE Première, "Un million d'emplois liés à la présence de touristes", 16 June 2015: https://www.insee.fr/fr/statistiques/1283777
- "dans cette étude, les communes sont réparties en douze types d'espaces, classés eux-mêmes en quatre grandes catégories": urban (Paris unit; urban units of 100,000+; of 10,000 to 100,000), coast (four named coasts), massifs, other. A study typology ("dans cette étude").

INSEE Analyses Champagne-Ardenne no. 16, 16 Dec 2015: https://www.insee.fr/fr/statistiques/1304108
- "Les territoires touristiques en Champagne-Ardenne correspondent au zonage défini par l'Insee et Champagne-Ardenne Tourisme ... Ce zonage répartit les communes de la région en 9 zones touristiques."

No national, whole-territory list of French tourism destinations with a rule was found (search only).

**Analysis.** The typology is a good example of a repeatable cell labelling (coast, mountain, town size). The regional zonings are negotiated.

### Türkiye
Tourism Encouragement Law no. 2634, art. 3(b) as amended 18 July 2021: https://www.mevzuat.gov.tr/mevzuatmetin/1.5.2634.pdf
- Culture and tourism protection and development regions are areas important for tourism or rich in natural, historical and cultural values, "yeri, mevkii ve sınırları Cumhurbaşkanı kararıyla tespit ve ilân edilen alanları" (location and boundaries set by presidential decision).

Ministry page, n.d.: https://yigm.ktb.gov.tr/TR-9669/kultur-ve-turizm-koruma-ve-gelisim-bolgeleri-ve-turizm-merkezleri.html
- "1 adedi Turizm Bölgesi (TB), 4 adedi Turizm Alanı (TA), 72 adedi Kültür ve Turizm Koruma ve Gelişim Bölgesi (KTKGB), 163 tanesi Turizm Merkezi (TM) olmak üzere toplam 240 adet".

**Analysis.** Designated spots for planning and investment, not a partition.

### Peru
MINCETUR, "Disposiciones para la gobernanza y gestión de los destinos turísticos", 2023: https://cdn.www.gob.pe/uploads/document/file/5231578/Disposiciones%20para%20la%20gobernanza%20y%20gesti%C3%B3n%20de%20los%20destinos%20tur%C3%ADsticos.pdf
- 7.2: "los destinos turísticos son espacios físicos que no se encuentran circunscritos a una delimitación geopolítica". Starting point: the tourism development zones of the regional strategic plans.
- 9.1.1: participatory workshops; map the attractions; group them by circuits, routes and corridors; split main and secondary attractions; collect 7 years of visitor data for main ones; mark the support town where visitors sleep; draw the boundary.

**Analysis.** The most detailed "bottom-up" recipe found: attractions, then routes, then overnight base, then boundary. The grouping is decided in workshops, so not repeatable, and empty land stays unassigned. The idea "one region = an overnight base plus what is visited from it" is testable.

### Tanzania
National Tourism Policy, Ministry of Natural Resources and Tourism, September 1999: https://faolex.fao.org/docs/pdf/tan215787.pdf
- Annex I lists attractions under headings such as "The Northern Tourist Circuit", "The West", "Mount Kilimanjaro", "The Islands" (scan; headings only partly legible). No rule for delimiting was found in the text search.

**Analysis.** Circuits are routes between attractions, not areas. The Integrated Tourism Master Plan, which reportedly defines development zones **[snippet]**, could not be opened.

### Canada
Statistics Canada, The Daily, map "Tourism regions", page dated 25 Feb 2021: https://www150.statcan.gc.ca/n1/daily-quotidien/210225/mc-d001-eng.htm
- 22 names: whole provinces and territories, with Quebec, Ontario, Alberta and British Columbia split, including "Rest of Quebec", "Rest of Ontario", "Rest of Alberta", "Rest of British Columbia". No rule on the page.

Ontario, "Regional Tourism Organizations: geographic boundaries", metadata 12 Aug 2026, Open Government Licence - Ontario: https://open.canada.ca/data/dataset/bf1d02e2-2a7a-4ca5-80af-b79b84548344
Open portal search also lists a Yukon tourism-regions dataset under the Yukon licence.

**Analysis.** Exhaustive thanks to remainder regions; those remainders are not places anybody "ticks off". The USA was not examined.

## Part A2. NUTS and labour market areas

### NUTS
Regulation (EC) 1059/2003, consolidated 1 Jan 2024 (EUR-Lex): https://eur-lex.europa.eu/eli/reg/2003/1059/2024-01-01/eng
- Art. 3(1): "Existing administrative units within the Member States shall constitute the first criterion used for the definition of territorial units."
- Art. 3(2), average population of a class of units: NUTS 1 3 to 7 million; NUTS 2 800,000 to 3 million; NUTS 3 150,000 to 800,000.
- Art. 3(5): where no suitable units exist, aggregate "existing smaller contiguous administrative units", taking into account "geographical, socio-economic, historical, cultural or environmental circumstances"; "Some non-administrative units may, however, deviate from those thresholds because of particular ... circumstances, especially in the islands and the outermost regions."
- Art. 5(2): a boundary change from smaller units moving is not a NUTS amendment if it moves one percent or less of the population.
- Art. 5(3): non-administrative units may be amended only if this "reduces the standard deviation of the size in terms of population of all EU territorial units".
- Art. 5(4): amendments "every three years at the earliest", sooner only after a substantial administrative reorganisation.

Correspondence: Eurostat history page (n.d.) offers lists of changes 2016-2021, 2021-2024, 2024-2027: https://ec.europa.eu/eurostat/web/nuts/history
Geometry licence (GISCO "Statistical units", n.d.): https://ec.europa.eu/eurostat/web/gisco/geodata/statistical-units
- permission on condition that "the data will not be used for commercial purposes"; notice "© EuroGeographics for the administrative boundaries".

**Analysis.** Repeatable only as an outcome of government choices: the thresholds apply to the average of a class of units, not to each unit, and aggregation criteria are open. Worth borrowing: a change threshold, a minimum interval between revisions, a measurable test for allowing an amendment, and published change tables. EU scope only; boundaries not free for commercial use.

### Travel to work areas (UK)
ONS, "Commuting to work, changes to Travel to Work Areas: 2001 to 2011", 8 Dec 2015: https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/articles/commutingtoworkchangestotraveltoworkareas/2001to2011
- "generally at least 75% of an area's resident workforce work in the area and at least 75% of the people who work in the area also live in the area. The area must also have a working population of at least 3,500. However, for areas with a working population in excess of 25,000, self-containment rates as low as 66.7% are accepted."
- Of 243 areas from 2001 "only 31 (13%) have remained unchanged in area". 2011 areas published August 2015. Open Government Licence v3.0. **[snippet]** 228 areas in 2011.

### European harmonised labour market areas
Eurostat, "European harmonised Labour Market Areas: methodology on functional geographies with potential", 2020 (CC BY 4.0): https://ec.europa.eu/eurostat/documents/3888793/10992115/KS-TC-20-002-EN-N.pdf/5a6258be-6c53-64fa-971c-2b19908ab442
- Four parameters: minimum and target self-containment, minimum and target number of workers. "The default values for tarSC are between 0.75 and 0.8 ... For the parameter minSC, the default values are between 0.6 and 0.6667."
- One validity function trades size against self-containment; it must hold for both supply and demand sides. Clusters that fail are dismembered and regrouped.
- "The output of the algorithm may not be the final solution. The fine-tuning procedure is designed to check for contiguity and deals with enclaves/exclaves."
- National and European scales use different parameters; Polish values give 339 areas, Portuguese values applied to the same building blocks give 83.
- Countries "react with different sensitivity to the change in parameter values".
Software: R package LabourMarketAreas **[snippet]**.

**Analysis.** This is the one family that a stranger could repeat from the text, given the commuting matrix, building units and parameters, except the fine-tuning step. Exhaustive, flat, exclusive. It measures daily life, not travel; commuting data do not exist uniformly worldwide, and empty or tourist-only areas get absorbed by cities. The method (building blocks, size/cohesion trade-off, remainder handling, contiguity repair) transfers; the data do not.

## Part B. Guidebooks

### Wikivoyage written policy
"Geographical hierarchy", revision of 22 Nov 2026, CC BY-SA 4.0: https://en.wikivoyage.org/wiki/Wikivoyage:Geographical_hierarchy

Levels: Earth > continents > continental sections > countries > regions (> more regions) > cities > districts; "Other divisions/rural areas". "Levels in the hierarchy can be skipped if they don't make sense." The country level "cannot be skipped".

- Purpose: "The point of the hierarchy is not to nitpick about geographical niceties, but to organize our work."
- Region: "A region is a subnational division that is climatically, culturally, geographically, or politically coherent." "Due to the diversity of regions, there is no single rule for regionalization, beyond doing our best to use divisions that are useful for the traveler."
- When to add a level: "we only add a level of regions when there is too much content in the existing breakdown." Frequently "much 'flatter' than the official political or administrative breakdown."
- Count: "The 7 ± 2 rule ... a good target is around seven items, plus or minus two. With fewer than five items, the subdivision starts to appear inefficient and excessive; with more than nine, it becomes difficult for the reader". Violations are allowed when "there's just no logical alternative".
- Grounds for drawing, in order listed: 7±2; traditional definitions ("It's best when possible to follow these traditional groupings"); political or legal definitions; geography; language or cultural definitions.
- Overlap: "No two regions at the same level of the hierarchy should overlap." A subregion may be listed under two parents if content does not overlap; the breadcrumb shows one.
- Gaps: "Regions and districts breakdowns should never leave any gaps. Wikivoyage is a guide to the world".
- Cross-border regions: preferably one region; handled as "extra-hierarchical regions" outside the tree, "used sparingly".
- Too large a piece: where one geographic region takes most of its parent (Honshu in Japan), it is tagged extra-region and its divisions are used instead.
- Remote places: "they should still go somewhere". Overseas territories go "into regions along geographic (not political) lines"; a territory not too far away can be a region of its country (Jan Mayen, Easter Island).
- Special status: categorisation "should make sense to a visitor from abroad; especially when it comes to transportation and border controls". French Guiana is a "country" in South America, Svalbard a region of Norway, Taiwan and Transnistria countries.
- Floor: "There should be enough scope in the article to have at least 4 or 5 good quality destinations or attractions, especially for regions."

"Avoid long lists", revision 12 Feb 2026: https://en.wikivoyage.org/wiki/Wikivoyage:Avoid_long_lists
- "Regions should generally have no more than nine cities/towns/villages and nine other destinations. If there are more, consider splitting". "if a region has more than nine cities in it and there's no helpful way to divide it into subregions, don't split it." "Changes to regions must be discussed on the article's talk page".

"Extraregion" (revision 7 Aug 2021) also takes "administrative regions that may be important to officials but do not matter much to travellers" out of the tree. https://en.wikivoyage.org/wiki/Wikivoyage:Extraregion
"Region article template" (revision 9 Jul 2026): "Regions are somewhat nebulous organizational groupings". https://en.wikivoyage.org/wiki/Wikivoyage:Region_article_template

### Divisions compared (top level)

**Wikivoyage** (`https://en.wikivoyage.org/wiki/<Country>`, "Regions" section)
- Thailand (29 Dec 2026), 5: Northern, Isaan, Central, Eastern, Southern. "can also be grouped into into five geographic and cultural regions" (sic).
- Italy (25 Nov 2026), 6: Northwest, Northeast, Central, Southern, Sicily, Sardinia (groupings of the 20 administrative regions).
- Japan (31 Dec 2026), 9: Hokkaido, Tohoku, Kanto, Chubu, Kansai, Chugoku, Shikoku, Kyushu, Okinawa. "conventionally grouped into nine regions".
- Nepal (1 Jan 2027), 5: Himalayas, Kathmandu Valley, Middle Hills, Western Tarai, Eastern Tarai. "based on the country's elevation, which are more useful for travellers" than the 7 provinces.
- Tanzania (2 Jan 2027), 6: Central, Northeast, Northwest, Pembwe and the Southeast, Southern Highlands, Zanzibar. No rule stated.

**Lonely Planet** country guides, "Covers:" line on the publisher's shop (`https://shop.lonelyplanet.com/products/<country>`). No rule on the page.
- Thailand (pub. 1 Aug 2026), 9: Bangkok & Around; Central; Northern; Chiang Mai Province; Northeastern; Ko Chang & the Eastern Seaboard; Hua Hin & the Upper Gulf; Ko Samui & the Lower Gulf; Phuket & the Andaman Coast.
- Italy (1 Apr 2025), 16: Rome; Lazio & Abruzzo; Turin & Piedmont; Italian Riviera; Milan & the Lakes; Venice; Dolomites & the Northeast; Bologna & Emilia-Romagna; Florence; Tuscany; Umbria & Le Marche; Naples & Campania; Puglia; Calabria & Basilicata; Sicily; Sardinia.
- Japan (1 Jul 2026), 11: Tokyo; Mt Fuji & Around Tokyo; Central Honshu & the Japan Alps; Kyoto; Kansai; Hiroshima & Western Honshu; Northern Honshu; Sapporo & Hokkaido; Shikoku; Kyushu; Okinawa & the Southwest Islands.
- Nepal (1 Sep 2025), 6: Kathmandu; Around the Kathmandu Valley; Kathmandu to Pokhara; Pokhara & Around; Terai & Mahabharat Range; Trekking Routes.
- Tanzania (1 Nov 2023), 9 "and more": Dar es Salaam; Zanzibar; Southeastern; Southern Highlands; Western; Lake Victoria; Central; Northern; Northeastern.

**Rough Guides** web "Where to go" (`https://www.roughguides.com/<country>/`, modified Jul-Aug 2026). These are web pages, not the books' tables of contents.
- Italy, 17 cards: Tuscany; Emilia-Romagna; Lombardy and the Lakes; Piemonte and Valle d'Aosta; Puglia; Sicily; Friuli-Venezia Giulia; Liguria; Le Marche; Basilicata and Calabria; Campania; Abruzzo and Molise; Umbria; Venice and the Veneto; Southern Lazio / Rome and Lazio; Sardinia; Trentino-Alto Adige.
- Japan, 10: Around Tokyo; Hokkaido; Kyushu; Kansai; Kyoto & Nara; Central Honshu; Shikoku; Okinawa; Northern Honshu; Western Honshu.
- Nepal, 9 cards, mixing places and activities: Kathmandu and Patan; Western Terai; Mountain biking; Eastern Terai and hills; Trekking; Rafting and kayaking; Central Hills; Western Hills; Kathmandu Valley.
- Thailand: the map shows 4 (Gulf coast, Bangkok, Isaan, Andaman coast); linked subpages also include Central Plains and Deep South. Incomplete on the web.
- Tanzania: no region list found.
- Rough Guides states no rule; its footer forbids reproduction without written permission.

**Analysis.**
- None of the three divisions can be regenerated from a written text. Wikivoyage says so itself.
- Where a strong traditional division exists (Japan) the three largely agree in outline; they differ mainly by carving out cities (Tokyo, Kyoto) and merging or splitting. Where there is none (Tanzania, Nepal, Thailand) they differ much more.
- Size follows content: guidebooks give big cities their own chapter and merge thin areas. Wikivoyage's 5 Italian groups plus islands are far larger than "Tuscany size"; its next level down would be the comparison to make (not read).
- Nepal chapters overlap or are routes (Trekking), so guidebook chapters are not a partition.

## Analysis across sources

**Repeatable from the text alone:** TTWA and European LMA (except fine-tuning); ISTAT's commune classes and INSEE's commune typology (labels, not regions). NUTS only for the constraints, not the boundaries. None of the tourism-region schemes.

**Worldwide coverage:** only Wikivoyage aims at it, with a written no-gaps, no-overlap rule (actual completeness not checked). No official tourism scheme or rule gives it; SF-MST is worldwide guidance but delimits only destinations.

**Ideas worth testing independently**
1. Size/cohesion trade-off with two floors and two targets (LMA), with cohesion measured on travel data instead of commuting.
2. Split by content, not area: split above about 9 notable destinations, do not keep a region below 4-5 (Wikivoyage). Run it over point data and look at the resulting sizes.
3. Overnight base plus what is visited from it as the seed (Peru's method; Japan's "2 nights" test), then assign all remaining land to the nearest or best-connected seed.
4. Label every small cell by objective type (coast, massif, town size), then merge contiguous cells (INSEE, ISTAT).
5. Stability rules: change threshold, minimum revision interval, measurable amendment test, published change tables (NUTS).
6. Use guidebook and Wikivoyage divisions only as a test set: where independent divisions agree, a candidate rule should reproduce the boundary.

**Unusable, and why**
- Opt-in or designated areas (Brazil, Japanese zones, Thai zones, Türkiye): gaps, political or administrative triggers.
- "Near and similar" or "in consultation" criteria: not repeatable.
- Remainder regions ("Rest of Ontario"): exhaustive but not places.
- Circuits and routes: lines, overlap, no cover of the land.
- NUTS geometry for a commercial product: non-commercial condition.
- Guidebook chapter lists as a basis: no rule, copyrighted, different from series to series.

## Not read or not verified
- ABS ASGS pages (HTTP 503) and TRA tourism-region pages (expired certificate): Australian construction rule, count, coverage, Edition 4 removal.
- data.gov.au (site down until 4 Jan 2027).
- Portaria MTur no. 1/2026 (Brazil): page carries no text. Brazil map data licence.
- Japan: certification requirements document; number of zones; boundary data.
- Thailand: ministerial regulations naming the zones and provinces; the National Tourism Development Plan.
- Italy: legislative decree 79/2011; regional laws and "ambiti" (Tuscany page did not answer); ISTAT tourist districts.
- France: Atout France and Code du tourisme definitions.
- Peru: General Tourism Law 32392 (404 / 503).
- Tanzania: Integrated Tourism Master Plan (no connection); official statistics by zone (NBS and Bank of Tanzania files not readable as PDF or no zone table found).
- Canada: Statistics Canada tourism-region definitions and unit correspondence; Ontario's tourism-regions page text. USA not examined.
- TTWA detailed method, lookup tables, Northern Ireland; NUTS change files themselves.
- Guidebooks: printed tables of contents; Lonely Planet or Rough Guides internal rules (none published was found); Bradt, Frommer's; Wikivoyage's lower region levels and map policy.
- Open licences for geometry were confirmed only for: Australia (ABS layer), Ontario, Yukon (listed), Wikivoyage text.
