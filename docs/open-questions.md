# Canonical Travel Regions — open questions of the model

Version: 0.4.12-draft. Date: 2027-01-01. Changes in 0.4.12-draft: Q026 closed, answered by D104. Changes in 0.4.11-draft: Q026 added (D109). Changes in 0.4.10-draft: Q025 closed (D102). Changes in 0.4.9-draft: Q025 added (D101). Changes in 0.4.8-draft: Q015 narrowed by D097. Changes in 0.4.7-draft: Q024 item 7 narrowed by D089. Changes in 0.4.6-draft: Q024 added by D087, wording of R068. Changes in 0.4.5-draft: Q023 narrowed by D085. Changes in 0.4.4-draft: Q023 added by D084. Changes in 0.4.3-draft: Q022 added by D075. Changes in 0.4.2-draft: Q021 added by D070. Changes in 0.4.1-draft: Q014 narrowed and Q020 added by D065. Changes in 0.4.0-draft: Q006 closed; Q001–Q005 and Q007–Q012 annotated or narrowed by the owner's decisions of 2026-10-03 (D038–D053); Q013–Q019 added; Q017 closed and Q016 narrowed by D054–D055.

The order reflects the potential scale of change to the world map: from a change in the definition of almost all regions to changes in individual classes and in history. These are model questions. "Which document is required now?" and "Where does the line run on date t?" are data tasks, not separate items of this list.

## Q001 — Narrowed: CR-W accepted; CR-J normative adoption remains open

**Status: narrowed; resolved for regime-based mandatory separation.** Rules R007–R012, R038/R039/R044; decisions D032–D037. The current production Stage 1 core is `S1-core-v1`, CR-W only, with all five gates. One admissible witness is sufficient regardless of frequency; the absence of a certificate is not equality.

