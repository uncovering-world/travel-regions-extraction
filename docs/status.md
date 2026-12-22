# Status

Updated: 2026-12-22.

## Focus

A first release of the political territory set (Stage 1; names: R068) for Track Your Regions. The rules for Stage 1 are decided (D038–D088 in [decisions.md](decisions.md), R045–R068 in [spec.md](spec.md)); the [draft release package](../experiments/release-draft/README.md) is built from them and can be inspected on a local map ([tools/map-viewer](../tools/map-viewer/)). Stage 2 comes after the first release (#28).

**The first release is the 2026 edition** (owner, 2026-12-22): the latest facts we have, cutoff 2026-12-31; the next edition is the end of 2027 (D049). The goal is a release TYR can implement points of view on.

## Done on 2026-12-22

- Views of states that are not parties: until now they repeated the controller. What those states say is now collected in [data/state-positions](../data/state-positions/README.md): `collect.py` reads who recognises whom (10 entities, 1,943 rows) and four UN roll calls (5 political territories, 965 rows); statements only reading can find go into `positions.csv` with the `ctr-positions` skill (so far six claims of parties). The build turns them into views (D085 / R066): 2,099 known views of disputed political territories in `release/views.csv`, each with its basis; every other pair is unknown instead of repeating the controller. 42 of the 56 disputed political territories have only the parties' own views so far. Votes are now read from the UN Digital Library and are the newest on each text (Crimea 16 December 2026, the Golan and the settlements 7 December, Georgia 4 June); a state that abstained or stayed away this year has no view from a vote, although it voted yes last year (the US on Crimea, Colombia on the Golan).
- A disputed political territory has no country of the project's own (D086 / R067): `regions.csv` gives `controller` and `claimants`. TYR must read these and `views.csv`.
- Views corrected from sourced claims: Western Sahara east of the berm is Morocco's under Morocco's view; the Sahrawi republic (EH) has a view, both parts its own; the Spratly Islands are China's, Taiwan's and Viet Nam's under theirs (the Philippines, Malaysia and Brunei claim a part or only sea: no country; Brunei has no view of its own any more); the Cyprus buffer zone is Cyprus's under its view.
- Land in the wrong country: `check_countries.py` compares every separate piece of land with World Polygons. Fixed: Abyei (30,160 → 10,422 km²), Israeli-held land by the Shebaa Farms that stood in Lebanon, and 14 groups of islands (St. Martin's, Surin, Coco, Big Diomede, Turtle Islands …). Left with a reason: 19 pieces, mostly land borders the two sources draw differently (`inputs/known_countries.csv`); the largest is 237 km² between Malawi and Zambia.
- `manifest.json`: cutoff 2026-12-31, and `left_out` names the one GADM unit no political territory takes (the Caspian Sea).

Track Your Regions now works with the political territory set directly: its session for the revised catalogue model (TYR #2634) sends requests and defects by cross-session message. Its list of requests is local to TYR (`docs/local/research/2634-method/v9/canon-requests.md` in that repository). TYR has adopted D049: a trip's date picks the release of its year, so no dated attribution periods are needed. Catalogue points for R060 are a read-only snapshot under `~/tyr-exports/`; OSM extracts come from the dev stack's keeper (the Syncer session), one batched request per planet pass.

## Done on 2026-11-19

- D074 / R060 adopted: a small piece of geometry is fixed by hand only where a traveller does something there.
- The uncommitted work of 2026-10-05 is committed: the Cooch Behar enclave exchange, the Chong-Kara transfer, D073 in the render, and the list of real exclaves.
- D073 corrected in practice (a note on D073): only strips move, i.e. parts with no point more than 2 km from their edge. Before this, Ayia Napa and Paralimni were given to Dhekelia and Kodinar to Junagadh. The list of moved and kept parts is computed at full precision and shipped as `release/cut_off_D073.csv` (TYR request 3).
- Antarctica reads AQ under every point of view (D040).
- Northern Cyprus is OSM's outline; GADM's ZNC is bound to Cyprus, so Nicosia south of the Green Line is Cyprus.
- Research: [boundary providers beyond GADM and OSM](research/2026-11-19-boundary-providers.md).

## Done on 2026-11-20–21

- Names fixed (D087 / R068): base substrate, political territory set, travel canon. Seven places where older rules mix the last two in substance are Q024; the first to decide is whether claims to uninhabited land stay without a territory in the first release. Shaksgam already has a base unit of its own (GADM `Z02`, 4,577 km², bound to CN), so there the residents test (R051) is the only obstacle, not a missing outline. The import tree is now `political_territory_set.json` (D088).
- D075 / R061 adopted: every political territory carries an access mark (ordinary, expedition, closed) in `regions.csv`; how to evidence closure is Q022. TYR counts expedition political territories on a line of their own.
- Own outlines add only land where GADM has none: `geometry/land/<file>` (the outline intersected with World Polygons 11.4). Before this, Northern Cyprus, Somaliland and Essequibo gained their territorial sea.
- D076 / R062 adopted: every political territory has a `common_name` (CLDR 48 for coded political territories, Wikipedia titles for descriptive area names; TYR request 23).
- D077 amends R062: where the CLDR plain name has a qualifier ("SAR", " - "), the short or variant form is used — Hong Kong, Macao, Congo (DRC), Congo (Republic); D080 adds a bracketed second name at the end (Myanmar).
- D078 / R063 adopted (TYR request 33): ground two GADM units of different political territories both draw goes to the political territory with the longer shared border; amended by D079: the substrate is cleaned as a coverage (snap 1e-7°, longest border, gap 0) and the release states the recipe; on GADM 4.1 all 2,353 strips are sub-millimetre lenses that snapping removes. Our own render does not clean yet.
- D081 / R064 adopted (2026-11-23): land World Polygons 11.4 draws and GADM 4.1 does not goes to the political territory it borders longest, else to the political territory of its World Polygons country code; unmatched pieces are listed. The [missing-land experiment](../experiments/missing-land/README.md) found 88,219 such pieces, 11,903 km². D083 (2026-11-23): only pieces of at least 0.01 km² are added. The build is `experiments/release-draft/added_land_D081.py`; GADM 4.1 leaves a 16.5 km² hole over central Dublin with 21 catalogue points. World run of 2026-11-23: 554,407 pieces, 155,552 km² added to 236 political territories; after mapping the Coral Sea Islands to AU and deciding Banc du Geyser (TF), Conejo (HN) and an Abu Musa islet by R051 with evidence, 4 pieces (48 km²) stay undecided: Minerva Reefs and Imia/Kardak (World Polygons 'Heipethes Islands'), which have no holder in our sources; TYR takes them as gaps named in the release notes (2026-11-24). Of 529 catalogue points in no GADM unit, 113 now fall in added land, 14 lie on islets under the floor, 402 lie in water in both sources.
- D082 amends D079 / R063 (2026-11-23): the cleaned coverage is the one-window result, computable in longitude windows with the seams cleaned again (TYR's measurement: one window needs 60–80 GB; five windows fit in 14 GB).
- Vélez de la Gomera, the Chafarinas and Alhucemas now fall to ES, not to Ceuta or Melilla (`inputs/binding_overrides.csv`): before this they followed Morocco's view of the two cities (2026-11-24).
- Release format: cut-off points at 7 decimals; `geometry/` rebuilt from scratch with a per-file `sources.csv`; `manifest.json` `status` is `draft` or `release`.

## Waiting for the owner

- The open questions that remain: Q015, Q016, Q018, Q019, Q020, Q013.
- Bir Tawil: whether a party's stated boundary attributes land to a neighbour under its view (TYR no longer needs it).
- Stable keys for retired ISO codes (TYR request 6); TYR uses `x-cs-1993` meanwhile. The five de facto states are written as in R067 (`abkhazia` …); TYR's own keys are `x-abkhazia` ….

## Active

- TYR requests: done on 2026-11-22 — 20 (`no_country_basis`), 11 lease part (`lessee`, `lease_until`), 33 (D078/D079, substrate cleaning), 34 (cut-off points inside their piece), 35 (a holder for every licence). Open: 22 (Stage 1 cells as rows, a `stage1_cell` column at Stage 2), 6 (keys for reused codes), the rest of 11 (D049's lapsed-rule mark and D043 (5)'s fighting flag have no computed facts yet). TYR will measure a world-wide `ST_CoverageClean` window on GADM 4.1.

- Release draft (#22), open items:
  - D081 built (`added_land_D081.py`); Minerva Reefs and Imia/Kardak stay undecided until a holder is sourced; TYR needs no country per view for special places (its rule O1: the land counts for the holder under every view); the added land is joined into the release draft (`membership.csv` precedence 3, `manifest.json` `added_land`, the 4 undecided pieces in `gaps.csv`); Roca Partida is not in World Polygons and needs another source;
  - Hans Island (is the 2022 agreement in force?): the Folketing consented on 19 December 2023 (ft.dk, B 14, 2023-24 session, timetable; read through en.wikipedia Hans Island, revision 1386274128, 2026-11-22); Greenland's Inatsisartut approved it on 31 May 2023 (naalakkersuisut.gl); Canada's ratification and the date of entry into force are not found (Global Affairs Canada's treaty database was unavailable on 2026-11-22). Uninhabited, 1.3 km²: kept with GL until entry into force is confirmed;
  - map rendered and checked 2026-12-22: all 16 places fixed that day look right in the pictures; `check_display.py` now checks every country (it had skipped US, IN, BD, MM, CU, ID and others) and finds no unexplained fragment (58 with a reason in `inputs/known_fragments.csv`; 18 of them only say that two drawings under 1 km² differ, not checked for people or roads). The 256 slits inside countries, most in Indonesia, are GADM's own and are invisible at any scale a reader uses;
  - licences: settled for now (owner, 2026-12-22). The release goes from this project to TYR, the owner's own project, and is not published. `added_land_D081.geojson` (1 GB) is derived from GADM, whose terms forbid redistribution without permission (https://gadm.org/license.html): it stays out of git and is handed to TYR on the maintainer's machine. If TYR ever publishes the data, the owner asks GADM's authors then. No GADM geometry is or ever was in this repository. The 25 outlines that use OpenStreetMap are under ODbL. A licence for the project's own tables and code is not needed for this release;
  - news of October–December 2026, a first pass by web search on 2026-12-22, not entered as facts: no new recognition and no border treaty in force was found. Still pending: the UK–Mauritius treaty on Chagos (UK ratification paused), the French–Dutch border treaty on Saint Martin (Dutch approval missing), a ceasefire in Ukraine (talks). To open and read: the UK–EU agreement on Gibraltar, applied provisionally from July 2026, and a report that South Sudan recognised Somaliland, which newer sources contradict;
  - every strip of 1 km² or more that D073 moved was compared with World Polygons on 2026-12-22: six went to a country or political territory neither source names and are now decided by hand (`inputs/cut_off_hand.csv`: Kafia Kingi, three at Essequibo, two beside Dhekelia). The 0.6 km² near Pyla that went to Dhekelia is Dhekelia's in World Polygons too: settled;
  - known inaccuracies the first release ships with, unless a source turns up: the villages near the Okpara River stay on GADM's line between Benin and Nigeria (no source found draws them); of the Baikonur lease only Plot No. 1 has an outline, the far plots stay Kazakhstan's; Hans Island stays whole with GL; the four undecided pieces in `gaps.csv`; the largest land border the two sources draw differently, 237 km² between Malawi and Zambia, follows GADM;
  - TYR's review of the candidate found enclaves in the wrong country; fixed on 2026-12-22 with 12 outlines (Campione d'Italia, Ormidhia and Xylotymbou, Sankovo-Medvezhye, Baarle, the Macao bridge port, and six stretches of border at catalogue points, among them Tornio and Nova Gorica). `check_countries.py` now also starts from World Polygons, and `check_points.py` lists TYR's catalogue points whose country differs: 24 of 22,834, most of them bridges and tunnels. Open among them: 9/11 Living Memorial Plaza (152 m from the line between PS and IL) and Malinithan (TYR says Arunachal Pradesh, GADM Assam; OpenStreetMap is not clear);
  - how precise a border must be: R060 stands until TYR's study ([track-your-regions#3387](https://github.com/uncovering-world/track-your-regions/issues/3387)) is done; no hand work on strips that meet none of its conditions;
  - the package is a release candidate since 2026-12-22: TYR read commit 23d6fd4 with the big file on 2026-12-22 and reports nothing in the data that blocks the release (a check, not a load: TYR's loader, track-your-regions#2979, is not built); next, on the owner's word, `status` `release` and a tag;
- Known GADM defects for Stage 2, reported by TYR: Lake Erie filed wholly under Ohio (TIGER/Line splits it), Uttarakhand and Himachal Pradesh listed three times each, a Ukrainian unit named "?".
- Long term: a release for every year from 2000 ([#30](https://github.com/uncovering-world/travel-regions-extraction/issues/30)).

## Next step

Answer TYR's open requests and settle a rule for GADM's overlaps. Then add the islands GADM lacks, clear the open items above, cut a first release candidate and answer TYR's remaining requests.