The open remainder of Q001: whether to accept CR-J as an independent institutional responsibility dimension when current hard D may be equal. CR-J is a well-defined normative candidate, not adopted; J1–J6 are fully preserved in [review §4.2](../experiments/q001/stage1-rule-review.md#42-operational-definition-independent_final_admission_jurisdiction) and the [candidate YAML](../experiments/q001/stage1-rule-candidates.yaml). A separate normative decision is needed, not additional geographic facts for the sake of a preferred outcome.

Undefined territorial/legal identity is rejected from the production and production-candidate core. `Q001.identity` is kept as a historical P3 model blocker, not as a mandatory production dimension. P3 is non-production/model-unresolved and is not the Stage 2 destination model. Possible preservation of exact legal status without CR-W remains Q006; a curated registry is not permitted by this decision.

P1/P2/P3 remain historical profiles whose results are not reinterpreted as `S1-core-v1`. D004–D007 are kept as accepted product regressions; if CR-W does not guarantee them, the conflict/requirement remains explicit, without automatic transfer to Stage 2. Residual Q002/Q004/Q005/Q006/Q007/Q008/Q009/Q011 remain open; the architectural Q012 is not resolved here either.

Note, 2026-10-03: the reference registry (D038, R045) separates states, dependencies with their own ISO 3166-1 entry and perspective-dependent areas without a legal proof per pair, which removes most of the cases CR-J was meant for. The CR-J remainder stays open.

**Next distinguishing experiment:** synthetic NX-01/NX-02/NX-04 from the review — independent capacities versus offices/shared apex under fully identical D, with a check that these premises are compatible with exact S/H. **Closure criterion for the remainder:** explicitly accept or reject the additional institutional invariant CR-J with J1–J6 and generic counterexamples. This does not declare the full Stage 1 semantics complete. [Adoption record](../experiments/q001/stage1-core-adoption.md).

## Q002 — For which set of travellers and which decisions is homogeneity needed?

**Impact: almost all visa/permit/document boundaries.** R007, R011–R014, R038.

"An ordinary traveller" does not define a set: a citizen, a resident, a refugee, a holder of an emergency document, a researcher, a yachtsman and a tourist may have different rights. Is a split required for one rare class? Should long stays, work, medical and diplomatic trips be included? Dependence on the route may also be non-territorial.

The part resolved by D032/R044: in the accepted civilian-short-stay-v1, one valid class-based witness is sufficient without a frequency threshold, including rare documents; S must not be changed for the sake of an individual case. The remainder is the exact applicability and the extension of the context/hard-output domain, not a repeated choice of a frequency threshold.

Options: universality for all persons/purposes; a fixed civilian short-stay scope; typical profiles with explicitly acknowledged incompleteness. The specification provisionally chooses the second option and allows rare documents. The domain C must not be changed for the sake of a convenient result in an individual case. Completeness applies only to the explicitly chosen profile and scope: it does not mean knowledge of all conceivable traveller contexts outside them.

Narrowed, 2026-10-03 (D050, R056): a class whose trip is defined by onward travel to a third territory (transit), a class defined by travelling in an organised group, and a class of residents of a neighbouring border area are not witness classes; a rule that admits visitors only through a tour operator is a witness. The rest of this question stands.

**Experiment:** run one and the same geographic set for an ordinary passport, several citizenships, a refugee document, a residence permit, arrival by yacht and a long stay. **Closure criterion:** the formal scope C and the list of hard outputs are published; it is known which differences intentionally remain overlays.

## Q003 — What does it mean to cover the whole travel space?

**Impact: a huge part of the Earth's surface and all boundary features.** R002–R004, R025, R026; D001, D016, D017.

A destination-only universe requires a definition of destination and changes with accessibility. Land-only excludes travel by sea and over shelf ice. The full surface requires a partition of the ocean, the high seas, ice and ambiguous coastal features. Air and underground travel would require a different dimensionality, not new land polygons.

The relation of the territorial sea to land needs to be defined: does it belong to the same region, to a separate maritime region, or is it outside the universe? An EEZ must not automatically be treated as the same kind of territory. Antarctica land and the Treaty Area are also distinct. LAND_V0 is an explicit temporary limitation of the experiment.

Note, 2026-10-03 (D040): the Antarctic land in U is one Stage 1 cell, with claims as overlays (R026); which physical types of Antarctica belong to U is still this question.

**Experiment:** inland lake, South Pole, ice shelf, ocean cruise point, low-tide reef, reclaimed island, closed island. **Closure criterion:** for each physical type, inclusion and the principle of classification are defined, independently of sovereignty and accessibility.

## Q004 — Do customs and biosecurity really divide canonical geography?

**Impact: from a few special territories to a large number of internal zones.** R013, R016, R017; D011.

A choice is needed between a mandatory split by traveler-facing formalities, all such formalities as overlays, or a limited class of external customs jurisdictions. The problem is not whether there is a declaration on a particular island: even knowing all the rules, the boundary of the class has to be explained.

Narrowed, 2026-10-03 (D050, R056): answered for entry payments — a mandatory fee or purchase on arrival does not separate, and only rules on who may enter and for how long do (visa, permit, separate control, stay limit); fees are markers. Customs and biosecurity formalities as such remain open. The owner's wording ("only rules on who may enter and for how long") points to their not separating either; that reading is to be confirmed, not assumed.

**Experiment:** Åland, Canary Islands, Ceuta/Melilla, Heligoland, Büsingen, Livigno, Tasmania, Hawaii, California. First compare the formalities without names and political statuses. **Closure criterion:** one test applies to external and internal zones; if an identity correction is needed, the dependence on Q001 is explicit.

## Q005 — Where does a region end and an access overlay begin?

**Impact: thousands of permit areas, parks, bases and protected islands.** R009, R014, R017, R025–R027.

If every mandatory permit is sufficient, a multitude of objects will become regions of their own. If all permits are overlays, many restricted destinations are lost. The word destination by itself does not solve the problem. Area or number of visitors create an arbitrary scale unless approved as a product parameter.

R014 already excludes local border, military, nature-conservation, site-specific, route-specific and activity-specific restrictions from the sufficient grounds for a split. This remains true even if the overlay coincides with a whole district or federal subject: administrative scale is not a criterion. The open part of Q005 is now narrower: which general predicate distinguishes such an overlay from a permission for ordinary civilian admission into the candidate territory as a destination as a whole.

Narrowed, 2026-10-03 (D050, R014, R056): the owner adopted the convention this question asks for. A standing rule that makes presence in a whole unit conditional on a permit for an ordinary visitor separates that unit, if the unit is a whole top-level unit of its country or a smaller detached unit with a rule written for it; a permit for part of a unit, a border band, a list of places, a closed town or a single valley stays a marker. Open: the operational definition of the units and a rule covering several top-level units (Q015).

**Experiment:** Mount Athos, Tibet, Galápagos, Lord Howe Island, North Sentinel Island, Montserrat exclusion zone, Antarctic protected area, an ordinary national park and airport airside. **Closure criterion:** a scope-level predicate or an honestly approved convention of size/institution, not a list of exceptions by name.

## Q006 — Should a legal dispute preserve a separate identity without travel discontinuity?

**Status: closed, 2026-10-03 (D038, D043–D048).** A dispute is kept separate when a declared perspective of the reference registry places the area in another country (R045), subject to the treatment by kind: border-line disputes are special places (R050); islets and paper claims are political territories where civilians live (R051); zones with no single holder are political territories where civilians live and the parties state an outline (R052); leases follow the lessor (R053). A claim no declared perspective shows gives a marker. This explains D006 and D007 by a general norm, the closure criterion below; whether the release build confirms the derivation is check V011, not this question. The text below is kept for history.

**Impact: all disputed/occupied areas and the residual political territories of controlling states.** R010, R016, R022, R024; D006, D007, D013, D014.

Different de facto authority inside a disputed area justifies an internal split. It does not prove separation from the ordinary territory of the same controller. Claims are declared overlays, but D007 requires that Western Sahara not be dissolved into Morocco. One must not quietly add "disputed=true" to the hard signature and keep asserting that a dispute divides nothing.

Options: only proven access/legal-route consequences; an independent international-status identity criterion; a separate product class of disputed territories with explicit inclusion rules. In the third option it has to be explained what distinguishes a significant dispute from any border claim.

**Experiment:** the western part of Western Sahara vs Morocco; Crimea vs ordinary Russia; Golan vs Israel; Aksai Chin vs China; an unenforced claim to ordinary territory. **Closure criterion:** D006/D007 are explained by a general norm, or it is recorded which accepted constraint is incompatible with the chosen model.

## Q007 — How to represent joint, gradual and shifting control?

**Impact: conflict zones and the precision of the overall partition.** R015, R024, R028–R030.

Who controls entry, who patrols at night, who administers civilian affairs and who applies the law are not always one actor. Even with perfect observations, a binary controller may not exist. A choice is needed: a vector of functions, a primary control role, or special zones of joint regime.

A separate question: is a complete point-wise assignment mandatory as a computational convention, or must it also mean confident knowledge? The specification allows a provisional assignment with uncertainty, but not an invented factual contour.

Narrowed, 2026-10-03 (D043, R048, R049): the holder of an area is the party whose officers can in practice admit, refuse and remove a civilian; rules that cannot be enforced there do not count; parts held by different parties have their own holders. A forcible change of control follows the settling rule, and while fighting moves the line no area is delimited and the regions touched carry a flag. Open: what applies when the holder test cannot tell the parties apart (Q016), and joint regimes beyond the zones of R052.

**Experiment:** West Bank Areas A/B/C, Gaza, Cyprus buffer zone, UNDOF area, Siachen, Ukraine frontline. **Closure criterion:** a model of control functions and the behaviour for an uncertain strip are defined; an observation update does not pass it off as a change of sovereignty.

## Q008 — What stability is needed for a new boundary to change the partition?

**Impact: the map over time, especially sanitary restrictions and conflicts.** R012, R015, R017, R031.

A "temporary measure" may last for years, while a new permanent jurisdiction has so far existed for one day. A threshold of 30/90/365 days would be a model decision, not a fact. It has to be decided whether we assess the intended duration, the institutional nature, the actual duration, or a combination with hysteresis.

R044 adopts a narrow sufficient standing/constitutive gate for CR-W without an age threshold; incident/emergency measures are not promoted by duration. The remainder of Q008 is ambiguous institutional classification and fuller temporal semantics; the question is not closed.

Narrowed, 2026-10-03 (D043, D049): stability is handled at release level. A boundary from an uncontested entry rule enters after two consecutive yearly releases and leaves three years after the rule ends (R055); a forcible change of control is accepted after three quiet calendar years or an explicit act (R049). G-TIME is unchanged. Open: the classification of emergency and incident measures under G-TIME, and the counting details of Q019.

**Experiment:** one scope with restrictions for 1 day, 3 months and an indefinite period; a change of control with identical travel consequences; a new admission jurisdiction with a published start date. **Closure criterion:** the stability predicate does not require knowledge of the future and defines split/merge events without exceptions by country.

## Q009 — How much spatial dependence is admissible inside one region?

**Impact: the number of cells after intersecting all scopes.** R006–R009, R014, R017, R027.

If TravelDecision may refer to coordinates arbitrarily through overlays, the whole Earth can be left as one region. If coordinates are forbidden altogether, one airport with several procedures destroys homogeneity. Hard dimensions, invariant inside a region, and soft dimensions, for which internal geography is allowed, need to be defined.

Narrowed, 2026-10-03 (D050, R056): transit limits, group-only and local-border-traffic schemes, fees, permits for part of a unit and entry rules whose scope fails the scope test are markers inside a region, not boundaries.

**Experiment:** a common admission regime plus different entry points, transit procedures, local permits and a customs zone crossing a control boundary. **Closure criterion:** an identical signature guarantees exactly the enumerated homogeneity; overlays are not used to bypass mandatory splits.

## Q010 — When does region_id change and how are visits recomputed?

**Impact: historical sets and user accounting, not necessarily the number of today's regions.** R031–R033.

After a small change of a boundary, both identities can be kept. After a part is carved out, a successor is usually needed. But the quantitative boundary between these events is not defined. The percentage of area should not be used as a hidden criterion.

Provisional hypothesis: split/merge create new IDs; a rename and a digitization correction keep the ID. It is not decided how to treat "the same territory" after a change of status, nor how to map a visit in the past onto the modern set.

Note, 2026-10-03 (D049, R055): the set of regions changes only at a yearly release. Correspondence tables and a de-minimis rule are Q019.

**Experiment:** rename; coastline correction; transfer of an enclave; division of an admission jurisdiction; merging of two regions; late correction of an old line. **Closure criterion:** an event taxonomy and rules for historical/current visit views are published without loss of the original evidence.

## Q011 — Are explicit product conventions admissible?

**Impact: honesty and manageability of exceptions, especially Antarctic/identity cases.** R008, R010, R026, R035; D004, D016.

A fully derived map may contradict the intuitive requirements of the project. A managed list of conventions is technically admissible, but it changes the meaning of falsifiability: what is then checked is conformance to the rules and the published conventions, not only to independent facts.

Narrowed, 2026-10-03: the owner adopted explicit conventions with IDs and rationale — the reference registry as a declared product rule (D038), one Antarctic Stage 1 cell (D040), and whole-unit presence permits (D050). Further conventions still need their own decision; none may be added silently.

**Experiment:** try to satisfy literal UKOT-separateness, non-overlap and a single Antarctic cell simultaneously. **Closure criterion:** either a general rule removes the conflict, or the conventions are approved as a separate part of the model with an ID, rationale, domain and tests. Until then such exceptions must not be accepted silently.

## Q012 — How does Stage 2 determine the destination partition?

**Impact: the travel canon inside every Stage 1 cell.** Rules R009 and R040–R042; decisions D024, D026, D027, and D029.

Stage 2 must treat destination semantics as first-class inputs while producing a deterministic, exhaustive, mutually exclusive refinement. Candidate factors include geographic coherence, destination identity, itinerary coherence, gateway or travel-graph structure, cultural-regional coherence, and stable traveller-facing destination concepts. Their definitions, interactions, thresholds, evidence requirements, and temporal behavior are not yet specified.

The open question is how to choose a reproducible destination partition without using desired territory names as hidden labels or allowing arbitrary subdivision. The solution must preserve `Stage2Partition refines Stage1Partition`. Q001/P3 cannot be used as a substitute because territorial/legal identity and destination identity are separate concepts.

Note, 2026-10-03 (D040): the Antarctic Stage 1 cell is divided in Stage 2 by how and from where travellers reach it, also taking into account how people who work there see it; the operational criteria belong to this question.

**Closure criterion:** publish a name-blind Stage 2 contract with typed inputs, deterministic conflict and uncertainty behavior, refinement tests, and adversarial cases. This patch does not choose that contract.

## Q013 — How are outlines and custom geometries sourced, pinned and versioned?

**Impact: every cell the substrate cannot represent.** R028, R047; D042.

R047 says where an outline comes from — a line the parties state — and that the substrate is extended with a custom geometry where it has no fitting unit. It does not say which sources carry such lines, how a geometry is digitised from them and pinned, how its version relates to the release and to the substrate's version, or how a cell is bound to substrate units when it does exist. As of 2026-10-03 only 23 of the register's 210 areas are linked to Natural Earth and 10 to Wikidata.

Narrowed on 2026-10-04 by D056: the sources are Natural Earth, GADM, OpenStreetMap and custom geometries from cited documents; left open is how a geometry is pinned and versioned and how a political territory is bound to substrate units. Narrowed again by D059: custom geometries come from Natural Earth first, then OpenStreetMap or Commons maps, then digitised documents; political territories bind to GADM 4.1 units as in the [GADM binding](../experiments/gadm-binding/README.md).

**Closure criterion:** a design that, for each cell, names its geometry source and version, reproduces the geometry from a pinned input, and reports a cell whose substrate has no fitting unit instead of approximating it silently (consumer contract C6).

## Q014 — Which attributions make up the declared perspectives, and how are errors in them handled?

**Impact: which perspective-dependent areas become cells.** R045; D038, D039.

D038 declares ISO 3166-1 and the national points of view of Natural Earth. Not decided: whether Natural Earth's default attribution is also a declared perspective (the first world draft counted it); how features that equal a whole ISO 3166-1 entry, opaque codes for "shown as disputed" and plain errors in Natural Earth's columns are treated; and whether names may be taken from it (the proposal: attribution only, not names).

**Closure criterion:** a published reading of the pinned editions that lists each perspective, each correction with its source, and the resulting cells.

Narrowed on 2026-10-04 by D064: parties without a Natural Earth view get their own, from their sourced claims. Open within it: whether de facto authorities count as parties with a view, and how each claim's outline is sourced.

Narrowed on 2026-10-04 by D065: Natural Earth's attributions are a lead, not a perspective of their own; how its errors are handled no longer decides any boundary. The remaining points (de facto authorities, sourcing a claim's outline, unchecked differences) move to Q020.

## Q015 — Scope test details: what is a top-level or detached unit, and what does a rule over several units give?

**Impact: which entry rules make political territories.** R014, R056; D050.

The scope test of R056 needs: a source for a country's top-level units that is not tied to one substrate; what counts as detached (an island, an exclave) and as "a rule written for it, not a line in a list"; and what a unit "with exceptions" is. One rule over several top-level units satisfies the test for each of them (the owner's known rough case: five Mexican states under one card); whether that gives one political territory per unit or one political territory for their union is not decided — CR-W gives no witness between them.

Narrowed, 2026-12-24 (D097): one rule over several units gives one political territory, not one for each. The definitions of top-level and detached units stay open; `process/3-facts.md` uses ISO 3166-2 for the first.

**Closure criterion:** generic definitions with counterexamples, and a decision on rules over several units.

## Q016 — Areas with no single holder that are not political territories

**Impact: special places in buffer zones, divided islet groups and undecidable control.** R048, R051, R052; D043, D045, D046.

Two cases have no decided outcome: (a) an islet group held in parts by several parties with no line between the parts — it has no single country in the project's attribution; (b) a zone of kind `own_regime` that is not a political territory (no residents or no stated outline) — which political territory takes its land, given that the zone is never split between the neighbours; (c) — an area where the holder test of R048 cannot tell the parties apart — was closed by D055 (civil administration, otherwise no holder).

**Closure criterion:** a rule for each case that keeps R003/R004 and draws no line the parties do not state (R047).

## Q017 — Unclaimed land and areas with no agreed boundary

**Closed on 2026-10-03 by D054 (R058).** The owner confirmed the treatment agreed in principle once the outline principle (D042) and the holder test (D043) were adopted.

## Q018 — How are special places carried and attributed?

**Impact: every special place and how the consumer shows it.** R045, R046, R054; D041, D044, D048.

Open: how Track Your Regions carries special places (the owner expects a category of their own, something like "border curiosities"; to be raised with TYR as an importer need, not changed from here); how a declared perspective's attribution of a special place's land is reported when the land lies in a region of another country; what happens to a special place whose land lies in more than one region; and when a recently resolved dispute stays a special place.

**Closure criterion:** a release format for special places and the matching TYR importer need, with the attribution of each special place per perspective.

## Q019 — Release mechanics not yet decided

**Impact: the consumer's view of change between releases.** R032, R055; D049.

D049 fixes the yearly release, entry after two consecutive releases and exit after three years without the rule. Not decided: how the three years are counted against releases (calendar years from the suspension, or year-end cut-offs without the rule); whether releases ship a correspondence table between identifiers; whether a de-minimis rule applies to geometry corrections (the proposal: 1% of a region's area); and how a correction of an error of ours between releases is published.

**Closure criterion:** the owner decides each point, recorded in R055 or R032.

## Q020 — What counts as a sourced claim, and what happens to Natural Earth's differences until they are checked?

**Impact: which disputed areas become political territories under D065.** R045; D064, D065.

D065 builds every country's point of view from its sourced claims and treats Natural Earth's views as a lead. Not decided: which documents count as a claim (law, constitution, official map, government statement, a claim pressed at a court) and whether one is enough; what a claim is when the sources disagree (a constitution that keeps it while an unratified treaty renounces it); whether de facto authorities have views (from Q014); how the outline of a claim is sourced where the claimant publishes no line (R047); and whether a Natural Earth difference that has not been checked yet keeps cutting a boundary in drafts until it is.

**Closure criterion:** the owner decides each point, recorded in R045.

Narrowed on 2026-10-04 by D067: a reliable secondary source with the quoted passage is enough, marked with its evidence level. Narrowed on 2026-10-04 by D068: a claim counts until renounced by an explicit act in force; and by D069: a party that is already a political territory attributed to itself has a view. Still open: the outline of a claim without a published line; unchecked Natural Earth differences.

## Q021 — How recent must the official step be for a paper claim to make a political territory?

**Impact: which paper claims with residents are political territories and which are curiosities.** R051; D070.

D070 makes a paper claim with residents a political territory only while the claimant presses it by an official step within the last N years. Not decided: N, and whether every kind of step listed in D070 counts the same.

**Closure criterion:** the owner sets N, recorded in R051.

Closed on 2026-10-05 by D071: steps in at least two distinct years of the last ten.

## Q022 — What evidence shows that a place is closed?

**Impact: which regions are marked `closed` rather than `expedition` or `ordinary`.** R061; D075.

D075 marks a region closed when civilians are barred and no permit opens it, and travel advice does not count. A published act (a decree, a regulation, a declared military zone) would settle it, but closure orders are often not public themselves. The first run found no act for any tested place, although Shebaa Farms is closed in practice: its roads are not open to civilian traffic and visits run only with military escort. Not decided: which other evidence suffices. Candidates (proposal, not adopted): an official statement of the holder that civilians are not admitted; the holder's own published map of a closed zone; or consistent recent reports from independent sources of civilians being turned away with no permit route on offer.

**Closure criterion:** the owner sets the evidence standard, recorded in R061.

## What is intentionally not included in this list

Exact visa scopes of islands, the state of border crossing points, the current line of control, coastline quality and the availability of authoritative polygons are tasks of collecting and verifying facts. They are marked in the CSV as `evidence_status`/`premises`. Resolving them may unblock the application of an already defined rule, but does not automatically answer Q001–Q012.

The first useful experiment should compare several explicitly named profiles on one small set of facts. The main indicators: violated accepted constraints, the number of unresolved outcomes, the number of unjustified splits, the number of regions and the sensitivity of the result to a change of profile. Reducing unresolved by manually assigning the "correct" regions is not progress of the model.

## Q023 — How do the positions of a state that is not a party turn into its point of view?

**Impact: which country a political territory counts for under the views of most states.** R045, R065, R066; D084, D085.

**Status: narrowed by D084 and D085.** Decided: non-recognition of a breakaway entity (R065); statements, recognitions, votes and their order, and that a view is unknown where nothing applies (R066).

Open: explanations of vote that qualify a "yes" are not collected; most disputed political territories have no mass source, so almost every third state's view of them is unknown until statements are entered; whether a statement can lapse with time. The facts are in [data/state-positions](../data/state-positions/README.md).

## Q024 — Which rules written for "regions" hold for political territories, which for travel regions, and which for both?

**Impact: what a release promises, and what happens to it when the travel canon exists.** R003, R004, R005, R009, R026, R032, R046, R050–R053, R055, R059, R061, R062; D087.

Until D087 one word named the pieces of both sets. Reading every rule on 2026-12-22 found these places where the two are mixed in substance, not only in words:

1. **Coverage** (R003, R004): full coverage without overlaps is written for "regions" and checked on the political territory set. Presumably it holds for both.
2. **What a release is** (R055, R059 against R005, R009): R055 calls a release the canon; R005 and R009 call Stage 1 internal and only Stage 2 final. What is released today is the political territory set.
3. **Counting** (consumer contract C3, a proposal; [importer needs](proposals/tyr-importer-needs.md), items 4 and 5): "3 of 17 regions of Spain" can be kept only by the travel canon.
4. **Identity** (R032): the rules are written for final regions, and the ids shipped are those of political territories. Not decided what happens to `ES` when Stage 2 divides it. Proposal, not adopted: political territories keep their ids; a travel region has its own id and a field naming its political territory.
5. **Special places** (R046): the parent is a political territory today; for a traveller it would be the travel region.
6. **Access mark and common name** (R061, R062): written for what a traveller sees, attached to political territories today. R061 says the mark moves to the finest region at Stage 2; R062 says nothing.
7. **Residents test** (R050–R053): it was adopted for what a visitor meets, and its effect is political: claimed land without civilians gets no territory, so some points of view cannot be assembled (Shaksgam). D063 names this cost for line disputes. Not decided whether it stands for the first release. Narrowed on 2026-12-23 by D089 / R069: large uninhabited claimed land (2,500 km² and more) gets a political territory; smaller land does not. How such territories relate to travel regions stays open.

**Closure criterion:** the owner decides each point; the rules concerned then name the set they mean.

## Q025 — By which general rule is the Gaza Strip a political territory of its own?

**Status: closed on 2026-12-30 by D102.** No rule is made for it: Palestine is one political territory, and the travel canon may divide it. The text below is kept as it was.

**Impact: one territory today; every land whose parts are run by different authorities.** R048, R049, R051, R072, R075; D092, D101.

The owner decided that Palestine is two political territories and asked for a rule (D092). The rule was the entry rule, which makes no territory any more (D101). What is known:

1. By R072 the West Bank and the Gaza Strip stay one while their holders have an agreement that the land is one unit. The agreement is between Israel and the Palestinian side; whether Hamas is bound by it has to be shown by a source.
2. Israel holds the land behind the Yellow Line, a line that has moved since the ceasefire; so the strip itself is not to be cut along it (R049).
3. The session on requirements reports (2026-12-30) that an armed group that wants to govern the whole country is not to be named as the one who runs a part. If that covers Hamas, "who runs it" gives the strip no answer of its own there.

A candidate, not checked: a part without a land connection that the government of its country does not run. Before it is proposed it is tried on all lands of the register.

**Closure criterion:** a rule without a name in it that keeps the strip apart, tried over all lands, and adopted by the owner.

## Q026 — What does the view of a claimant show that itself says that the status is open?

**Status: closed on 2027-01-01; it was answered before it was asked.** Requirement 2 of [What the political territory set must do](https://github.com/uncovering-world/track-your-regions/blob/main/docs/vision/political-territory-set.md), adopted by D104, says: "For every territory and view: one country or none, and under a claimant's view the claimant." So the view of Pakistan shows Pakistan. That it calls the status open stands with the evidence for the claim. The text below is kept as it was.

**Impact: the country shown for 31 catalogue places in the parts of Kashmir that India runs, and perhaps for the parts that Pakistan runs.** R045, R067, R078; D109.

By rule 22 of [process/rules.md](../process/rules.md) each party's view shows its own claim as right. Pakistan claims Kashmir (R078, item 1.2), but its official map calls the land disputed, with a final status still "to be decided". Shown today: Pakistan. The adviser of 2027-01-01 would show no country, with the note that Pakistan claims the land and wants a vote.

**Closure criterion:** the claims that rest on item 1.2 of R078 are listed with what each claimant says of today, the consequences for views and places are counted, and the owner decides.
