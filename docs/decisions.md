# Canonical Travel Regions — decision log

Version: 0.4.34-draft. Date: 2027-01-01. Related documents: [spec.md](spec.md), [open-questions.md](open-questions.md).

The current normative decisions on Stage 1 are D032–D037, extended by the owner's decisions of 2026-10-03, D038–D091: a reference registry of countries, Antarctica, special places, outlines, the settling rule for contested control, the treatment of each kind of disputed area, yearly releases, amendments to CR-W and the product profile. Earlier research/experimental entries preserve the history but do not override them. D004–D007 remain accepted product constraints.

## How to read the log

`accepted` is used only for an explicit requirement of the user. `tentative` means a research proposal or a new formalisation, accepted only as a hypothesis of this specification. `unresolved` means a contradiction or an insufficiently defined model decision. A request to fix the formatting of a research report does not count as agreement with all of its conclusions. A research report is not a record of user approval.

## Sources of the original decisions

| Source ID | Material | What is actually available |
|---|---|---|
| S01 | User, "Rules for partitioning territories", 2026-09-10 | The visible original message: a single-tier, non-overlapping, complete partition, conditional independence, take entry into account; UK overseas separately; do not merge Réunion with France, Crimea with Ukraine, Western Sahara with Morocco in the travel sense |
| S02 | "A global single-level partition of the world into travel-territories", 2026-09-10 | The report was read in full, 985 lines; Library ID libfile_d734666989b48191ae91201e44ad6d07. Sections "Delineation criteria", "Disputed, overseas and integration cases", temporal/provenance |
| S03 | "A global single-tier partition of the world into travel territories", 2026-09-11 | The report was read in full, 2203 lines; Library ID libfile_d2bdf9e1b63c8191b5014d5ea8f0be2b. Adds a separate territorial identity criterion and a safe merge algorithm |
| S04 | "The difference between Codex and Work", 2026-09-11 | Visible are the user's messages about Linux, continuing the research, experiments and the created Project; a search found a fragment of the assistant's answer of 19:16:20 UTC about Project/Work → specification/data → git/Codex. There is no full transcript |
| S05 | The current user assignment, 2026-09-11 | A direct requirement for four files, stable rule IDs, falsifiability, 50–100 adversarial cases and a ban on fitting to a desired list |
| N01 | The present formalisation | New engineering proposals of this release. They are not attributed to previous conversations |

The Library IDs are given for exact lookup of the original reports. The external primary sources E01–E04 and the limits of their verification are given in spec.md. S02/S03 record the history of proposals; their geographic statements do not automatically become current verified facts.

## Decisions confirmed by the user

### D001 — Complete single-level partition

- Decision: the geographic area of coverage must be partitioned completely and without overlaps into a single level of territories.
- Rationale: one and the same visited point must not belong to several counted territories at the same time.
- Rules: R001–R005.
- Counterarguments: a hierarchy is convenient for navigation and aggregation, but it can be stored outside the canonical partition.
- Status: accepted.
- Basis: S01, S05. The composition of the universe itself remains Q003, not accepted.

### D002 — Travel perspective and entry regime

- Decision: assess conditional separateness from the traveller's point of view; at a minimum, take the entry regime into account.
- Rationale: state affiliation does not fully describe the conditions of a visit.
- Rules: R006, R007, R011, R012.
- Counterarguments: "affects travel" without a limit on scale leads all the way to car parks, guarded zones and individual sites.
- Status: accepted as regards the goal and the inclusion of entry; the specific thresholds/sufficiency of individual factors are tentative.
- Basis: S01. The words "at a minimum" do not mean agreement to any customs/permit split.

### D003 — Reproducibility and checking for contradictions

- Decision: move from research to reproducible experiments; do not compile a final world map now and do not fit the rules to a list.
- Rationale: general criteria must be open to refutation.
- Rules: R001, R008, R033–R036.
- Counterarguments: concrete examples are needed as product constraints; they should be kept, rather than treating every expected outcome as forbidden.
- Status: accepted.
- Basis: S04, S05. The detailed structure of the manifest is N01, tentative.

### D004 — Count British overseas territories separately

- Decision: do not treat British Overseas Territories as an ordinary part of the UK in the travel partition.
- Rationale: an explicit example of the desired conditional territorial separateness.
- Rules: R010, R018, R026.
- Counterarguments: "each one separately" does not define a split inside a composite territory; Antarctic claims cannot be turned into overlapping canonical cells. The user did not separately approve Crown Dependencies here.
- Status: accepted as an original requirement; universal application and the Antarctic exception are unresolved, see D016, Q001.
- Basis: S01. S03 extends this to a general identity model, but the extension is not confirmed by the user.
- Note, 2026-10-03: territories with their own ISO 3166-1 entry are separated through the reference registry (D038, R045). The Antarctic exception is now an explicit convention (D040): the British Antarctic Territory stays inside the single Antarctic Stage 1 cell.

### D005 — Réunion is separated from metropolitan France

- Decision: Réunion does not belong to one ordinary travel region together with the European territory of France.
- Rationale: S01 gives an explicit example; S02/S03 link it to the territorial entry scope. E01 confirms the difference in Schengen applicability.
- Rules: R012, R019.
- Counterarguments: some travellers enjoy common rights; this does not remove the differences for the others. Separateness from the metropole does not prove that Réunion cannot be merged with some other overseas component.
- Status: accepted for the relationship to the metropole. "Exactly one separate region Réunion" is not approved.
- Basis: S01; S02/S03, the corresponding sections; E01/E02. Réunion is within the EU customs territory, so a customs exception cannot be used as a false basis.

### D006 — Crimea is not an ordinary travel territory of Ukraine

- Decision: do not include Crimea in one ordinary travel region together with the rest of Ukraine.
- Rationale: S01 sets a distinction from the point of view of a visit. This is not a denial of Ukraine's legal sovereignty.
- Rules: R015, R022, R024.
- Counterarguments: the separateness of the travel region from Ukraine does not say whether the territory must be merged with ordinary Russia or where exactly to draw the boundary; control and rules change over time.
- Status: accepted only for the original distinction. The remaining conclusions of D013 are tentative.
- Basis: S01; S02/S03 contain a stronger recommendation than the user's message itself.

### D007 — Western Sahara is not ordinary Morocco

- Decision: Western Sahara must not disappear into the ordinary travel territory of Morocco.
- Rationale: an explicit example from the user; the travel separateness of the disputed area must be preserved.
- Rules: R022, R024; a possible, as yet unresolved basis in R010.
- Counterarguments: a common admission/control regime on one side of the disputed boundary may give no witness for a split from Morocco. UN status by itself is insufficient under R016. This is a real tension between the requirement and the regime model.
- Status: accepted as a product constraint; the general mechanism is unresolved (Q006).
- Basis: S01. The requirement of two cells along the Berm is a separate D014, not accepted by the user.

## Research proposals not confirmed as final decisions

### D008 — Separate identity, legal status, control and traveller reality

- Decision: store independent layers and do not reduce them to country.
- Rationale: one physical trip may be permissible in fact and impermissible under the law of another relevant jurisdiction.
- Rules: R017, R022–R024, R034, R037.
- Counterarguments: the schema and the display are more complex; a legal assessment and an asserted claim must be distinguished, so as not to equate them automatically.
- Status: tentative, a strong concordant proposal of S02/S03.
- Basis: S02 "Formal model", S03 "Sovereignty, claims and recognition".

### D009 — Common visa areas are overlays

- Decision: EU/Schengen/CTA do not become parent canonical territories; common policies are reused.
- Rationale: overlapping scopes cannot be fitted into a single tree.
- Rules: R005, R011, R012, R017.
- Counterarguments: the prohibition on merging by a common visa does not by itself prove which territories to keep separate. An admission jurisdiction or a defined identity is needed.
- Status: tentative, directly supported by accepted R005.
- Basis: S02/S03, the examples of France/Germany and the Crown Dependencies.

### D010 — Additional criterion of territorial identity

- Decision: S03 proposes separating external territorial jurisdictions even when travel regimes are identical.
- Rationale: to satisfy the UKOT constraint and avoid turning the list of visits into a pure map of visas.
- Rules: R010, R018–R021.
- Counterarguments: "separate" is defined through the desired result; the difference between Åland and Sicily, between a remote island and an overseas jurisdiction, is unclear. A registry cannot be justified by the registry itself.
- Status: unresolved.
- Basis: S03 "A separate territorial identity criterion". S02 relies on this factor less strongly; this is a substantive change, not only formatting.

### D011 — Customs/biosecurity as a conditional hard split

- Decision: S02/S03 propose a split where the traveller has substantial obligations.
- Rationale: an identical visa may hide mandatory declarations and import restrictions.
- Rules: R013, R016, R017.
- Counterarguments: the same criterion may fragment Tasmania, Hawaii, California and a multitude of internal quarantine zones; the notion of substantiality is not defined.
- Status: unresolved for the general criterion.
- Basis: the criteria tables of S02/S03. A deficiency of the model cannot be closed by one additional customs document.
- Note, 2026-10-03: a mandatory fee or purchase on arrival does not separate (D050, R056); customs and biosecurity formalities as such remain Q004.

### D012 — MultiPolygon and no automatic island split

- Decision: geographic disconnectedness by itself does not create a region.
- Rationale: physical shape is not obliged to change the admission jurisdiction.
- Rules: R009, R021.
- Counterarguments: an island can be a separate unit of travel without formalities; this is a question of identity, not of poor transport data.
- Status: tentative.
- Basis: S02 "Enclaves, exclaves", S03 safe merge.

### D013 — Crimea separate from ordinary Russia as well

- Decision: S02/S03 recommend a separate disputed cell Crimea/Sevastopol, merged neither with ordinary Ukraine nor with ordinary Russia.
- Rationale: the legal routes, the applicable legal restrictions and the conflicting status/control profile differ.
- Rules: R008, R012, R022, R024.
- Counterarguments: separate control explains the boundary with Ukraine, but not automatically the one with Russia. A territorial legal-route witness or a general identity criterion is needed. Whether Crimea/Sevastopol is one cell or two is also not decided.
- Status: tentative.
- Basis: S02 "Crimea", S03 "Crimea"; do not extend the accepted status of D006.
- Note, 2026-10-03: under the reference registry (D038) an area that a declared perspective attributes differently from the others is a cell of its own, which in the first world draft gives Crimea a cell separate from both Ukraine and Russia; its attribution follows the settling rule (D043). This entry itself is not promoted.

### D014 — Splitting Western Sahara by operational control

- Decision: S02/S03 propose at least two areas on the two sides of the Berm, linked by a common dispute_id.
- Rationale: different actual conditions of control and access.
- Rules: R015, R022, R024, R028, R030.
- Counterarguments: a map of the Berm is not identical to an exact current map of control; buffer/restricted strips and changes of control may require a different refinement. Two areas do not prove the separation of the western part from Morocco.
- Status: tentative. Exactly two final cells are not approved.
- Basis: the corresponding sections of S02/S03. E03 confirms only the legal-status layer.
- Note, 2026-10-03: the reference registry (D038) separates the parts that declared perspectives attribute differently; outlines come only from lines the parties state (D042).

### D015 — Check St Helena / Ascension / Tristan da Cunha separately

- Decision: one constitutional unit may not be atomic for the travel model.
- Rationale: the research reports point to different territorial admission/permit systems of the components.
- Rules: R011, R012, R018.
- Counterarguments: three names do not prove three final regions; the competences and scope of each component must be compared, including the permits of uninhabited islands.
- Status: tentative.
- Basis: S02/S03, the UKOT sections. S02 explicitly states the need to check Tristan da Cunha.

### D016 — Antarctica initially as a treaty-space cell

- Decision: one provisional cell for the chosen Antarctic universe; claims separately, stations as access objects.
- Rationale: overlapping claims cannot be turned into mutually exclusive regions without an additional rule.
- Rules: R002–R005, R014, R026.
- Counterarguments: one treaty regime does not prove one destination identity; territorial protected areas have permits. The land universe does not coincide with the Treaty Area. An explicit limitation of D004 is required for the British Antarctic Territory.
- Status: tentative; reconciliation with the literal "each UKOT separately" is unresolved. Superseded by D040 (2026-10-03).
- Basis: S02/S03 "Antarctica"; E04. It is not an exception accepted by the user.

### D017 — Closed territories are not excluded from coverage

- Decision: store visitability separately, including uninhabited/closed.
- Rationale: the opening of a territory must not create Earth that was previously absent.
- Rules: R002, R003, R025.
- Counterarguments: the original "space that can be visited" admits a narrower reading of the universe.
- Status: tentative; Q003.
- Basis: S02 restricted destinations; S03 "Closed and occupied areas".

### D018 — Temporal facts, provenance and bitemporality

- Decision: separate the time of validity from the time of knowledge, and preserve source_scope and history.
- Rationale: to reproduce old answers and correct history without losing the audit trail.
- Rules: R031–R034.
- Counterarguments: expensive for a first experiment; the full operational SLA from the research is not needed while there is no production engine.
- Status: tentative.
- Basis: S02 temporal rules; S03 "Provenance at the level of the fact". Daily updating is not considered an obligation of the project.

### D019 — Work/research and git/experiments

- Decision: the architectural answer proposed moving from Project/Work/Deep Research to a specification and data, then to a git repository and reproducible experiments with Codex.
- Rationale: discussion of the rules and repeatable computations need different working artifacts.
- Rules: R001, R033, R037.
- Counterarguments: this is an organisation of the work, not a choice of a specific GIS stack. The analysis can be carried out with different tools.
- Status: tentative for the tooling; the wish for experiments is accepted D003.
- Basis: S04, the found fragment of the assistant; not a full transcript. A repository, Python/Go, PostGIS and specific datasets were not approved in the available material.

## New formalisations of this release

### D020 — Coarsest partition instead of an undefined "minimal atom"

- Decision: build the common refinement of the boundaries and merge by the full hard signature; show all unresolved predicates explicitly.
- Rationale: homogeneity by itself admits infinite fragmentation; a merge criterion and a check of independence from order are needed.
- Rules: R006–R010, R035.
- Counterarguments: the equality of all policies cannot be proven by sampling; the identity discriminator is not yet defined.
- Status: tentative.
- Basis: N01, develops the safe merge of S03. This is not a ready algorithm for constructing the whole Earth.

### D021 — Intersecting hard boundaries are refined, not overwritten

- Decision: the blanket precedence stack of S02 is not used to erase one mandatory boundary with another.
- Rationale: an immigration scope and a control boundary may intersect; both must be preserved.
- Rules: R009, R028–R030.
- Counterarguments: when one line has different sources, a resolution policy is still needed. Giving up last-wins does not resolve a source conflict automatically.
- Status: tentative.
- Basis: N01; an explicit departure from the recommended precedence of S02, consistent with the common-refinement idea of S03.

### D022 — CSV as a set of assertions, not a catalogue of recognised regions

- Decision: record the comparison target, premises, basis, factual verification and model issues separately from the expected outcome.
- Rationale: a split from the metropole does not mean a single atom; a negative factor does not prove a merge; intuition must not become the test oracle.
- Rules: R008, R034–R036.
- Counterarguments: many real cases will remain conditional until the fact-finding work is done. This is an acceptable limit of the stage.
- Status: tentative for the schema; the adversarial approach is accepted under S05.
- Basis: N01.

## Two-stage architecture decisions

### D023 — Final regions remain single-level

- Decision: the published Canonical Travel Regions output remains one exhaustive, mutually exclusive, single-level partition.
- Rationale: construction stages must not become a user-visible parent/child ontology.
- Rules: R003–R005, R043.
- Status: accepted.
- Basis: explicit user architecture decision, 2026-09-12.

### D024 — Construct the partition in two refinement stages

- Decision: construct the final partition through Stage 1 Mandatory Separation followed by Stage 2 Destination Partition.
- Rationale: hard travel boundaries and destination semantics answer different questions and require different evidence.
- Rules: R009, R039–R041.
- Status: accepted.
- Basis: explicit user architecture decision, 2026-09-12.

### D025 — Stage 1 establishes mandatory hard boundaries

- Decision: Stage 1 finds boundaries the final partition may not cross, using only accepted hard dimensions.
- Rationale: admission, legal/access, jurisdiction, and materially relevant control differences can require separation without deciding destination structure.
- Rules: R007–R017, R039.
- Status: accepted.
- Basis: explicit user architecture decision, 2026-09-12.

### D026 — Stage 2 only subdivides Stage 1 cells

- Decision: `Stage2Partition refines Stage1Partition`; Stage 2 cannot merge across a Stage 1 boundary.
- Rationale: mandatory separation must be monotonic through construction.
- Rules: R009, R041.
- Status: accepted.
- Basis: explicit user architecture decision, 2026-09-12.

### D027 — Stage 2 introduces destination semantics

- Decision: destination identity, geographic and itinerary coherence, gateway structure, and related destination concepts are first-class Stage 2 inputs.
- Rationale: the final travel partition must be able to distinguish destinations even when Stage 1 finds no hard boundary.
- Rules: R040.
- Status: accepted; algorithm unresolved in Q012.
- Basis: explicit user architecture decision, 2026-09-12.

### D028 — `hard_compatible` is not a final merge decision

- Decision: rename the Q001 outcome `may_merge` to `hard_compatible`.
- Rationale: complete and equal hard signatures establish only that Stage 1 requires no boundary; Stage 2 may still split the units.
- Rules: R008–R009, R035, R038.
- Status: accepted.
- Basis: explicit user terminology correction, 2026-09-12.

### D029 — Territorial/legal identity differs from destination identity

- Decision: territorial/legal identity remains a possible unresolved Stage 1 separator, while destination identity belongs to Stage 2.
- Rationale: institutional status and coherent travel-destination meaning are separate predicates. P3 addresses only the former.
- Rules: R010, R040, R042.
- Status: accepted distinction; territorial/legal predicate and destination algorithm remain unresolved.
- Basis: explicit user architecture decision, 2026-09-12.

### D030 — Finer subdivisions are outside project scope

- Decision: subdivisions finer than the Stage 2 canonical destination partition are outside this repository's ontology.
- Rationale: an external finer-granularity product must not distort either construction stage.
- Rules: R043.
- Status: accepted.
- Basis: explicit user scope decision, 2026-09-12.

## Local access overlays

### D031 — Local restricted-regime zones do not create a split

- Decision: border, military, nature-protection, site-specific, route-specific and activity-specific restrictions inside a common admission jurisdiction are modelled as spatial access overlays and do not by themselves create a canonical region.
- Rationale: they change the local access of an already admitted traveller, not admission to a separate territorial destination. The coincidence of an overlay with an administrative district or a federal subject does not change its semantics.
- Rules: R007, R008, R014, R017.
- Counterarguments: some permits cover a candidate territory as a whole and in practice function as destination admission. A general predicate for separating such cases remains Q005.
- Status: tentative; the direction is directly confirmed for Russian border zones, generalisation to all types of restricted-regime zones requires the Q005 check.
- Basis: the user's clarification of 12 September 2026.
- ID history: during integration D031 was assigned instead of the duplicate D017 from upstream; the original D017 on the coverage of closed territories is preserved.
- Note, 2026-10-03: D050 adopts the Q005 convention — a standing permit requirement for presence in a whole top-level or detached unit separates that unit; a permit for part of a unit, a border band or district, a list of places or a closed town stays a marker, as this entry says.

## CR-W core adoption

### D032 — CR-W is accepted as the current production Stage 1 core

- Decision: `S1-core-v1` uses only CR-W — a proven hard territorial TravelDecision discontinuity with G-SCOPE/G-CONTEXT/G-HARD/G-TIME/G-EVIDENCE from the review. One valid class-based witness is sufficient regardless of frequency; there is no frequency threshold.
- Rationale: proven different territorial decisions are incompatible with a single accepted hard decision function. A certificate that has not been found does not prove equality; `hard_compatible` requires positive complete equality of all accepted dimensions on the same S/t.
- Rules: R007–R009, R012, R031, R038, R039, R044.
- Status: accepted. Q001 narrowed/resolved for regime-based mandatory separation; the Stage 1 semantics as a whole are not declared complete. Amended by D050 (2026-10-03): which classes are witnesses, which differences are hard, and which scopes qualify.
- Basis: the user's explicit normative decision of 2026-09-12, after the Q001 Stage 1 rule review.

### D033 — CR-J is defined but not accepted

- Decision: CR-J has the status **well-defined normative candidate; not adopted**. The full definition of J1–J6 in the review/candidate YAML is preserved unabridged for a future experiment/decision. CR-J is not a separator and not a mandatory signature dimension of production `S1-core-v1`.
- Rationale: CR-J can create a mandatory boundary when the current traveller-facing hard functions are equal; institutional responsibility is a normative choice in its own right, not proven by a current travel discontinuity. Additional empirical coverage is not proven by the current 49 cases.
- Rules: R011, R038, R044.
- Status: accepted deferral; adoption of CR-J unresolved in Q001.
- Basis: the user's explicit decision of 2026-09-12. This entry differs from the recommendation in the historical review to accept W OR J.

### D034 — Undefined territorial/legal identity is excluded from production

- Decision: **territorial/legal identity alone is not an accepted Stage 1 hard separator**. Undefined identity is not part of the production or production-candidate hard semantics. P3 is a historical, non-production, model-unresolved profile, not a Stage 2 destination model.
- Rationale: there is no general operational predicate; labels, a registry and politically salient place lists do not replace it. A future explicit legal-status rule requires a separate decision on Q006.
- Rules: R010, R038, R042, R044.
- Status: accepted. The historical P3 sufficient P1/P2 outcomes and identity blockers are preserved as results of the old experiment.
- Basis: the user's explicit decision of 2026-09-12.

### D035 — Claims, disputes, control and category labels are insufficient

- Decision: a disputed flag, a claim, different recognition/controller/military control, dependency, autonomy, overseas and island labels do not on their own create a Stage 1 split. Only their proven actual hard territorial travel consequences can support CR-W.
- Rationale: a fact about status/control does not prove a difference in D; they are kept in their own factual layers and in unresolved Q006/Q007/etc., without a hidden hard dimension.
- Rules: R015, R016, R018, R022–R024, R039, R044.
- Status: accepted.
- Basis: the user's explicit decision of 2026-09-12.

### D036 — Accepted product regressions are not hardcoded rules

- Decision: D004/D005/D006/D007 are not removed and not downgraded. Their status is accepted product regression constraint, distinct from a currently derivable Stage 1 rule. If CR-W does not guarantee a constraint, an explicit open conflict/requirement is kept.
- Rationale: a general rule must not be derived from a desired answer. For Réunion there is a regime mechanism, but a complete witness has not been assembled in the snapshot; a blanket UKOT guarantee does not follow from CR-W; Crimea has no Q001 factual dossier; Western Sahara west / Morocco has no proven CR-W. No special cases, no claimed resolution through Stage 2, and no substituting a dispute overlay for a separate region.
- Rules: R008, R009, R018, R022, R024, R044; the remainder of Q006/Q011 and the relevant data/model gaps.
- Status: accepted distinction; the accepted constraints remain open in the part that is not proven.
- Basis: the user's explicit decision of 2026-09-12.
- Note, 2026-10-03: with the reference registry (D038) D004–D007 are expected to be derived, not hardcoded — D004 and D005 through ISO 3166-1 entries, D006 and D007 through ISO entries and areas that declared perspectives attribute differently ([Stage 1 as a list](../experiments/stage1-list/README.md), a draft without geometry). The British Antarctic Territory is covered by the explicit convention D040. The constraints stay open until a release check (V011) confirms the derivation.

### D037 — Historical profiles and current production are separated

- Decision: P1/P2/P3 keep the historical contract `0.2.0-draft`, profile version `q001-0.2.0` and evaluator serialization `0.2.0`. The new `S1-core-v1` has its own proof input, evaluator version `s1-core-1.0.0` and spec `0.3.0-draft`. The old P1 results are not renamed into production results; the factual dataset and the old result files are not changed.
- Rationale: the historical witness schema does not contain a full CR-W gate audit; carrying it over requires a new versioned certificate. J/identity are not inherited into production completeness.
- Rules: R008, R033, R035, R038, R044.
- Status: accepted implementation consequence of D032–D034.
- Basis: the user's explicit reproducibility requirement of 2026-09-12.

## Decisions of 2026-10-03

Taken one at a time in conversation with the owner; the backlog and its order are in [status.md](status.md). Issues: [#17](https://github.com/uncovering-world/travel-regions-extraction/issues/17), [#19](https://github.com/uncovering-world/travel-regions-extraction/issues/19), [#20](https://github.com/uncovering-world/travel-regions-extraction/issues/20), [#22](https://github.com/uncovering-world/travel-regions-extraction/issues/22). Named places in these entries are examples the owner used, not rules.

### D038 — No region crosses a country boundary under a supported perspective

- Decision: Stage 1 refines a declared reference registry — ISO 3166-1 and the national points of view of Natural Earth. A region never crosses a country boundary under any supported perspective. The rule sits in Stage 1, so Stage 2 cannot cross it either (R041).
- Rationale: the consumer needs every region inside one country under each perspective it supports, so that "regions of a country" can be read from the canon (consumer contract C2, C3; TYR #770, #771). CR-W cannot guarantee that: it separates only where entry rules differ, so a microstate with no entry regime of its own would merge with its neighbour. ISO 3166-1 alone has no cell for Crimea, Kosovo, Northern Cyprus, Somaliland, Abkhazia, South Ossetia or the Sovereign Base Areas; with the national points of view the first world draft derives D004–D007 except the Antarctic case (settled by D040).
- Rules: R045; R009, R016, R039 amended; notes on R010, R018, R019, R022, R023, R028; check V011.
- Counterarguments: the registry is a product declaration, not a legal proof; which disputes become cells depends on a dataset's columns, and Natural Earth's attributes contain opaque codes and at least one error, so names and attributions cannot be taken from it unchecked (Q014). The alternatives were CR-J, which needs a J1–J6 legal proof per pair and does not separate areas where perspectives disagree, and a curated list of names, which R008 and D036 reject. Small perspective-dependent areas are not handled by a size floor or by the substrate (D052) but by kind (D044–D047); where those make an area a special place, its land stays in its holder's region even though a perspective places it elsewhere.
- Status: accepted.
- Basis: owner decision, 2026-10-03; [reference-registry proposal](proposals/reference-registry.md); [world Stage 1 draft](../experiments/stage1-world-draft/README.md); [consumer contract](proposals/consumer-contract.md) (proposal).

### D039 — The canon is pinned to stated editions of its reference lists

- Decision: the canon is pinned to stated editions of ISO 3166-1 and Natural Earth, and moves to a new edition only by the owner's decision at a release, after seeing what the new edition would change.
- Rationale: a new edition can add, remove or reattribute cells; the consumer needs regions that change only for a stated reason (consumer contract C7).
- Rules: R045, R055.
- Counterarguments: the canon can lag behind a change that both lists already show, by up to a release.
- Status: accepted.
- Basis: owner decision, 2026-10-03; [reference-registry proposal](proposals/reference-registry.md), parameter 4; [release stability proposal](proposals/release-stability.md).

### D040 — Antarctica is one Stage 1 cell, divided in Stage 2 by access

- Decision: the Antarctic land in U is one cell in Stage 1. Stage 2 divides it by how and from where travellers reach it, also taking into account how people who work there see it. National claims stay an overlay and create no region, including where a declared perspective of the registry would attribute a sector to a claimant.
- Rationale: overlapping claims cannot become mutually exclusive regions (R004), and the Treaty preserves positions on claims without settling them (E04). How travellers reach the continent is a destination question, which belongs to Stage 2.
- Rules: R026 amended; R045 (qualification 3); Q003, Q011, Q012 annotated. Supersedes D016.
- Counterarguments: the British Antarctic Territory and the Antarctic parts of other claimants are not regions, so the literal "each British overseas territory separately" of D004 does not hold there. This is an explicit, named convention adopted by the owner (Q011), not a derived rule. The Stage 2 criteria are not yet operational.
- Status: accepted.
- Basis: owner decision, 2026-10-03; [reference-registry proposal](proposals/reference-registry.md), parameter 3.

### D041 — Special places are objects inside their parent region

- Decision: places that the rules do not make regions but that matter to travellers — border-line disputes, undelimited stretches, uninhabited islets and claimed rocks, uninhabited zones, small leases — are special places: tickable, shown with the region that holds them, and not counted as regions. The owner expects Track Your Regions to carry them as a category of their own, something like "border curiosities"; this is raised with TYR as an importer need, not changed from here.
- Rationale: a hardcore traveller seeks such places out, but most have no outline that the parties state (D042) and no residents; as regions they would add cells the canon cannot delimit. As objects they stay visible without breaking the partition.
- Rules: R046; R050–R054, R056.
- Counterarguments: a special place adds nothing to region totals, and a consumer without a category for them loses them. Its land may lie in a region that a declared perspective attributes to another country (Q018).
- Status: accepted.
- Basis: owner decision, 2026-10-03.

### D042 — Outlines come from lines the parties state; the substrate is extensible

- Decision: the outline of a special cell is never drawn here. It comes from lines the parties themselves state — claim, ceasefire, treaty or lease lines, coastlines; where there are none, there is no cell, only a special place. The registry and the register say which places are separate and whose they are; they are not the only source of outlines. The substrate must be extensible: where it has no fitting unit, a custom geometry is added as needed, from a cited source of the line the parties state.
- Rationale: a line drawn here would be the project's own judgement of a dispute; a front line moves. The canon must not depend on one substrate, which is weak in places (consumer contract C6; South Ossetia is poorly cut in GADM).
- Rules: R047; notes on R028, R030.
- Counterarguments: some distinct places have no stated line and remain special places only. Stated lines are published unevenly and in different forms. How custom geometries are sourced, pinned and versioned is not designed (Q013).
- Status: accepted.
- Basis: owner decision, 2026-10-03 (the outline principle and the statement on geometry); [Stage 1 as a list](../experiments/stage1-list/README.md).

### D043 — The holder of an area, and the settling rule for contested control

- Decision: (1) An area's holder is the party whose officers can in practice admit a civilian, refuse one and remove one; rules that cannot be enforced there do not count. Holding in fact is enough; there is no separate condition about civil administration. (2) An area taken by force, with a claim by the new holder and within an outline the parties state, is unsettled and stays attributed to its last settled holder. The canon accepts the new holder after three consecutive quiet calendar years, or at once when the side that lost the area stops contesting by an explicit act — an agreement, an accepted ruling, a renunciation of the claim, or ceasing to exist; nothing weaker counts. (3) There is no original or rightful holder: a retaking is a change like any other (D053). (4) The status creates no regions: an unsettled area becomes a region through the registry or CR-W, and at acceptance at the latest. (5) While fighting moves the line, nothing is delimited; the regions touched carry a flag (the owner's proposal). The status and its paths are as in the settling-rule proposal.
- Rationale: on 78 seizures by states and 40 breakaway entities since 1945, raising the wait from two to three years is the last step that removes reversals by force; beyond three, waiting removes only changes later ended by agreement, at a growing cost; the picture at the end of 2024 is the same for one to three years. Who held an area first is often disputed, and some conflicts run for decades with long pauses. An act has a date and a document; "can no longer act" would be a judgement of ours. Holding in fact applies to uninhabited areas too: 16 of the 39 seizures accepted at three years are uninhabited, and a condition about administration for residents could never be met there.
- Rules: R048, R049; notes on R015, R024, R030; Q007, Q008 narrowed.
- Counterarguments: each step in the back-test rests on two to four cases, with year precision and one author's dataset per population; two years is defensible as the literature's convention. Acceptance by time can be read as accepting the result of force; the canon records whose officers a visitor meets, and the other side stays a claimant. The tie from areas to UCDP conflicts is a judgement by name and is the clock's weakest input. What applies when the holder test cannot tell the parties apart is open (Q016).
- Status: accepted.
- Basis: owner decision, 2026-10-03; [settling-rule proposal](proposals/settling-rule.md); [settling-rule back-test](../experiments/settling-rule/README.md); [control-duration experiment](../experiments/control-duration/README.md); [literature note](research/2026-10-03-settling-time-literature.md). The earlier definition of "administers", with civil administration as a fallback, was agreed only in principle; its fallback is in Q016.

### D044 — Disputes about where a border line runs are special places

- Decision: an area whose register kind is `line_position` is not a cell. The land belongs to the region of whoever holds it, and the dispute is a tickable special place on top of the map.
- Rationale: both sides agree that a border exists and disagree only on where it runs; a cell would be a region bounded by the very line in dispute, with no outline the parties share.
- Rules: R050; R046.
- Counterarguments: a declared perspective that shows the strip as another country's is not honoured by the region boundary there (R045, qualification 2; Q018).
- Status: accepted.
- Amended by D104: size, residents, a stated edge and a front are no reasons any more to leave claimed land without a territory.
- Basis: owner decision, 2026-10-03; [register of disputed areas](../data/disputed-areas/README.md).

### D045 — Islets and paper claims: regions only where civilians live

- Decision: an islet group disputed for the sea around it (`islets_for_maritime_zone`) with resident civilians (`inhabited` = `yes`) is a region, outlined by its coastlines; the others are special places, their land going with whoever holds it. An area another state claims on paper only (`paper_claim`) is a region if a supported perspective puts it in another country and it has resident civilians; otherwise it is a special place and its land goes with the holder. Areas with their own ISO 3166-1 entry stay regions regardless; a claim that no supported perspective shows gives only a marker.
- Rationale: where people live under one party while another claims the place, a visitor meets a distinct situation; an uninhabited rock is better kept visible as a special place than as a cell. Residents are a sourced register fact, and coastlines are outlines the parties do not contest.
- Rules: R051; R045, R046, R055.
- Counterarguments: the test turns on one register fact and on which perspectives are declared. A group held in parts by several parties with no line between the parts has no single country in the default view; how that is handled was left to be settled when the rule is recorded and is open (Q016). When the last residents leave, the region follows the exit rule of D049.
- Status: accepted.
- Amended by D104: size, residents, a stated edge and a front are no reasons any more to leave claimed land without a territory.
- Basis: owner decision, 2026-10-03; [Stage 1 as a list](../experiments/stage1-list/README.md).

### D046 — Zones with no single holder

- Decision: an area of kind `own_regime` — a UN buffer or separation zone, a demilitarised zone, a condominium — is a region with no country if civilians live there and the parties state its outline; otherwise it is a special place. Nothing is split between the neighbours.
- Rationale: such a zone is run by neither neighbour as ordinary territory; splitting it along a midline would draw a line the parties never stated (D042).
- Rules: R052; R046, R047.
- Counterarguments: for an uninhabited zone or one without a stated outline, the decision does not say which region holds its land (Q016).
- Status: accepted.
- Basis: owner decision, 2026-10-03.

### D047 — Leased areas and bases belong to the lessor's country

- Decision: for an area of kind `lease_or_base` the country is the lessor's, since the parties agree whose land it is; the area is a region only where entry follows its own rules (examples: Baikonur, Guantanamo Bay), and the lessee is named. A leased road or piece of a port with no population and no entry rule of its own is not a region; it is a special place.
- Rationale: a lease is an agreed arrangement, not a dispute over whose land it is; what a visitor meets is decided by whether entry differs.
- Rules: R053; R046, R056.
- Counterarguments: whether a leased area has its own entry rule is often poorly documented; four leased sites still lack that fact in the list build.
- Status: accepted.
- Amended by D105: leased land is no territory of its own any more; that it belongs to the lessor's country stands.
- Basis: owner decision, 2026-10-03; [Stage 1 as a list](../experiments/stage1-list/README.md).

### D048 — Recently resolved disputes need no rule of their own

- Decision: for an area of kind `resolved_recently` the agreed outcome is taken over at the next release, and the place may stay as a special place.
- Rationale: an agreed settlement is the explicit act of D043 and a fact like any other.
- Rules: R054.
- Counterarguments: when a resolved dispute stays a special place is not stated (Q018).
- Status: accepted.
- Basis: owner decision, 2026-10-03.

### D049 — Yearly releases; when an uncontested boundary enters and leaves

- Decision: one release a year, for the situation at the end of the year; between releases the set of regions does not change, and only errors of ours are corrected. A part of a country becomes a region because of its own entry rule only when the rule is in force at two yearly releases in a row; a stated expiry or "pilot" label is ignored. When the rule is suspended or ends, the region stays, marked as having no special rule at present, and is merged back if the rule has not returned after three years — the same number as the waiting time for contested control. The same holds for any boundary that lost its basis, including an islet group or claimed area whose last residents left.
- Rationale: of 55 territory-specific entry regimes started since 2000, 4 ended within two years outside the 2020 closures; a second cut-off halves the short-lived entries, a third adds nothing. Stated expiries were mostly outlived and early endings were not announced, so a rule's stated duration is a poor guide. Suspended regimes usually came back within two to four years, so a suspension should not remove a boundary at once. The consumer needs regions that hold still (consumer contract C7).
- Rules: R055; notes on R031, R032; Q008, Q010 narrowed.
- Counterarguments: every new regime waits a year; a release can show a region whose rule has lapsed, for up to three years (it is marked). The regime collection under-counts ended regimes. The release-stability proposal's exit after two cut-offs, its de-minimis rule and its correspondence tables were not decided (Q019).
- Status: accepted.
- Basis: owner decision, 2026-10-03; [release stability proposal](proposals/release-stability.md); [regime-lifetimes experiment](../experiments/regime-lifetimes/README.md).

### D050 — CR-W amendments: transit, scope, presence permits, group, border-traffic and operator rules, held areas, fees

- Decision:
  1. A rule for travellers in transit is not a witness; only trips to the place as a destination are compared, and a transit regime's territorial limits are an overlay (proposal A1).
  2. A place with its own entry rule is a region only if it is a whole top-level unit of its country, or a smaller but detached unit — an island or an exclave — that has a rule written for it, not a line in a list. Everything else is an object inside its region, marked (border bands and districts, lists of islands or ports, closed towns, single valleys). This replaces proposal A2.
  3. A standing rule that makes presence in a whole unit conditional on a permit for an ordinary visitor separates that unit, for the same kinds of unit as in item 2; a permit for part of a unit stays a marker (proposal A3; the convention Q005 asks for).
  4. A rule that applies only to organised groups is not a witness; only a rule for an independent visitor separates. Group schemes are markers.
  5. A rule only for residents of a neighbouring area across the border (local border traffic) is not a witness; it is a marker.
  6. A rule under which a place can be reached only through a tour operator is a witness, because it closes the place to an independent visitor.
  7. For an area held by another party, the holder's own entry rule, with an outline the parties state, is the witness; the test of item 2 is not applied.
  8. A mandatory fee or purchase on arrival does not separate; only rules on who may enter and for how long do (visa, permit, separate control, stay limit). Fees are markers. This answers Q004 for entry.
- Rationale: applied to 116 real regimes, CR-W without amendments produced artefacts — transit areas, border bands, lists of sites — next to good cells; the census went from 55 cells to 26 under the first proposal. Transit, group, border-traffic and fee rules describe how a trip is organised or paid for, not who may be in the place. The owner found A2 too coarse: a list of whole border districts would have passed it. Whole-unit permits keep places that every travel list treats as their own; a tour-operator-only rule closes a place to an independent visitor, which a group concession does not.
- Rules: R056; R014, R044 amended; notes on R007, R013, R017, R027; Q002, Q004, Q005, Q009 narrowed.
- Counterarguments: one rule over several top-level units separates each of them, which looks odd as a set of regions (a known rough case, Q015). "Top-level" and "detached" need an operational source (Q015). The line between a tour-operator rule and a group concession must be read from each rule's text. The amendments narrow what a producer may attest under the gates; they do not change the evaluator's input contract.
- Status: accepted.
- Basis: owner decision, 2026-10-03; [CR-W amendments proposal](proposals/crw-amendments.md); [world Stage 1 draft](../experiments/stage1-world-draft/README.md); [Stage 1 as a list](../experiments/stage1-list/README.md).

### D051 — Product profile: no witness, no boundary; "cited" evidence enters a release

- Decision: releases are built with "no witness, no boundary": inside a country a boundary exists only where a rule with a source is recorded, and the rest is marked as assumed, not proved. A witness at the level "cited" (source, passage and dates; may be prepared by the agent) is enough for a release; review by a named person is for conflicting or missing primary sources, or on the owner's request. The strict core stays as the definition of a proved boundary; every boundary in a release states its rule and evidence level.
- Rationale: under the strict core two areas are compatible only after positive proof of equality in all seven hard dimensions for every traveller context; the Q001 experiment reached that in 0 of 147 results. A release cannot wait for that. Two profiles keep "proved" and "assumed for now" apart instead of weakening the core.
- Rules: R057; note on R038.
- Counterarguments: a cited witness prepared by an agent can be wrong; the evidence level is published so the consumer can see it. A place whose rule is widely reported but has no cited source (the proposal's example: a permit described only by travel agencies) gets no boundary until a source is found. Treating evidence below "cited" as insufficient follows the proposal's text; the owner's statement names only "cited" as sufficient.
- Status: accepted.
- Basis: owner decision, 2026-10-03; [product profile proposal](proposals/product-profile.md).

### D052 — Rejected: tying small disputed areas to the substrate, or a bare area threshold

- Decision: two ways of deciding which small perspective-dependent areas become cells are rejected: (a) an area that no substrate unit can represent is attached to the administering cell and marked; (b) an area below a fixed size (the first world draft used 100 km²) is not a cell.
- Rationale: the substrate is not an authority — whether a boundary dataset happens to have a unit says nothing about the place. A size threshold cuts arbitrarily: in the first draft it removed Akrotiri (78 km²) and kept Dhekelia (102 km²). Both are replaced by the treatment by kind (D044–D047).
- Rules: none; R045 qualification 2 and R050–R053 apply instead.
- Counterarguments: both options are simple and need no register facts; the kind-based treatment depends on the register's `kind` and `inhabited` facts, which still have gaps.
- Status: rejected.
- Basis: owner decision, 2026-10-03; [reference-registry proposal](proposals/reference-registry.md), parameter 2; [world Stage 1 draft](../experiments/stage1-world-draft/README.md).

### D053 — Rejected: taking a retaking by the "original holder" over at once

- Decision: an earlier draft of the settling rule took a retaking by an area's original holder over at once. Rejected.
- Rationale: who held an area first is often disputed, and some conflicts run for decades with long pauses. Where no waiting is needed, the reason is that the other side stopped trying — the dispute over Nagorno-Karabakh ended with the dissolution of Artsakh — not that the first holder came back. Under the adopted rule a retaking is a seizure like any other (Thule Island: accepted as held by Argentina in 1979, retaken by British troops in 1982, accepted as held by the United Kingdom in 1985).
- Rules: R049 (no original holder).
- Counterarguments: a state that recovers its own territory waits as long as a conqueror unless the other side stops contesting by an act.
- Status: rejected.
- Basis: owner decision, 2026-10-03; [settling-rule proposal](proposals/settling-rule.md).

### D054 — Unclaimed land and boundaries that are not agreed

- Decision: land that no state claims (register kind `unclaimed`) is a region of its own attributed to no country; its outline is what the neighbours' own claim lines leave out. An area where a boundary must exist but no line is agreed (`no_agreed_boundary`) is not a region: its land goes with its holder (R048) and the place is a special place (R046).
- Rationale: unclaimed land is a distinct place nobody administers, and its extent follows from lines the parties state, so no outline is drawn here (R047). Where a boundary is merely undefined, the area will be somebody's once a line exists, and the parties state no outline for it.
- Rules: R058.
- Counterarguments: the outline of unclaimed land depends on two claim lines that can change; an undelimited stretch held by nobody in practice falls to the fallback of R048.
- Status: accepted.
- Basis: owner decision, 2026-10-03 (agreed in principle, confirmed once D042 and D043 were adopted); [status](status.md); [register kinds](../data/disputed-areas/UPDATING.md).

### D055 — Holder when access control cannot tell the parties apart

- Decision: where the test of R048 (whose officers can admit, refuse and remove a civilian) cannot tell the parties apart, the holder is the party that provides civil administration to the residents; if there is none, the area has no holder.
- Rationale: completes the definition of "administers" agreed in principle together with the access-control test, once its stability guards (R049) were settled.
- Rules: R048 (amended).
- Counterarguments: civil administration can be split as well (a condominium); then the area has no holder and R052 applies if it qualifies.
- Status: accepted.
- Basis: owner decision, 2026-10-03 (agreed in principle, confirmed after R049 was adopted).

### D056 — Outline sources: every available dataset, the canon being part of Track Your Regions

- Decision: outlines of regions may come from any of Natural Earth, GADM, OpenStreetMap, and custom geometries digitised from cited documents. The canon is part of the Track Your Regions project, which already uses GADM; the licences of these datasets are taken as they apply to that project.
- Rationale: the [outline-source survey](../experiments/outline-sources/README.md) found that Natural Earth covers every ISO entry and registry cell but few small places; OpenStreetMap covers almost everything; ten regions (mostly leases and zones) have no outline in any of them. Using all sources keeps custom work to those few.
- Rules: R047 (amended).
- Counterarguments: GADM's licence allows non-commercial use and forbids redistribution without permission; OpenStreetMap's (ODbL) requires derived data to be distributed under the same licence. Geometry from them follows those terms wherever it is published.
- Status: accepted.
- Basis: owner decision, 2026-10-04; [outline-source survey](../experiments/outline-sources/README.md); Q013.

### D057 — A leased area or base is a region when its holder is not the lessor

- Decision: a leased area or base (register kind `lease_or_base`) is a region when its holder (R048) — the party whose officers in practice admit, refuse and remove a civilian — is a state other than the lessor. Otherwise it stays in the lessor's region as a special place. The region is attributed to the lessor's country and names its holder.
- Rationale: R053 asked for "entry rules of its own" and the list build read that as a recorded entry rule with a source, so a base whose entry another state controls (Guantanamo Bay) fell to a special place for want of a document. The holder test already defines who decides entry and applies to every lease alike; a property lease where the lessor's officers still decide entry (the Czech lots in the Port of Hamburg, as expected) stays a special place.
- Rules: R053 (amended).
- Counterarguments: uninhabited military sites held by another state become regions too (expected for the Russian ranges in Kazakhstan); the holder of each lease has to be sourced.
- Status: accepted.
- Superseded by D105: leased land is no territory of its own.
- Basis: owner decision, 2026-10-04; [Stage 1 as a list](../experiments/stage1-list/README.md).

### D058 — A leased area held by the lessee is a region only if civilians live there

- Decision: amends D057. A leased area or base is a region when its holder (R048) is a state other than the lessor **and** civilians live there (register fact `inhabited` = yes). Otherwise it is a special place in the lessor's region.
- Rationale: under D057 alone a road section and a guarded tomb held by another state became regions; the owner wanted small sites like these to be curiosities. Size thresholds were rejected earlier (D052), and "a destination in its own right" could not be checked from a source without excluding Guantanamo Bay, which has no travel-guide article. The residents test is the one already used for islets, paper claims and zones with no single holder (R051, R052).
- Rules: R053 (amended).
- Counterarguments: an uninhabited site that travellers do visit in its own right is a curiosity, not a region; the result depends on the register's `inhabited` facts, which are missing for many small sites (missing means special place).
- Status: accepted.
- Superseded by D105: leased land is no territory of its own.
- Basis: owner decision, 2026-10-04; [Stage 1 as a list](../experiments/stage1-list/README.md).

### D059 — Custom geometries: Natural Earth first, more detailed sources place by place

- Decision: where the substrate cannot represent a place as the canon needs (no unit, land given to another country than its holder, no polygon at all), the canon's own geometry is the polygon of Natural Earth v5.1.2's disputed-areas layer, the edition the registry uses. OpenStreetMap or a Commons map is used where Natural Earth has nothing, and an outline is digitised from a cited document where no source has one. A more detailed source replaces Natural Earth for a place one at a time, after a check that it follows the line the parties state, and at a release.
- Rationale: the [custom-geometry survey](../experiments/custom-geometry-sources/README.md) found a Natural Earth polygon for 41 of 47 such places; Natural Earth is pinned, public domain and consistent with the registry. Its 1:10 million scale matters only where travellers come close to a small place's edge.
- Rules: R047 (amended).
- Counterarguments: near the edge of a small place a visit point can fall on the wrong side until a detailed source replaces Natural Earth there.
- Status: accepted.
- Basis: owner decision, 2026-10-04; [custom-geometry survey](../experiments/custom-geometry-sources/README.md); [GADM binding](../experiments/gadm-binding/README.md); Q013.

### D060 — Release format: TYR's import tree plus sidecar files

- Decision: a release is TYR's existing world-view import tree (country, then region; names, Wikidata ids) with sidecar files beside it: a table of regions, a membership table from regions to substrate units, the canon's own geometries, and a manifest with versions and input hashes, as in the [output-format proposal](proposals/output-format.md). What TYR's importer lacks (binding by unit identifiers, own geometry, a stable region identifier, the country of a region) is written up as proposals for TYR issues; they are raised in the TYR repository, not from here.
- Rationale: the tree loads in TYR today; the sidecars keep everything the canon knows, so nothing depends on name matching once the importer can read them.
- Rules: R059.
- Counterarguments: until TYR reads the sidecars, an import binds by names and needs manual review.
- Status: accepted.
- Basis: owner decision, 2026-10-04; [output-format proposal](proposals/output-format.md); consumer contract C5.

### D061 — The overlap of the parties' official national outlines is a stated outline

- Decision: where two states each publish their national outline and both include an area, the overlap of those outlines is the area's outline under R047 (it lies between the lines the parties themselves state). Applied first to the Koalou zone (Benin–Burkina Faso), from the HDX COD-AB national datasets. Rukwanzi–Semliki and the Dniester Security Zone stay special places until a usable line is found (the Security Zone's coordinates are in a protocol that is not public).
- Rationale: no source has an outline drawn for the zone itself; the overlap of the two official datasets is close to the reported 68 km² and uses only lines the parties' mapping agencies publish.
- Rules: R047 (application).
- Counterarguments: national datasets are drawn for other purposes and their overlap also produces slivers along a border; only the part that contains the place is taken.
- Status: accepted.
- Basis: owner decision, 2026-10-04; [custom geometries](../data/custom-geometries/README.md).

### D062 — Outline sources ranked by whose line they draw; clipped to the substrate

- Decision: amends D059. A place's own geometry is taken, in this order, from (1) a line one of the parties publishes itself (an official national boundary dataset, a map annexed to a treaty or ceasefire agreement); (2) a line the parties agreed, drawn precisely by a neutral publisher (for example the US Department of State's World Polygons for an armistice line or a lease boundary); (3) OpenStreetMap; (4) Natural Earth. Each place records its source and whose line it is. Every own geometry is clipped to the substrate units of the regions it is meant to take land from, so its outer edge against a neighbouring country is the substrate's line.
- Rationale: a [comparison of higher-resolution sources](../experiments/release-draft/README.md) found Natural Earth's polygons off by 18–74% for several places (the Korean DMZ is drawn about 2.5 times too wide; the Cyprus buffer zone and Kalapani are displaced), and a check against GADM found slivers taken from neighbouring countries (Somaliland 747 km² from Ethiopia). The owner objected to taking a third party's view as the default ("why the State Department if its maps of places like South Ossetia are wrong?"); the order therefore puts the parties' own lines first, and a neutral publisher only where the line is agreed.
- Rules: R047 (amended).
- Counterarguments: national datasets show each party's claim, and where two parties publish different lines the choice between them follows the canon's attribution, not the source order alone.
- Status: accepted.
- Basis: owner decision, 2026-10-04.

### D063 — Line disputes take the residents test like paper claims

- Decision: amends D044. A dispute about where a border line runs is a region of its own when a supported point of view (R045) puts the area between the lines in another country and civilians live there; it is attributed to its holder and carries the other country under that point of view. Otherwise it stays a special place and its land goes with its holder.
- Rationale: the canon exists so that a user can choose a side; Kalapani (415 km² between Nepal's 2020 line and the line India holds, with the villages Gunji, Kuti and Nabi) would otherwise count for India under every point of view, although Nepal's puts it in Nepal. The same test already applies to paper claims and islets (D045).
- Rules: R050 (amended).
- Counterarguments: uninhabited strips such as glaciers stay special places, so a user choosing such a party's point of view does not see them as that party's.
- Status: accepted.
- Amended by D104: size, residents, a stated edge and a front are no reasons any more to leave claimed land without a territory.
- Basis: owner decision, 2026-10-04.

### D064 — Every party to a dispute has its own point of view

- Decision: the supported points of view (R045) are Natural Earth's 31 national ones plus, for every party to a dispute in the register that has none there, that party's own view, built from its sourced claim: under it, the area it claims is its own. A region is separated wherever any supported point of view, including these, puts it in another country (subject to the residents test, D045, D063).
- Rationale: the canon lets a user choose a side; with Natural Earth's 31 views alone, many parties to disputes (Georgia, Serbia, Moldova, Sudan, Cyprus, Somalia, Venezuela, Benin…) have no view, so for example no point of view puts the Halayib Triangle in Sudan.
- Rules: R045 (amended).
- Counterarguments: a party's view built from the register states only its claims in the register's disputes, not its whole map; which entities count as parties (states only, or also de facto authorities) and how a claim's outline is sourced are open (Q014).
- Status: accepted.
- Basis: owner decision, 2026-10-04 ("Нужны свои").

### D065 — Natural Earth's points of view are a lead; a country's view is built from its sourced claims

- Decision: a country's point of view (R045) is built from that country's sourced claims — a law, its constitution, an official map or a government statement. Natural Earth's national points of view show where to look: each place where a Natural Earth view differs from the others is checked against the country's claims, and a difference that no sourced claim of that country supports cuts no boundary. Countries that have a Natural Earth view and parties that have none (D064) are treated alike.
- Rationale: Natural Earth's choices are not documented well enough to stand as a basis. Research of 2026-10-04 found that Portugal's view shows Olivenza as Portuguese through a commit titled only "fix PORT-SPAIN dispute", with no cited source; that the east edge of its Siachen polygon has no stated source; and that no criteria are published for which countries get a view. As a result two paper claims of the same kind were treated differently only because one claimant has a Natural Earth view (Olivenza a region, Ivangorod and Pechory district a note). The canon lets a user choose a side, so a side must be a party's own claim, not an editor's rendering of it.
- Rules: R045 (amended); D038 (its "national points of view of Natural Earth" read as points of view built under this decision); D064 (extended to every country).
- Counterarguments: every difference now needs a source, which is more work than reading a dataset's columns; some claims are ambiguous (a constitution that keeps a claim while an unratified treaty renounces it); a claim's outline still needs a stated line (R047). What counts as a sourced claim and how the draft treats differences not yet checked are open (Q020). The alternatives were keeping Natural Earth's 31 views as a direct basis (simpler, but an editor's choice becomes a boundary) and building views from claims only after first measuring how many differences can be sourced.
- Status: accepted.
- Basis: owner decision, 2026-10-04 ("Возможно не надо ссылаться на НатЁрс как на надёжный источник, а понимать почему они так сделали"; option "Natural Earth as a lead; cut by the claim").

### D066 — Land a party holds without a published line is divided by the best available line of control

- Decision: where the holder of land is known (R048) but no party publishes the line up to which it holds, the land is divided between the holders by the best available line of actual control, taken from sources in the order of D062 — a line a party publishes, a neutral publisher's line, OpenStreetMap, Natural Earth — with the source recorded. The line only decides which region the land goes to. It must have held since a ceasefire; a front that still moves does not qualify (R049). No polygon is drawn by the project for the purpose.
- Rationale: at Siachen the 1949 ceasefire line ends at NJ9842 and no party publishes the line up to which India holds the glacier (the Actual Ground Position Line along the Saltoro Ridge); the substrate gives the glacier to Gilgit-Baltistan along a line from NJ9842 to the Karakoram Pass that US charts introduced about 1967, against the register's facts on the holder. Research of 2026-10-04 found that OpenStreetMap draws such lines "according to situation on the ground" and is the only open dataset with a detailed Actual Ground Position Line; Natural Earth has a three-vertex line marked "please verify"; the State Department and the UN draw none. A clipping polygon drawn by the agent to fix the case had no rule behind its corners.
- Rules: R047 (amended); R050 (note).
- Counterarguments: R047 said a front line is never an outline; a line of control is a position of troops, not a line the parties state, and the best available one may be imprecise or of doubtful provenance (OpenStreetMap's Actual Ground Position Line was traced from a National Geographic map in 2015, unverified). The alternatives were using only published lines, which leaves the land with the substrate's choice against the facts on the holder, and making the wedge between the parties' readings a region of its own, which departs from the residents test (D045).
- Status: accepted.
- Basis: owner decision, 2026-10-04 (option "the best available line"); the Siachen case and the research on providers in this session.

### D067 — A claim may rest on a reliable secondary source, marked as such

- Decision: for a country's point of view (D065), a claim may rest on a reliable secondary source that reports it, with the quoted passage (an encyclopaedia, the press, research), as entry rules may under the product profile (D051). The evidence level of each claim is recorded and shown with the region it creates; the claimant's own document (a law, its constitution, an official map, a government statement) is sought over time and replaces the secondary source when found.
- Rationale: the register's claims are mostly reported by secondary sources; requiring the claimant's own document first would leave most claims out of the first release, while the evidence level stays visible to the consumer and to review.
- Rules: R045 (amended); Q020 (narrowed).
- Counterarguments: a secondary source may misreport or overstate a claim, or report one the claimant no longer presses; the alternatives were the claimant's own document only, and secondary sources for drafts with the claimant's document required for a release.
- Status: accepted.
- Basis: owner decision, 2026-10-04 (option "a secondary source is acceptable, marked").

### D068 — A claim holds until the claimant renounces it by an act in force

- Decision: a claim counts for the claimant's point of view (D065) until the claimant renounces it by an explicit act in force — a treaty in force, a ruling it accepts, an amendment of its constitution or law. A claim the sources call dormant or formal still counts; a treaty that renounces it but is not in force does not end it.
- Rationale: the same test ends a contest under the settling rule (D043: only an explicit act counts); activity is hard to measure and would need dates of the latest statements for every claim; the evidence level of each claim stays visible (D067).
- Rules: R045 (amended); Q020 (narrowed).
- Counterarguments: dormant claims create regions few travellers would expect (a claim pressed by no one for decades); the alternatives were claims repeated officially within a stated number of years, and claims written in the claimant's law or shown on its official map only.
- Status: accepted.
- Basis: owner decision, 2026-10-04 (option "until renounced by an explicit act").

### D069 — De facto states that are regions have points of view

- Decision: a party that the canon already treats as a country — a region attributed to itself because its control is accepted under the settling rule (R049) — has a point of view like a country with an ISO 3166-1 entry: its sourced claims to land it does not hold cut boundaries (D065, D067, D068).
- Rationale: the canon lets a user choose a side, and in disputes such as South Ossetia's claim in Kazbegi Municipality, Transnistria's claim to Moldovan-held villages of the left bank or Somaliland's claim to Sool and Sanaag one side is such a party.
- Rules: R045 (amended); Q020 (narrowed).
- Counterarguments: it gives entities that most states do not recognise the same weight as states in drawing boundaries; the alternative was views for ISO 3166-1 countries only, with the claims of other parties kept as notes.
- Status: accepted.
- Basis: owner decision, 2026-10-04 (option "yes, if it is already a region").

### D070 — A paper claim makes a region only while the claimant presses it

- Decision: an area of kind `paper_claim` with resident civilians is a region only if the claimant has pressed the claim by an official step within the last N years — a law, an official map, a case before a court, a protest or letter to an international body, a statement of its government. A claim not pressed in that time is a special place (a curiosity) and its land stays with the holder; the claimant's point of view still shows the claim (D068 is unchanged: the claim counts until renounced). N is open (Q021).
- Rationale: the owner judged that Olivenza, which Portugal claims but does not press, is a curiosity for a traveller rather than a region; the test separates such claims from those pressed today without a rule tied to a name, a size or a population (D052).
- Rules: R051 (amended); Q021 (new).
- Counterarguments: every paper claim needs the date of the claimant's latest official step, and what counts as such a step is a judgement; a claim may be pressed again, so its area can move between region and special place across releases (R055 applies). The alternatives were making every paper claim a special place (Essequibo, Halayib, Junagadh and Abu Musa too), and a curiosity where the claimant cooperates with the holder on the ground.
- Status: accepted.
- Basis: owner decision, 2026-10-05 ("Оливенса - курьёз должна быть"; option "not pressed").

### D071 — A claim is pressed when the claimant took official steps in at least two distinct years of the last ten

- Decision: for D070, a paper claim is pressed at a release if the claimant took official steps (the kinds D070 lists) in at least two distinct calendar years of the ten years up to the release. This replaces D070's "a step within the last N years". A step does not count if the claimant's government disowned it (a remark it called personal or a party statement) or if it does not name the area. Closes Q021.
- Rationale: the [claim-activity experiment](../experiments/claim-activity/README.md) collected 680 official steps for the 36 paper claims with residents. A single step within N years keeps Olivenza pressed for every N, through one answer of a ministry in 2024; steps in two distinct years of ten keep every claim raised most years pressed (Essequibo, Kashmir, the Kurils, Halayib, Ceuta and Melilla, Junagadh) and make the dormant ones special places (Olivenza, Heglig, Ilemi, Noktundo, the two Libyan claims), and the result did not change when the borderline claims were searched again; three years of ten split Ceuta from Melilla, the same Moroccan claim.
- Rules: R051 (amended); Q021 (closed).
- Counterarguments: the count depends on how thoroughly the steps were searched, and the steps rest partly on secondary sources (D067); judging whether a step was disowned or names the area is a reading of sources. The alternatives were a single step within 10 years and steps in three distinct years of ten.
- Status: accepted.
- Basis: owner decision, 2026-10-05 (option "two years of ten"); [claim-activity experiment](../experiments/claim-activity/README.md).

### D072 — The substrate's misdrawn copy of a detached part goes with the outline's source

- Decision: where an own geometry outlines a detached part of a country (an exclave or an islet) that the substrate draws elsewhere or differently, what is left of the substrate's copy outside the outline goes to the region that the outline's source puts there — under three conditions: (1) it is the rest of a detached part of the donor that the outline overlaps, never the donor's main land; (2) no area of the register and no recorded claim covers that land; (3) the outline's own source assigns that land to the receiving country. Otherwise the remnant stays and is reported.
- Rationale: maps can differ on the same place because of detail, error, date or a real disagreement; only the last is the canon's business, and the register's claims and the settling rule handle it. The conditions rule a real disagreement out and follow the higher-ranked source (D062) over the whole neighbourhood of the place instead of moving land by a rule of the project. The case was GADM's copies of the Artsvashen, Yukhari Askipara and Barkhudarli exclaves, which overlap the State Department's outlines only in part and leave detached fragments (13.4, 7.1 and 5.9 km²); OpenStreetMap agrees with the State Department on Artsvashen (37.4 of 38 km²).
- Rules: R047 (amended).
- Counterarguments: the consumer must repeat the operation; the remnant is defined by the substrate's parts, so another substrate needs the check again. The alternatives were distance and size thresholds (rejected as hand-picked), and requiring a third source that agrees with the outline (which no open source gives for the Gazakh exclaves).
- Status: accepted.
- Basis: owner decision, 2026-10-05 ("Правило имеет право на жизнь но только если различается детализация карт"; then the option with the conditions above).

### D073 — What an own geometry cuts off from a donor goes where the outline's source puts it, else to the neighbour with the longest shared border

- Decision: where an own geometry cuts a piece of a donor off from the donor's main land, or leaves a rim of the same island with the donor, because the outline and the substrate draw the same coast or border differently, the piece goes to the region the outline's source puts there; if that source does not cover the place (it shows sea, or another country it does not draw), the piece goes to the neighbouring region with which it shares the longest border. This holds only where no other register area or recorded claim covers the piece; otherwise the piece stays and is reported. It extends D072, which keeps its narrower conditions for the substrate's copy of a detached part.
- Rationale: the map review of 2026-10-05 found 546 such pieces (about 220 km²): GADM's rims around the southern Kuril Islands and the Socotra archipelago left with Russia and Yemen, strips of Cyprus between the buffer zone and Northern Cyprus, strips at South Ossetia, the Lawa headwaters, the Hala'ib triangle, the Golan and Transnistria, a piece of North Korea south of the DMZ. They come from two drawings of one coast or line, not from a disagreement about whose the land is; left alone they count a visit to a strip of coast for the wrong country, and the consumer would otherwise repair them by a rule of its own. Where the outline's source says something, it outranks the substrate (D062); where it says nothing, the longest shared border is the neighbour the strip belongs with.
- Rules: R047 (amended).
- Counterarguments: a piece the outline's own source deliberately leaves out (a hole in a lease) must not move — such a source covers the place and keeps it with the donor; the longest shared border is a geometric fallback, not a fact, and another substrate may give other pieces. The alternatives were moving only whole islands, with land strips fixed one by one, and fixing every place by hand.
- Status: accepted.
- Basis: owner decision, 2026-10-05 (the option "По источнику, иначе соседу", after the geometry review of the release draft; first "Всё сейчас" — fix it before the first release rather than leave it to Track Your Regions).
- Note, 2026-11-19 (owner OK in the conversation): the first full render under this rule also moved land, not strips — the Republic-held part of Famagusta district (Ayia Napa, Paralimni; 203 km²), joined to the rest of Cyprus only through Dhekelia, went to the Sovereign Base Areas, and Kodinar to Junagadh. Operationally a cut-off part therefore moves only if it is a strip: no point of it lies more than 2 km from its edge (the radius of its largest inscribed circle). Wider parts stay with the donor and are listed as kept. On the release draft the moved parts reach about 1.5 km and the kept ones start at 3.4 km.

### D074 — Hand-fixing a small piece of geometry only where a traveller does something there

- Decision: a small piece of geometry (a strip or rim where two sources draw one coast or line differently, a detached fragment, a difference between two drawings of a line) gets hand-fixed precision work only if (1) people live on it or it holds a settlement; (2) a road, a border crossing, a bridge end, a landing or a sight lies on it; (3) at least one real catalogue point of Track Your Regions lies within 1 km of it; or (4) it is land the substrate does not draw at all, which is always added. A piece that meets none of these and is smaller than 1 km² keeps what the automatic rule gives it (D073, or the rule for its kind), with no hand fix. In every case no gap is left — every piece belongs to some region — and nothing is dropped silently: such a piece is listed with its area in the check report (R029).
- Rationale: the consumer counts regions, not area: a region counts as visited when a traveller's place or tick lands in it, so a piece matters only if something a traveller does lands on it. On TYR's real-geometry run (23,948 catalogue points on GADM 4.1, 2026-11-19) the losses came from gaps and from land the substrate lacks — 538 points on no unit, mostly on coasts and straits, 14 on islands GADM does not draw — not from slivers given to the wrong neighbour. Below about 1 km² with nothing on it, nobody notices which neighbour holds a piece.
- Rules: R060.
- Counterarguments: this is not the size threshold D052 rejected. It does not decide which places become regions, only how much hand work a piece of an outline gets. The test leans on one consumer's catalogue, which grows: a piece left rough can gain a point later and must then be fixed. The 1 km² and 1 km values are judgement, not measured optima.
- Status: accepted.
- Basis: owner decision, 2026-11-19, on TYR's rule of thumb (cross-session answer of track-your-regions-88, 2026-11-19), with the wording put to the owner in the conversation.

### D075 — Every region carries an access mark: ordinary, expedition or closed

- Decision: barely reachable territories stay regions. Every region of a release carries one access mark, written explicitly: **ordinary**, **expedition** or **closed**. A region is an expedition region when it has no permanent civilian population (rotating staff of stations, bases or missions are not residents) and an ordinary visitor has no regular way in: no scheduled flight, ferry or supply ship with bookable passage, and no open road or path. Publicly sold expedition cruises, fly-cruises and organised expedition tours are expeditions, not regular access. A region is closed when civilians are barred from entering and no permit opens it; travel advice alone does not make a place closed. The mark changes no boundary and no count by itself: a consumer may leave expedition or closed regions out of totals.
- Rationale: Track Your Regions asked whether Clipperton should count in France's total. For a hardcore traveller a hard place is a goal, not something to hide, but an ordinary traveller should be able to see how many of a country's regions are reachable. The definition was tested on 20 regions picked by a generic test ([experiment](../experiments/expedition-regions/README.md)): it marks Antarctica, Bouvet, Heard and McDonald, the French Southern Territories, the US Minor Outlying Islands, South Georgia, Macquarie, Clipperton and Jan Mayen as expedition regions; inhabited places, places with scheduled transport and places one can walk or drive into (the Gazakh exclaves on the Ijevan–Berd highway, La Güera) stay ordinary.
- Rules: R061; Q022.
- Counterarguments: the mark rests on access facts that change (a new supply ship, a refuge reopened, an epidemic closing a station), so it must be re-read for each yearly release. Closure is hard to evidence because closure orders are often not public (Q022). Four tested places stay undecided for want of sources.
- Status: accepted.
- Basis: owner decisions in the conversation of 2026-11-19: keep such places as regions with a separate mark; expedition cruises are expeditions; "closed" is separate from "expedition"; a place one can enter on land is ordinary; how to evidence closure stays open.

### D076 — Every region carries a common name beside its formal one

- Decision: a release gives each region the name a traveller reads (`common_name`) beside its formal name (`name`). A region with an ISO 3166-1 code takes Unicode CLDR's plain English name for the code; a region without a code takes the title of the English Wikipedia article on that place where its register name is a description rather than a name, and otherwise keeps its register name.
- Rationale: TYR request 23. ISO's formal short names can carry a claim ("Taiwan, Province of China") and read as legal titles ("Bolivia, Plurinational State of"). CLDR is the open, versioned list of territory names that operating systems and programming languages use; it covers all 248 coded regions of the draft. It does not cover areas and rule regions, whose register names are mostly ordinary names already.
- Rules: R062 (amended by D077).
- Counterarguments: CLDR's plain names keep a few qualifiers of their own ("Congo - Kinshasa", "Hong Kong SAR China"); Wikipedia titles change. Both inputs are pinned by version or read date.
- Status: accepted.
- Basis: owner decision in the conversation of 2026-11-21 ("надо какие-то обычные названия очевидно", provided the sources cover every region; agreed to CLDR for coded regions and Wikipedia titles for descriptive names).

### D077 — A CLDR name with a qualifier gives way to CLDR's short form, else its variant

- Decision: where CLDR's plain English name for a code carries a qualifier — "SAR" or a " - " suffix — the common name is CLDR's `-alt-short` form, else its `-alt-variant` form. Every other code keeps the plain name.
- Rationale: the plain names "Hong Kong SAR China", "Macao SAR China", "Congo - Kinshasa" and "Congo - Brazzaville" are not what a traveller reads. Taking the short or variant form everywhere is wrong the other way: CLDR 48 gives "US", "UK", "Swaziland", "Turkey" and "Falkland Islands (Islas Malvinas)" there. In CLDR 48 the rule changes four names: Hong Kong, Macao, Congo (DRC), Congo (Republic).
- Rules: R062 (amended).
- Counterarguments: a parenthesised second name ("Myanmar (Burma)") is not covered; it stays as CLDR has it. A later CLDR version may add qualifiers of another shape.
- Status: accepted.
- Basis: owner decision in the conversation of 2026-11-22 ("пусть будет так, если оно покрывает нормально все").

### D078 — Ground two substrate units of different regions both draw goes to the one with the longest shared border, and the release says so

- Decision: where two units of one substrate edition (e.g. GADM 4.1's BEN.2.5_1 and TGO.5.2_2) both draw the same ground and the release gives them to different regions, the strip goes to the region with which it shares the longer border — D073's fallback — and the release states the holder of every such strip. A consumer never resolves one itself.
- Rationale: TYR request 33 (round 12, CAN-OVL; corrected in round 13). Left unresolved, the strip lies in two regions at once and breaks V001; held by neither, it leaves a gap, which D074 and V001 also forbid. On the draft's binding GADM 4.1 draws 128 such strips over the cut's floor, about 24 m² in all, along 14 borders. The rule is the one D073 already uses for strips an own geometry cuts off, so both projects resolve every strip by one rule.
- Rules: R063 (amended by D079).
- Counterarguments: the longest shared border is a geometric fallback, not a fact about whose the ground is; it may differ between substrate editions. Picking a side by unit order or id was rejected as arbitrary. A place whose pin falls on such a strip is still a matter for the consumer's own check of the side.
- Status: accepted.
- Basis: owner decision in the conversation of 2026-11-22 ("да, принимаем"), on TYR's corrected proposal for request 33.

### D079 — The substrate is cleaned as a coverage before use; the release states the recipe, not a list of strips

- Decision: before the units of a substrate edition are used, they are cleaned as one polygonal coverage: nearby vertices and edges are snapped together within 1e-7° (about 1 cm), and any overlap that survives goes to the unit with the longest common border (D078). The release states the recipe instead of listing strips; it lists only the overlaps wider than the snapping distance, with their holder. Amends D078.
- Rationale: computing D078's list on GADM 4.1 at full precision found 2,353 strips between regions, 25 m² in all, every one under 0.1 mm wide: one line drawn twice. Both long sides of such a lens are equal to the micrometre, so the longest border is decided by float noise (2,256 exact ties). Coverage cleaning is the standard practice for this: PostGIS 3.6+ `ST_CoverageClean` and shapely 2.2's `coverage_clean` (both GEOS ≥ 3.14) snap first and then merge overlaps by the longest common border by default. With snapping 1e-7° the lenses collapse (checked on BEN/NGA and BEN/TGO). GADM's licence forbids shipping cleaned geometry, so the consumer applies the recipe; TYR's loader runs PostGIS 3.7 with GEOS 3.15 and has the function.
- Rules: R063 (amended; amended again by D082).
- Operational details (TYR's points of 2026-11-22, with the owner's OK): the release names the GEOS version it used, and checks between producer and consumer compare within the snapping distance, never by exact equality; `gapMaximumWidth` is 0, so cleaning never fills a gap (gaps stay with the land rule, D074 (4)); one cleaning runs over every unit of the edition at its finest level (a partition by country would miss the lenses between countries), before own geometries and the land rule are applied; what a unit holds stays attribute-based.
- Counterarguments: snapping moves vertices by up to a centimetre, far below GADM's own accuracy; two GEOS versions may place vertices slightly differently at that scale. A world-wide cleaning is costly; its cost is still to be measured.
- Status: accepted.
- Basis: owner decision in the conversation of 2026-11-22 ("Да, надо пробовать"), after the D078 computation and TYR's review of the recipe.

### D080 — A second name in brackets at the end of a CLDR name is a qualifier too

- Decision: D077's qualifiers also include a second name in brackets at the end of CLDR's plain name ("Myanmar (Burma)"); such a name gives way to CLDR's `-alt-short` form, else its `-alt-variant` form. Brackets inside a name ("Cocos (Keeling) Islands") are part of the name and stay.
- Rationale: D077 named this case as not covered. In CLDR 48 the predicate changes one name, Myanmar (Burma) → Myanmar.
- Rules: R062 (amended).
- Counterarguments: a bracketed suffix could some day carry the main name rather than an alias; CLDR is pinned by version, so a new case shows up as a diff on upgrade.
- Status: accepted.
- Basis: owner decision in the conversation of 2026-11-22 ("Как хочешь, как правильно и как реально это сделать формально"), on the question whether to shorten "Myanmar (Burma)".

### D081 — Land the substrate does not draw goes to the region it borders longest, else to its land source's country

- Decision: land that the pinned land source draws (World Polygons 11.4, the source of `geometry/land/`) and that no substrate unit and no own geometry covers goes, piece by piece, to the region with which it shares the longest border. A piece that borders no region (an island) goes to the region that the land source's country code for it maps to. A piece that cannot be matched to a region this way is listed in the release for a decision by hand. This is the general form of D074 (4): such land is always added, by this rule instead of one own geometry at a time.
- Rationale: the [missing-land experiment](../experiments/missing-land/README.md) (2026-11-23) found 88,219 pieces of land, 11,903 km² in all, that World Polygons draws and GADM 4.1 does not: 1,187 of them over 1 km², 160 within 1 km of a catalogue point. Much of it is coastline the two sources draw differently (harbours and reclaimed land in Venice, Helsinki, Trieste), the rest islands (Fatu Hiva, Chichijima). Added by hand one at a time, most of it would stay in no region and a traveller's pin there would count nowhere, which D074 and V001 forbid. The longest border is the fallback D073 and D078 already use.
- Rules: R064 (amended by D083).
- Counterarguments: the longest border is geometry, not a fact about whose the land is; for a coastal strip it is almost always right, for an island near a border it may not be. The land source's country codes follow one government's view (the US Department of State's); a code it gives to a disputed or unclaimed feature may map to no region, or to the wrong one under another point of view, so such pieces go to the hand list rather than being guessed. A piece that a party's sourced claim attributes differently is still decided by the register (R047), which comes first.
- Status: accepted.
- Basis: owner decision in the conversation of 2026-11-23 ("Давай"), on the proposal put after the missing-land experiment.

### D082 — The cleaned coverage is the one-window result; it may be computed in longitude windows with the seams cleaned again

- Decision: amends D079. The cleaned substrate is defined as the result of cleaning every unit of the edition, at its finest level, in one window. It may be computed in windows cut by longitude (never by country), each cleaned on its own, followed by one more cleaning of every unit that has a neighbour in another window together with those units' neighbours; that second result replaces the first for those units. Window size is a computing choice, not part of the recipe.
- Rationale: TYR's measurement of 2026-11-23 (round 13, PostGIS 3.7.0, GEOS 3.15.0): one window over GADM 4.1's 356,488 finest units (151.8 M vertices) needs about 60–80 GB of memory and was killed at 14 GB. Five longitude windows of about 30 M vertices fit in 14 GB, about 6 minutes in all, and cut overlapping pairs from 807 to 1 (0.0056 m², on a seam). Compared with one window over the 4,649 units touching a seam and their neighbours, 11 units differed (0.357 m², all where Ghana meets its neighbours at one seam); cleaning those units again in one window gives the one-window result for them.
- Rules: R063 (amended).
- Counterarguments: the second pass is equal to one window only where a seam's influence does not spread beyond the neighbours of seam units; at a 1e-7° snap that holds in TYR's measurement but is not proved in general. Results are still compared within the snapping distance, never byte for byte (D079).
- Status: accepted.
- Basis: owner decision in the conversation of 2026-11-23 ("Разрешаю"), on TYR's proposal after its round-13 measurement.

### D083 — Land the substrate does not draw is added only in pieces of at least 0.01 km²

- Decision: amends D081. A piece of land under D081 smaller than 0.01 km² is not added. It stays land no region holds, and the consumer's nearest-region rule places a point there. The floor is by area alone; it does not depend on the consumer's catalogue. R060's within-1-km test stays a check in the release report, flagging a piece near a catalogue point, not a selection rule.
- Rationale: the full difference between World Polygons 11.4 and GADM 4.1 is mostly the same coast drawn twice. A whole-Ireland sample (11–5° W, 51–56° N, 2026-11-23) gave 17,685 pieces and 18.5 MB of geometry; pieces under 0.01 km² were 79% of them and 7% of the area, and no catalogue point fell in any piece under 1 km². World-wide the full difference would be millions of pieces and several GB. A floor that kept pieces near catalogue points was rejected on TYR's objection: it would make the release depend on a catalogue that grows weekly. A sliver under the floor borders the region it would have gone to, so the nearest region is in practice the same region.
- Rules: R064 (amended).
- Counterarguments: an islet under 0.01 km² (about 100 m by 100 m) near an international border may be nearer to the other country's unit than to its own; there the nearest-region rule gives the wrong country. The release report lists the pieces under the floor near catalogue points, so such a case is seen and can be fixed by an own geometry. The value 0.01 km² is judgement on one sample.
- Status: accepted.
- Basis: owner decision in the conversation of 2026-11-23 ("если это не создаст проблем нигде, то ок"), on the proposal revised after TYR's objection.

### D084 — A state that does not recognise a breakaway entity counts its region as the country it broke away from

- Decision: under the point of view of a state that is not a party to the dispute and does not recognise the entity, the region of a breakaway entity belongs to the country that claims it. A breakaway entity is a region of kind `de_facto_state` in the register whose holder is the entity itself, which has no ISO 3166-1 entry, and which exactly one country claims. The attribution is marked as inferred from non-recognition; it is not a statement of that state. Ever having recognised the entity does not matter if the recognition was withdrawn.
- Rationale: until now such a view repeated whoever holds the region, so Spain's view showed Kosovo as a country of its own although Spain does not recognise it. Who recognises whom is known from sources for every UN member ([state positions](../data/state-positions/README.md)); a state that does not accept the separation leaves the region where it was before it.
- Rules: R065; R045 (amended); Q023 (new) for what this decision leaves open.
- Counterarguments: not recognising an entity is not saying whose its land is — a state may be silent or leave the status open — so the mark is part of the rule. The complete lists rest on a secondary source. On the register of 2026-12-22 the predicate selects Kosovo, Abkhazia, South Ossetia, Transnistria, Northern Cyprus and Somaliland. It does not select Taiwan, which has an ISO entry and where a state may recognise Beijing without a view on the island, nor Western Sahara, which is not held by the entity states recognise and where not recognising that entity does not mean accepting Morocco's claim.
- Status: accepted.
- Basis: owner decision in the conversation of 2026-12-22 ("Да, принимаем"), on the question asked with Spain and Kosovo as the example and those six territories named.

### D085 — How statements, recognitions and votes of a third state become its view

- Decision: a vote for a UN resolution whose title names the country a region belongs to counts as the voting state's position, marked as from a vote. A vote against, an abstention or an absence says nothing. A direct statement of the state outranks a vote. By the delegation below: recognising the entity that holds a region, or whose own ISO entry the region is, gives the region to that entity; the order is statement, recognition, non-recognition (D084), vote; the latest statement counts; words of a fallen regime, or known only through a party to the dispute, do not count; where nothing applies the view is unknown, never the holder.
- Rationale: the International Law Commission's [conclusions on customary law (2018)](https://legal.un.org/ilc/reports/2018/english/chp5.pdf), commentary to the conclusion on resolutions, read 2026-12-22, treat consent to a resolution's text as something that "may be understood as an acceptance of the validity of the rule or set of rules declared by the resolution", warn that a state's attitude to a resolution "is often motivated by political or other non-legal considerations", and call explanations of vote especially relevant. They concern rules of law, not title to land; the reading is carried over by analogy. States do qualify their votes: New Zealand voted for Palestine's observer status "without prejudice to New Zealand's position on its recognition of Palestine" ([Ronen](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/05FDEB4C28CA84B34BE7B42C6D952694/9781107360075c13_p229-247_CBO.pdf/recognition_of_the_state_of_palestine.pdf), read 2026-12-22). Hence the mark on a vote and the priority of a statement.
- Rules: R066 (new); R045 (amended); Q023 narrowed.
- Counterarguments: explanations of vote are not collected, so a qualified "yes" passes as a plain one until a statement is entered. A title names an owner more bluntly than the text may. Recognising a state is not accepting all its claims; therefore recognition reaches only land the entity holds or its own ISO entry, not land it merely claims, and Western Sahara west of the berm stays unknown for states that recognise the Sahrawi republic.
- Status: accepted.
- Basis: owner decision in the conversation of 2026-12-22 on votes ("Да, засчитываем"); the owner then delegated such questions of interpretation to the agent, to be settled by common sense and published practice (same conversation). The rest of the rule is made under that delegation.

### D086 — A release names no country of its own for a disputed region

- Decision: for a region whose country differs between points of view a release states who controls it, who else claims it, and whose it is under each state's view with the basis of that view. It states no country of its own and offers no default or neutral view; what to show a user who has chosen none is the consumer's matter.
- Rationale: the canon's task is the division into regions on which views are built. Controlling an area is a fact; whose it is depends on who is asked.
- Rules: R067 (new); R059 (amended). R049 still decides who the controller column names and which regions exist.
- Counterarguments: the import tree needs a place for every region, so a disputed one stands under its controller there; the tree's position says nothing about whose it is. A consumer that reads only `country_code` loses these regions until it reads the new columns.
- Status: accepted.
- Basis: owner statements in the conversation of 2026-12-22 (the task is to separate the units on which views are built, not to assign them; no notion of a default view); the column format is the agent's.

### D087 — Names: base substrate, political territory set, travel canon

- Decision: three things get fixed names, each with a name for the whole and for its piece: the **base substrate** made of **base units** (what the map is assembled from); the **political territory set** made of **political territories** (whose land it is); the **travel canon** made of **travel regions** (where people travel). In Russian: базовая подложка and базовый участок; политическая разбивка and политическая территория; travel-канон and travel-регион. A separate political territory does not mean a separate country. Living documents use these names.
- How to read older text: decisions, dated reports and frozen experiments keep their words. "Stage 1 cell", "cell" and "region" of a release = political territory; "Stage 1 release", "canon release" and "the canon" said of the package = a release of the political territory set; "final region", "canonical region" and "cell" of Stage 2 = travel region; "canonical partition" = travel canon; "the canon's attribution" and "the canon's geometry" = the project's; "substrate", "base layer" = base substrate.
- Rationale: one word, "canon", named both the 329 political territories that exist and the travel regions that do not exist yet, and "region" named the pieces of both. Rules and promises written for one were read as said of the other.
- Rules: R068 (new); wording of the other rules; notes on R003, R032, R046, R055, R059, R061, R062; Q024 (new).
- Counterarguments: the project itself keeps the name Canonical Travel Regions, and the package keeps `canon.json` and `region_id`, so the old words stay in sight. Renaming files is not decided.
- Status: accepted.
- Basis: owner decision, 2026-12-22, confirmed in this repository's conversation ("Да, подтверждаю"). The names were first settled in the Track Your Regions session. The reading table and the explanations in R068 are the agent's.

### D088 — The package's import tree is named after the set it holds

- Decision: `canon.json` in the release package becomes `political_territory_set.json`. A name that brings in another word, such as `tree.json`, is rejected.
- Rationale: the file holds the political territory set, not the travel canon, and D087 has just fixed one name for each.
- Rules: R059 (amended), R068.
- Counterarguments: `region_id` and `regions.csv` keep the old word; they are not part of this decision. A consumer that reads `canon.json` must change the name it reads.
- Status: accepted.
- Basis: owner decision, 2026-12-22: the file is to be called what the set is called. The English spelling with underscores is the agent's, after the package's other files.

### D089 — Large uninhabited claimed land gets a political territory, from 2,500 km²

- Decision: a claimed area without resident civilians is a political territory of its own when its outline is known, the claim is pressed (D071), a supported point of view puts it in another country, and the outline measures at least 2,500 km². It is attributed to its holder. Smaller areas stay special places.
- Rationale: the owner wants large land with a known outline separated, so that a point of view shows it, without "a million islets". No place concerned holds a catalogue point, so the only effect is the map. Over the 38 claimed places with a known area, framed as Track Your Regions frames a country, a threshold between 1,409 and 4,577 km² makes the fewest mistakes (places visibly wrong but left out, plus territories nobody can see): 3, against 4 to 18 below it and 4 above it. The 3 have no checked outline, so no threshold could admit them today. Inside the interval 2,500 stands farthest from both neighbours: either area may be wrong by a factor of 1.7 without changing the result; at 1,500 a factor of 1.06 is enough, at 4,000 a factor of 1.14.
- Rules: R069; R050, R051 amended; Q024 item 7 answered for the political territory set.
- Counterarguments: today the rule selects one place, Shaksgam. One number cannot fit every country: on the maps of small claimants much smaller places are legible (Doklam, 269 km², for Bhutan), and they stay out. On a phone not even Shaksgam reaches the published legible size.
- Status: accepted.
- Amended by D104: size, residents, a stated edge and a front are no reasons any more to leave claimed land without a territory.
- Basis: the rule is the owner's proposal of 2026-12-22 ("если … там никто не живет, но территория очень большая, то все-таки выделять ее, если граница известна"); on 2026-12-23 the owner told the agent to stop asking whether to adopt it and to find the best value and prove it. The number comes from the [experiment](../experiments/uninhabited-size/README.md), which explains it step by step; the owner confirmed the decision after seeing the calculation, 2026-12-23 ("теперь зафиксируй это решение и объясни его на этом исследовании"). How such territories relate to travel regions is left for later (owner, 2026-12-22).

### D090 — Small uninhabited disputed land is a special place however it was taken, and one rule says whose land it is drawn with

- Decision: a disputed area without known resident civilians and smaller than 2,500 km² is not a political territory, whether it was taken by force or not. It is always kept as a special place, with its holder, its claimants and their sources. Its land is drawn with the holder's if the holder says that it is its own; with the only claimant's if the holder itself does not claim it; with the neighbouring political territory that the same parties claim if the holder does not claim it and several others do.
- Rationale: the residents test held for islets, paper claims, zones, leases and line disputes, but not for land taken by force, so equal places were treated unequally. Over the whole register the exception carried four places: Ankoko Island (6 km²), the Shebaa Farms (18 km²), the Gazakh exclaves (36 km²) and La Güera (248 km²). None of them holds a place of Track Your Regions' catalogue (export of 2026-11-19). "With its holder" alone gives a wrong map where the holder makes no claim: Mauritania holds La Güera and states that it has no territorial claim there; Armenia holds the Gazakh exclaves and its prime minister calls them Azerbaijani.
- Rules: R070; R045, R049, R051 amended.
- Result: Ankoko Island is drawn with Venezuela, the Shebaa Farms with the Golan Heights, La Güera with Western Sahara, the Gazakh exclaves with Azerbaijan.
- Counterarguments: a point of view no longer recolours these places; Lebanon's shows the Shebaa Farms as part of the Golan Heights, which Lebanon does not claim. The special place says so instead. One news page of November 2025 calls one of the three Gazakh villages inhabited, against several that call it abandoned.
- Status: accepted.
- Amended by D104: size, residents, a stated edge and a front are no reasons any more to leave claimed land without a territory.
- Basis: owner decision, 2026-12-23: special places must stay visible as curiosities and "надо чтобы было чёткое правило, которому будет следовать следующий составитель"; after the rule and its four results were laid out: "ну давай попробуем с этим правилом ок". Worked cases: [rule agreement](../experiments/rule-agreement/README.md), round 3.

### D091 — Land where nobody lives does not become a political territory by its entry rule

- Decision: land that no party disputes, that has no ISO 3166-1 entry of its own and where nobody lives is not a political territory only because it has an entry rule of its own, provided that the base substrate lets it be cut out later without a new outline. It is drawn with its country, keeps its note with the rule, and can become a travel region.
- Rationale: three such islands were territories (Macquarie, Clipperton, Jan Mayen), while a reader who followed the process from nothing found about 40 more that were not. The political territory set answers whose land it is, and here nobody disagrees, so no point of view changes. Whether such a place is worth a tick of its own is a question about travel: some see an expedition ship now and then, others, like the Cíes Islands and the Similan Islands, are day trips with a daily quota. The set only has to keep the later division possible, and it does: Macquarie Island is GADM's unit AUS.9.22_1, Clipperton XCL, Jan Mayen SJM.1_1.
- Rules: R071; R056 amended.
- Result: Macquarie Island is drawn with Australia, Clipperton with France, Jan Mayen with Svalbard and Jan Mayen. Entries of ISO 3166-1 where nobody lives (Bouvet Island, Heard Island and McDonald Islands) stay. Ascension stays: families live there and it has a school.
- Counterarguments: until the travel canon exists, a traveller cannot tick these three as places of their own. Jan Mayen differs from the other two: Norwegians may come freely, foreigners need a permission, which is a real difference between visitors.
- Status: accepted.
- Basis: owner decision, 2026-12-24, after the costs of both ways were laid out and Track Your Regions' session had been asked: "не разбивать это, если у нас есть в нашей основной подложке, которая не политическая, … там территория легко делится". Worked cases: [rule agreement](../experiments/rule-agreement/README.md), closed uninhabited islands. Not from the owner: what counts as "nobody lives there" (R071, item 2).

### D092 — Land that its holders have agreed to treat as one unit is not cut along the line between them; the Palestinian territories become two

- Decision: the Palestinian territories are two political territories, the West Bank and the Gaza Strip. The Gaza Strip is separate by the existing rule on entry (R056, item 6 b): a detached part of the country with an entry permit of its own. The West Bank is not cut into the parts held by Israel and by the Palestinian Authority, by a new general rule: a line between holders makes no boundary while the holders have an agreement that the land is one territorial unit and none of them has made its part its own by law.
- Rationale: by R048 each part has its own holder, and Israel has held Area C since 1967, so by the letter of R048 and R049 Area C could become a territory. But the Interim Agreement of 28 September 1995 says: "The two sides view the West Bank and the Gaza Strip as a single territorial unit, the integrity and status of which will be preserved during the interim period" ([text at the United Nations](https://www.un.org/unispal/document/auto-insert-185434/), article XI, read 2026-12-24). No view in the package puts Area C in another country than the rest, so a boundary would change no point of view; Area C alone consists of 176 pieces in the outline that the run from nothing used.
- Facts read on 2026-12-24: the resolution of the Knesset of 23 July 2025 does not oblige the government ([JNS](https://www.jns.org/israel-news/knesset-passes-non-binding-motion-on-judea-and-samaria-sovereignty)); the bills of October 2025 to apply Israeli sovereignty passed a preliminary reading only ([JNS](https://www.jns.org/knesset-passes-judea-samaria-sovereignty-bills-in-preliminary-reading/)), and no report of a later reading was found; a bill to repeal the agreements was submitted in the Knesset elected in 2026 ([Jerusalem Post](https://www.jpost.com/israel-news/politics-and-diplomacy/article-914617)), and no report of its adoption was found.
- Rules: R072; notes on R048 and R049.
- Where else it applies: nowhere in the 2026 list. The other lands divided between holders (Kashmir, Western Sahara, the left bank of the Dniester, Somaliland, Cyprus) have, by the claims in the register, at least one holder that counts its part as its own or runs it as a state of its own; no agreement of the kind was looked for there. East Jerusalem and the Golan Heights stay territories for the same reason.
- Considered and rejected: "a holder that does not call the land its own makes no boundary". Run over the facts collected by all readers, it would also have removed Azad Kashmir, which Pakistan holds without counting it as a part of Pakistan in its constitution.
- Counterarguments: the rule has one case today. Israeli rule in Area C differs from that in Areas A and B, which a traveller notices at checkpoints. If Israel annexes a part by law, or the agreement is ended, the part becomes a territory at the next release.
- Status: accepted.
- Amended by D102: Palestine is one political territory again, since an entry rule makes none (D101). The rule on land that its holders treat as one unit (R072) stands.
- Basis: owner decision, 2026-12-24: asked whether to divide Palestine into two territories, the West Bank and Gaza, "Да. Но надо чтобы опять же было правило". Not from the owner: the wording of the rule, and which facts show that a part was made one's own (R072, item 2).

### D093 — A claimant's new maps do not cut the ten years short; Hatay is a political territory while its claim is pressed

- Decision: rejected is an addition to D071 by which official steps would stop counting once the claimant itself draws the land as another country's on its official maps. A claim that is no longer raised leaves by the count of D071 alone, when its steps are out of the ten years. Hatay follows the rules in force: Syria took official steps in 2018 and 2021, two distinct years of 2017–2026, so the province is a political territory of the 2026 edition.
- Rationale: the ten years are there so that a territory does not come and go with every statement. The map that the Syrian foreign ministry published in December 2025 leaves out Hatay and the Golan Heights alike ([Al-Nahar, Egypt](https://www.alnaharegypt.com/1157242), 22 December 2025, read 2026-12-24), although Syria went on demanding the Golan Heights in 2026 ([Middle East Monitor](https://www.middleeastmonitor.com/20261119-syria-welcomes-un-committees-adoption-of-resolutions-on-occupied-golan-human-rights/)). A rule that reads such a map as the end of a claim would set that count back too.
- Rules: notes on R051 and in the process, step 3; D068 and D071 stand unchanged.
- Consequence: without a new step the count for Hatay is two years in the 2026 and 2027 editions and one in the 2028 edition (2019–2028), where the province becomes a special place. An explicit renunciation (D068) would end it at once.
- Correction: the register had called this dispute resolved since 2024, on the ground of logos. D068 asks for an explicit act, and none was found.
- Counterarguments: for two editions the set shows a dispute that the present Syrian government, to judge by its maps and [school books](https://www.turkpress.co/node/112962), no longer pursues. Both steps were taken by the government that fell in December 2024.
- Status: rejected (the addition).
- Basis: owner, 2026-12-24: "эти периоды остужения были сделаны, чтобы не допускать мигания. Возможно, нужно оставить, пока она сама из окна не выйдет". The owner put it as a leaning; since it keeps the rules in force, nothing new is adopted.

### D094 — No release before the set is shown to be reproducible and its rules are reviewed

- Decision: an edition of the political territory set is released only when (1) somebody who knows nothing about it, following the written rules from nothing, gets the same set, and (2) the owner has then reviewed the rules for nonsense, for fitting to a wanted result and for hardcoded cases. This comes before the wish to have the 2026 edition by the end of the year.
- Rationale: the run from nothing of 2026-12-24 did not give our set: it had 87% of our territories without an ISO 3166-1 entry, and 69% of its own were in ours. The rules were mended after it, but nobody has shown since that they now lead to one result. A set that only its makers can make is an opinion, not a method.
- Not from the owner, a proposal: how "the same set" is measured. As in [from-nothing](../experiments/from-nothing/README.md), at least 95% of the territories without an ISO entry in common, in both directions, and a named cause for every difference; measured between two new independent runs, and between each of them and the edition.
- Status: accepted (the condition); the measure is proposed. Amended by D100: the condition is asked of whose land it is and of the points of view; places with an entry rule do not hold the release.
- Amended by D103: how reproducibility is measured.
- Basis: owner, 2026-12-24: "я хочу, чтобы критерием выпуска … было то, что она воспроизводима. … только потом, если мы будем знать, что подложка реально воспроизводима, то тогда ее надо выпускать".

### D095 — Every claim must be kept up, not only a "paper claim"

- Decision: the test of D071 (official steps of the claimant in at least two distinct calendar years of the last ten) is asked of every claim to land that somebody else holds, whatever kind of dispute it is.
- Rationale: rules have no exceptions. The edition asked only disputes of the kind `paper_claim`, and that kind is somebody's judgement; the pages in `process/` asked everybody already.
- Rules: R051 amended.
- Consequence: 24 territories of the edition had never been asked. Those for which the steps are not found by the searches of step 3 become special places.
- Status: accepted.
- Basis: owner, 2026-12-24: "мы не думаем никакими исключениями, мы думаем правилами. … Да, конечно, применять".

### D096 — One register of rules; the agents' skill and the people's instruction both refer to it

- Decision: the rules are written once, in one register. The skill for agents and the instruction for people use that register and hold no rules of their own; the edition itself is made by the same rules.
- Rationale: there were two sets. The edition is decided by `experiments/stage1-list/run.py` after [spec.md](spec.md), written in October 2026; the pages and the script in `process/`, which the skill `ctr-build` and people follow, were written on 2026-12-23 and 24 and said some things differently ([audit](reviews/2026-12-24-rules-audit.md)).
- How it is done (not from the owner): the register belongs into `process/`, because whoever starts from nothing gets only that folder; `process/4-decide.py` alone decides, also for the edition; `run.py` loses its decisions; spec.md keeps the reasons and the history and points to the register.
- Status: accepted.
- Basis: owner, 2026-12-24: "мы составляем единый реестр этих правил, а дальше пишем один скилл для выполнения агентами, и этот скилл использует этот набор правил. И второй мы делаем инструкцию для человека, который тоже ссылается на эти правила".

### D097 — One entry rule over several units makes one political territory, not one for each unit

- Decision: units under one and the same entry rule are not divided from each other. The test of D050 stands: only whole first-level units, or an island or exclave with a rule written for it, count at all; border zones, districts, closed towns and lists of places stay markers.
- How it is read (not from the owner): "one and the same" means that one permission is valid in all the units, or that a source says one may go on from one to the other without a new permission or check. If no source says so, each unit stands alone.
- Rationale: nothing differs for a traveller across such a border; without a witness there is no boundary (R057).
- Rules: R056 amended; Q015 narrowed.
- Consequence: none in the edition by itself. In Micronesia foreigners are checked on arrival in each state, so the four stay four. For Manipur, Mizoram, Nagaland and Sikkim no source was found that one permit covers several of them (searched on 2026-12-24). Mexico's five southern states would be one territory, but fall under D098.
- Status: accepted.
- Amended by D101: since then an entry rule makes no political territory at all.
- Basis: owner, 2026-12-24: "если действительно правило действует одно, то, наверное, я бы здесь не делил, если это какая-то неестественная граница".

### D098 — An entry rule for the citizens of a few states makes no political territory

- Decision: an entry rule separates land only if it concerns foreigners at large (all, or all but listed ones), the citizens of at least twenty listed states, or the state's own citizens from elsewhere in the country. This amends D032, by which one class of travellers was enough however small.
- Rationale: for nearly every traveller nothing differs in such a place. Where a place is worth its own region for travellers, the travel canon can cut it by what travellers value.
- The number: of the rules in our data the narrow lists have one to four states and the next one 61 (Hainan), so every number from 5 to 61 gives the same result today.
- Rules: R044, R056 amended.
- Consequence: Nakhchivan (Iranians), the Andaman and Nicobar Islands (citizens of Afghanistan, China and Pakistan) and Penghu (people of mainland China) go back to their countries, Minicoy (Maldivians) to Lakshadweep. Kinmen and Matsu lose their entry rule for the same reason; the dispute about them has the same holder and the same claimant as the entry for Taiwan, so no point of view tells them apart (R045), and they go with it, as Pratas did already.
- Counterarguments: a citizen of one of these few states does meet another rule there. The Andaman and Nicobar Islands were entered on the same day and leave again.
- Status: accepted.
- Amended by D101: since then an entry rule makes no political territory at all.
- Basis: owner, 2026-12-24: "Давай", to the proposal with these numbers and the four places.

### D099 — Too little information about an entry rule: a special place with a mark, no political territory

- Decision: a place whose entry rule is known only from old or weak sources is no political territory. It stays in the list of special places with the mark "little information".
- Rationale: a boundary in the set says that the rule is there today. For a few places the newest thing found was a magazine article of 2004 or a site of travel tips; two compilers who start from nothing find or miss such a page by chance, so the list did not come out the same.
- How it is read (not from the owner): a rule is in force if the law as it stands, the page of the authority or a government's travel advice says so, or another source that holds, written in the year of the edition or one of the three before. What holds is said once, under *Sources* in [3-facts.md](../process/3-facts.md): not a page that anybody can edit without a footnote, a forum, a travel agent or a site of travel tips. The mark is given only to a place that would be a political territory otherwise.
- The number: the newest such source was looked up for all 44 territories that rested on an entry rule. For 40 it is a law, an authority or a text of 2024 or later, for the other four of 2020 or earlier. So every span that begins in 2021, 2022, 2023 or 2024 gives the same list; three years is also what an ended rule is given (R055).
- Rules: R073 added; R056 amended.
- Consequence: Agaléga (2004), the Mergui Archipelago (2018), the Coco Islands of Myanmar (2020) and the Dahlak Archipelago (2016) go back to their countries. Labuan, Phu Quoc, Zanzibar, Tibet and Mount Athos had rested on open encyclopaedias; sources of 2024 to 2026 were found and they stay.
- On the map and in the points of view: the place is drawn with its country and has no row of its own; every state's view of it is its view of the country. It is listed, with the reason, among the special places.
- Counterarguments: the rule probably still holds in some of the four, and a traveller there will meet it. The next edition looks again; a fresh source is enough to bring the place back.
- Status: accepted.
- Amended by D101: since then an entry rule makes no political territory at all.
- Basis: owner decision, 2026-12-27: "Надо поставить какую-нибудь особую метку, да, их не выделять. Оставь в списке особых и пометку, что типа мало информации."

### D100 — The release waits for the disputed land and the points of view, not for the places with an entry rule

- Decision: the reproducibility that D094 asks for before a release is asked of the disputed land and of what each state says about it. The territories that exist only by an entry rule of their own are in the same set, but the release does not wait for them; they are worked on afterwards. This is written in the published rules, so that whoever uses the set knows it, and it is agreed with Track Your Regions, which records it too.
- Rationale: Track Your Regions takes two things from this set, whose land a place is and how each state sees that ([#2979](https://github.com/uncovering-world/track-your-regions/issues/2979), [#2983](https://github.com/uncovering-world/track-your-regions/issues/2983), [#3399](https://github.com/uncovering-world/track-your-regions/issues/3399)). A territory by an entry rule changes neither: every state sees Hainan as it sees China. The set moves no visit, since visits are counted on other regions. And the entry rules are where compilers differ most: in run 3 the important places agreed on 27 of 29 for disputed land, on 21 of 27 for entry rules.
- How it is read (not from the owner):
  - *Whose land* is what the rules 4 to 12 of [rules.md](../process/rules.md) make, with the points of view (22, 23); *who may enter* is what the rules 13 to 18 make. In the package the second group is `basis` = `entry rule` in `regions.csv`. No change of the format is needed.
  - The measure proposed in D094, 95% in both directions and a named cause for every difference, is asked of the first group alone. For the second the share is published with each release.
  - The owner's review of the rules (D094) covers both groups.
  - A missing or wrong territory of the second group is an error of ours and is corrected like any other (R055).
  - A claim to a whole ISO entry is a claim to its parts. The package had this wrong for two territories: South Korea's view gave it all of North Korea but Pyongyang and Rason. Both builds do it by rule now (rule 22 of [rules.md](../process/rules.md)), and tests hold it.
- Where it stands: in run 3 the first group has 52 of our 55 (94.5%), and 52 of the run's 62 are ours (84%). So the condition is not met yet for the disputed land either; the pages were mended after that run.
- Rules: R074 added.
- Counterarguments: the travel canon will be built inside these territories (R041), so a missing one can be felt there; most such places are units of the first level, which the canon can tell apart by itself. A set with a surer and a less sure half asks more of its reader; therefore the mark in every row and the words in the rules.
- Status: accepted.
- Amended by D101: the second group leaves the set; the condition for the first group stands.
- Amended by D103: how reproducibility is measured.
- Basis: owner decision, 2026-12-27: "Да, согласен. Только это всё надо формализовать и тоже чтобы было понятно из опубликованных правил. Спорные земли нам сейчас важнее на первых порах, а второе — мы можем дорабатывать потом." (spelling corrected)

### D101 — An entry rule makes no political territory; the places go to the travel canon as material

- Decision: a place is no political territory on the ground of its entry rule alone. The 38 territories of the 2026 candidate that stand on nothing else leave the political territory set. What was collected about them is kept as material for the travel canon.
- Rationale: the set answers whose land a place is, who runs it and who claims it. Asked of the 40 territories by an entry rule, only two serve that: Sabah, which the Philippines claim, and the Gaza Strip, where the question who runs it has an answer of its own. The other 38 change no point of view. Where people travel and what permit they need is the matter of the travel canon.
- Rules: R075 added; notes on R044, R056, R071, R073, R074. Q025 added.
- Consequence: 342 territories become 306 (305 with D102). The 38 go back to their countries (Tibet, Hainan, Zanzibar, the Galápagos Islands, Jeju, Puntland, Iraqi Kurdistan and others), and the entries of ISO 3166-1 for Saint Helena and for Micronesia, divided into seven of them until now, have their land again. Until the travel canon exists, a consumer cannot tell these places apart from their countries.
- Checked before: none of the 38 has a claimant of its own (Pyongyang and Rason are claimed with all of North Korea, R045). Whether a part has a government that calls it a state of its own was looked up in the encyclopaedia for the two likeliest: Puntland "is not trying to obtain international recognition as a separate nation" ([1387368854](https://en.wikipedia.org/w/index.php?oldid=1387368854)), and the constitution of Iraq recognises the Kurdistan Region as a federal region ([1389047832](https://en.wikipedia.org/w/index.php?oldid=1389047832)); read 2026-12-30.
- How it is read (not from the owner):
  - Sabah stays by the rule on claimed land (R051, R069): the Philippines acted in more than two of the last ten years, last in December 2026, and people live there.
  - The Gaza Strip was made separate by the rule on entry (D092). What becomes of it: D102, of the same evening.
  - D004–D007 do not rest on entry rules: they follow from ISO entries and from claims (R045).
  - The certificate of R044 and the evaluator are unchanged. They say where rules for travellers differ; that no longer draws a boundary of this set and is there for the travel canon.
  - The set, the pages of the process and the script change together in the next build. Until then the candidate still has 342 territories.
- Replaces: D098 and D099 for the political territory set, and what D100 says about the second group; the condition of the release for the first group stands (D094, D100). D097 likewise. Their tests of what counts as an entry rule remain as they were found, for the travel canon to take or leave.
- Counterarguments: Tibet is no longer sure of a boundary that the travel canon must keep (R041), and a traveller who picks it today will not find it until that canon exists. A permit is a fact about a state's power over the land, too; but it says nothing about whose land it is.
- Status: accepted.
- Basis: owner decision, 2026-12-30: "Давай", to the question whether these 38 places leave the political territory set for the materials of the travel canon. The question gave 304 as the new number; it left out the two ISO entries that come back.

### D102 — No rule is made for the Gaza Strip; Palestine is one political territory

- Decision: no general rule is looked for whose purpose is to keep the Gaza Strip apart. It falls where the rules put it. If it is a place of its own for a traveller, the travel canon will separate it.
- Rationale: a rule made for one place is an exception with other words, and the rules have none.
- What the rules give (not from the owner): the Gaza Strip was a territory only by its entry rule, which makes none any more (D101). By R072 the Palestinian land stays one: the Interim Agreement of 1995 calls the West Bank and the Gaza Strip "a single territorial unit", and the last reader from nothing, in run 4, read it so too. East Jerusalem stays apart as before, since Israel has made it its own by law. Who holds which part, the land behind the Yellow Line among it, is a fact that the set gives beside the territory (`control.csv`); it is not complete there yet.
- Rules: Q025 closed; D092 amended; R072 unchanged.
- Consequence: 305 territories.
- Counterarguments: the answer to "who runs it" is not the same in all of this territory. A consumer who needs it for a place in Gaza has to read it from the table of control, not from the territory's row.
- Status: accepted.
- Basis: owner decision, 2026-12-30: "Подгонять правила под Газу не надо. Вероятно, она потом сама отколется в тревел регионах." (spelling corrected)

### D103 — Reproducibility is measured by the answers for the land where the consumer has places

- Decision: whether the way of collecting is reproducible, which a release waits for (D094, D100), is judged by the answers to "who runs it" and "who claims it" on the land where Track Your Regions has places. Two people collect independently of each other; every difference is traced to its cause, and the instruction is mended. On land without places the lists may differ a little.
- Rationale: that is what the consumer takes from the set. In runs 2 to 4 the lists of territories agreed on 82 to 91%, while the answers for land with places agreed on all but one ([per-place-questions](../experiments/per-place-questions/README.md)): the lists differ mostly in small land where nobody goes.
- Replaces: the measure proposed in D094 and repeated in D100, 95% of the territories in both directions. The rest of both stands: a release waits for reproducibility, and the owner reviews the rules before it.
- How it is read (not from the owner): how many differences are allowed is written down before each check, with the countries and the list that it is measured against. The trial of 2026-12-30 had one allowed and found two, so the condition is not met yet.
- Rules: R074 amended.
- Counterarguments: places are not spread evenly, so a mistake on land without places can stay unseen until places are added there. Two people who read the same encyclopaedia can agree and both be wrong; therefore the quotes are opened again and differences from the edition are settled by a source.
- Status: accepted.
- Basis: owner decision, 2026-12-30: "Новые критерии ок", to the question whether this measure replaces the 95% of the list of territories as the condition of the release.

### D104 — The requirements of Track Your Regions are adopted; every disputed piece of land is a political territory

- Decision: [What the political territory set must do](https://github.com/uncovering-world/track-your-regions/blob/main/docs/vision/political-territory-set.md), in the repository of Track Your Regions, is what this set has to meet. It is linked and not copied. The owner adopts it to try it and to see how it works out; what does not is brought back to the owner.
- Read at commit [1dce1370](https://github.com/uncovering-world/track-your-regions/blob/1dce1370c8110a7e740385dd2f9ae59f8c1a8ed1/docs/vision/political-territory-set.md) on 2026-12-31. A later change of that page that alters what is asked here is recorded here again.
- What is new for our rules: land that another state claims is a political territory however small, whether or not anybody lives there, whether or not its edge is stated by the parties, and also where a front runs through it. There are two exceptions: Antarctica (R026), and disputed land that holds no place of the consumer, none expected, and of which no known source has an outline. That land stays with whoever runs it and is marked with its claimants; nobody searches for or draws an outline for it.
- Rationale: otherwise a point of view cannot be shown whole. Under the claimant's view the land would count in the wrong country.
- Rules: R076 added; R050, R051, R069, R070, R074 amended. The register of rules, the script and the package follow with the next build.
- How it is read (not from the owner; agreed with the session that worked the page out):
  - "No known source" means a short list of sources, with their versions, fixed on the page of the process: GADM, Natural Earth, OpenStreetMap, the World Polygons of the US State Department and the outlines that we already have.
  - The land of a territory is what is claimed, whole. A front is not its border: who holds which part stands beside the set (`control.csv`). So Russia's claim is to four whole oblasts.
  - The order of work: first whether a piece of land holds a place, then whether the list has an outline; only if one of the two is so, whether the claim is kept up. The rest takes its claimants from the register, marked as not checked.
- The first count, on the 120 special places of the list of 305: 101 have a claimant other than the holder; for 11 of them our tables show the claim kept up, for 90 not, mostly because it was never asked; an outline is at hand for 21.
- Not touched: leased land (R053). The page does not name it; it was asked of the owner separately (D105).
- Replaces: the draft in [consumer-contract.md](proposals/consumer-contract.md) ([#27](https://github.com/uncovering-world/travel-regions-extraction/issues/27)). Its C1, C2, C6 and C7 are adopted by the page, C3 is refused (it belongs to the travel canon), C4 comes later, C5 is changed to the package.
- Counterarguments: many small territories where nobody goes. For the traveller they do not become regions to tick (ADR-0356 of Track Your Regions). A rough outline can lie wrong by kilometres; where a place stands near it, that is checked with care.
- Status: accepted.
- Basis: owner decision, 2026-12-31: "Ну давай сейчас примем. Попробуем, проэкспериментируем с ней."

### D105 — A lease makes no political territory

- Decision: land that a state runs under a lease or a treaty, while both sides say that it belongs to the other, is not a political territory for that reason alone. It stays in the territory of its owner. Beside the set it is stated who runs it.
- Rationale: nobody disputes whose land it is, so under every point of view it counts in the owner's country, and the requirements (D104) need no territory for it. They do need a right answer to "who runs this place" where the consumer has a place; that answer may stand beside the territories.
- Which ones: the three that stand on nothing else in the present set, Guantanamo Bay (Cuba; run by the United States), Baikonur (Kazakhstan; run by Russia) and the leased islands of Kwajalein (Marshall Islands; run by the United States). Of the 305 territories that D101 and D102 leave, 302 remain, before the disputed land of D104 is added.
- What does not change: land whose owner is itself disputed is claimed land (R076), leased or not. That Cuba calls the American presence illegal is no dispute about whose land it is.
- Rules: R053 amended. The set, the register of rules and the script follow with the next build.
- How it is carried out (not from the owner): the outlines that we have of the three are kept and serve the table of who holds which part (`control.csv`), which gets a row for each. The three are special places (R046) with their owner, the state that runs them and the end of the lease.
- Counterarguments: a visitor to Guantanamo Bay or Baikonur meets the rules of another state than the one whose land it is. That is a matter of travel and belongs to the travel canon, for which the facts are kept.
- Status: accepted. Supersedes D057 and D058, amends D047.
- Basis: owner decision, 2026-12-31, in answer to the question whether the three territories that exist only because of a lease leave the set: "Да".

### D106 — How exact a border between countries is

- Decision: every place of the consumer, present or expected, lies in the territory it really stands in. Within about 1 km of a place the border follows a source that draws that border itself, and the release names the source. Elsewhere the border may stay rough, even by several kilometres.
- Read in the [requirements of Track Your Regions](https://github.com/uncovering-world/track-your-regions/blob/9538b705bf72684819d496405eb20a97645ccdcc/docs/vision/political-territory-set.md), commit 9538b705, section "What comes first". The page adds, not in the owner's words: where no source draws the border near a place, the release says so and is not held back, as long as the place itself lies right.
- Rationale: whoever visits a place has to get the right country; nobody notices the exact line in a desert, and work there is wasted.
- What it changes for us, measured on 2026-12-31: 263 places of the catalogue stand within 1 km of a border that both sides agree on. The strip where GADM and the State Department differ there is wider than 100 m at 134 of them, than 200 m at 89, than 500 m at 27, and nowhere wider than 1 km. Nearly all of these places already stand in the right country.
- Rules: R060 amended.
- How it is carried out (not from the owner): by a script, for the agreed borders, with the line of the World Polygons of the US State Department. That line is a source and not the truth: a treaty or a national survey, where we have one, comes before it. A place that would change its country by it is looked at singly, with a second source on whose it is. Where the corrected stretch ends there must be neither gap nor overlap. A front, and a line that no party states, are not borders between countries: they concern who holds the land.
- Not decided: borders inside a country and coasts ([track-your-regions#3387](https://github.com/uncovering-world/track-your-regions/issues/3387)). Expected places have no coordinates yet and are not covered.
- Counterarguments: the line changes its source where the stretch near a place begins, so a border is no longer one drawing.
- Status: accepted. Amends D074.
- Basis: owner decision, 2026-12-31, in answer to the question whether the requirement (exact near a place with a named source, rough elsewhere) is recorded for this set too: "да".

### D107 — A vote counts by the text of the resolution where its title is neutral

- Decision: a vote for a UN resolution counts as the voting state's position (D085) also where the title is neutral, if the text speaks of the dispute over this land itself and says whose the land is, or that the dispute takes nothing from that country's territory. A text about negotiations, about decolonisation or about a country's territorial integrity in general does not count. The date of the vote is kept with it. The vote of a former member of the United Nations counts for the state that continued the same membership, and for no other.
- Rationale: the International Law Commission's commentary on which D085 rests treats consent to the *text* of a resolution as what may be understood as acceptance; the title was our own shorter test for it.
- What it changes, 2026-12-31: one territory, the part of Belize that Guatemala claims. [A/RES/35/20](https://digitallibrary.un.org/record/629380) of 1980-11-11, "Question of Belize" (139 for, none against, 7 abstained), says that "the differences that exist between the United Kingdom and Guatemala do not in any way derogate from the inalienable right of the people of Belize to self-determination, independence and territorial integrity" ([draft resolution II of the Fourth Committee's report](https://digitallibrary.un.org/record/18001/files/A_35_596-EN.pdf), a scan; the Assembly [adopted it](https://digitallibrary.un.org/record/16317/files/A_35_PV.57-EN.pdf?version=1)). Of the other disputed territories with places of the consumer and no view of a third state, none has such a text among what one or two searches found. Those without places were not searched for one.
- Who continued a membership: Germany that of the Federal Republic of Germany, Russia that of the USSR, by the notes of the [UN Treaty Collection](https://treaties.un.org/pages/HistoricalInfo.aspx), read 2026-12-31 ("will act in the United Nations under the designation 'Germany'"; "is being continued by the Russian Federation"). In the other old roll calls (Mayotte 1994, Azerbaijan 2008) no vote was lost.
- Rules: R066 amended.
- Counterarguments: the vote is 46 years old and older than the state of Belize. Governments that cast it have fallen since; a statement of a fallen regime does not count under R066, a vote is not tested for that (so already with Mayotte, 1994). Czechoslovakia, the German Democratic Republic, Democratic Yemen and Yugoslavia voted for it too and give no view, since no state continued their membership. A later statement of a state goes before its vote.
- Status: accepted. Amends D085.
- Basis: made by the agent on 2026-12-31 under the owner's delegation of 2026-12-22, recorded in D085, to settle how such votes are read by common sense and published practice. The owner's own answer that day was that a vote for counts ("Да, засчитываем"); the title stood in the agent's example. The owner has not seen this decision yet and may overrule it.

### D108 — The requirements of Track Your Regions for the base substrate are adopted

- Decision: [What the base substrate must do](https://github.com/uncovering-world/track-your-regions/blob/main/docs/vision/base-substrate.md), in the repository of Track Your Regions, binds this project too, all five requirements. It is linked and not copied. Requirements 1 to 3 (all land covered without overlaps; territories made of whole units, cut where needed along a cited source; a source named for every outline) hold for the political territory set. Requirement 3 and requirement 2 hold for the travel canon as well. Requirements 4 (a travel region can be divided into named parts) and 5 (a new edition says what became of each part) are for the travel canon, the fifth from its second edition on.
- Read at commit [fa0fc1fc2](https://github.com/uncovering-world/track-your-regions/blob/fa0fc1fc2/docs/vision/base-substrate.md) on 2026-12-31. A later change of that page that alters what is asked here is recorded here again.
- Rationale: both sets are assembled from the substrate. What it lacks (a piece of land, a source, a unit that can be cut) no rule of the sets can mend later.
- Rules: R077 added. R041, R047, R060, R063 and R064 stay as they are; they are how the first three are met today.
- How the build of 2026-12-31 stands to them (a finding, not part of the decision): every row of `membership.csv` names its source, and all 182 own outlines have one in `geometry/sources.csv`; `overlaps_D078.csv` is empty; four pieces of land, Minerva Reefs and Imia/Kardak, have no territory yet (`gaps.csv`). A cut unit has no name of its own: `membership.csv` lists it with the outline that cuts it (`clip_to`).
- Not touched: the release. Requirements 4 and 5 ask nothing of the 2026 edition.
- Counterarguments: requirement 4 depends on sources that have named parts, and not every region will have them; the page allows for that ("where a source has such parts").
- Status: accepted.
- Basis: owner decision, 2026-12-31, in answer to the question, with the five requirements listed, whether to record them as binding for this project too: "Да".

### D109 — What it is to claim land

- Decision: a state claims land if its government officially says one of two things: (1) "this land is ours"; (2) "it should by right become ours, and whoever holds it has no right to keep it". A proposal to settle the dispute by a vote or in court does not take the claim away.
- Rationale: until now the rules asked for words that the land is the state's own, and left open what holds for a state that disputes the other's rule, wants the land, and leaves the last word to a vote. Both finders of the [fourth trial](../experiments/per-place-questions/trial-4.md) read that as no claim of Pakistan to the part of Kashmir that India runs. The coding manual of an academic data set of territorial claims asks that the state "desires control over the territory for itself" and does not ask that the claim be taken to "third party arbitration or adjudication" ([ICOW](https://www.paulhensel.org/Data/terrcode.pdf)). An adviser without knowledge of the project came to the same view (80%).
- Wordings that were tried and dropped: "says that the land is its own today" loses Kashmir. "Denies the other's valid right, and says that the land is, should be or will be its own" loses the Rock of Gibraltar, which Spain itself says it ceded and asks back, and comes near to making the United States a claimant of Greenland, of which an official said in January 2026 that it should be part of the United States ([AP](https://www.adn.com/nation-world/2026/01/06/white-house-says-military-force-is-always-an-option-in-greenland-as-european-leaders-reject-idea-of-a-us-takeover/)).
- Tried on the edition: 97 pairs of a territory and a claimant, on 71 territories. For 69 there are words or acts of the claimant, or reports of them; none of these claims falls away, though the evidence for a few (Kafia Kingi, Abyei) is weak. For 28, mostly in the Spratly Islands, we have only reference works, so the rule is not tried on them. Rests on (2): Pakistan on Kashmir, Spain on the Rock. No claim: the United States on Greenland (a wish, not a right), Ireland on Northern Ireland (unity only by consent of a majority, [Article 3](https://www.constituteproject.org/constitution/Ireland_2019?lang=en)), Cyprus on the British bases (asks that they go, does not ask for the land).
- Rules: R078 added; note on R072. Q026 added.
- How it is read (not from the owner): the two halves of (2) may stand in different official statements; once both are shown, a year in which the state upholds either of them counts towards the two years of D071. A wish to have land, for security or otherwise, is not a right to it. A claim that names no land that can be found on a map (Bolivia's constitution, Article 267: a right to "the territory that gives access to the Pacific Ocean") gives no place.
- Consequence: none in the edition. The pages of `process/` say it from now on. The answer of the trial on Kashmir would be another by the new page; the page was not tried again.
- Not decided here: what the view of a claimant shows that itself says that the status is open (Q026). Closed the same day: by the requirements adopted in D104 it shows the claimant.
- Counterarguments: the line between "we want it" and "we have a right to it" is thin where officials speak loosely, as on Greenland. Pakistan's foreign ministry said in 2006 that it had "never claimed Kashmir to be an integral part of Pakistan" ([Dawn](https://www.dawn.com/news/223058)); by (2) that does not matter, by a stricter reading it would.
- Status: accepted.
- Basis: owner decision, 2027-01-01, in answer to the question whether to record the rule with its two parts, the sentence on votes and courts, and a table of six cases: "Да".

### D110 — One version of the pages, and it makes the whole set from nothing

- Decision: the pages of `process/` are written so that the whole set can be made by them from nothing. There is no second version of them for checking.
- Rationale: until now step 3 had two pages on the same questions, a long one for making an edition and a short one on which reproducibility was tried. What was tried was therefore not what an edition is made by. A build that looks only at part of the land would need orders that stand in no page, and would try those orders instead of the pages.
- Rules: no R item changes. Rule 30 of [process/rules.md](../process/rules.md) says now that the check is the work itself, done once more from nothing.
- How it is read (not from the owner): the short page is taken into [3-facts.md](../process/3-facts.md), in its tried wording; what only the long page had (fronts, agreements on one unit, leases, zones, residents, the searches for acts) stays. The list of the consumer's places is an input of step 5 only; steps 2 and 3 treat all land alike. D103 stands: a release is judged by the land with places, and the whole list is compared and told beside it.
- Counterarguments: a full build costs more than a trial on a part, so it can be done less often. The joined page is long and has not been tried as a whole.
- Status: accepted.
- Basis: owner, 2027-01-01: "порядок-то должен быть такой, чтобы мы с нуля могли собрать и полностью все. … Я не хочу делать документы двух разных версий для проверки условно и основные."

### D111 — The agent decides on rules by written criteria that come from Track Your Regions

- Decision: whether a rule or a page of the process changes is decided by the agent. It judges each change by criteria that follow from the requirements of Track Your Regions, tries it before deciding, and tells the owner afterwards. The criteria and what stays with the owner stand in [deciding.md](deciding.md).
- Rationale: within one day the owner was asked five times about the end of one claim, in proposals that had not been tried and that moved two lands. Such a question has an answer that can be measured, and the measure is what the product needs.
- Rules: no R item changes. The instructions of the repository (`AGENTS.md`, `ctr-decide`) say so from now on; earlier texts that ask for the owner's explicit decision are read with this one.
- How it is read (not from the owner): the eight criteria and their order; what stays with the owner (the word of release, the product's requirements, money, licences, other repositories, what cannot be undone). D094 stands: before the release the owner gets the rules on one page.
- Counterarguments: the one who proposes a rule also judges it. Against this: the number is written down before the trial, readers are independent, and every decision is recorded with its score.
- Status: accepted.
- Basis: owner, 2027-01-01: "У нас должны быть критерии, согласно которым мы должны принимать решения, которые соответствуют нашему оригинальному проекту Track Your Regions. А дальше ты уже должен принимать какие-то решения по поводу каких-то правил и оценивать их каждый раз, а не каждые 5 минут меня спрашивать."

### D112 — A claim also ends when the claimant's own government says that the land is not its own

- Decision: beside an act in force (D068), a claim ends when the head of state, the head of government or the foreign minister of the claimant, or a text issued by its government or foreign ministry, says officially and without a condition that the land is not its own, is the other's, or that the claim is given up. Only claims made after that count, and D071 asks two different years of them too.
- Rationale: run 5 found two years of Armenian claims to Nagorno-Karabakh (2019, 2020), so by the rules in force it became disputed, although the prime minister who made them has said since that it is part of Azerbaijan. The coding manual of ICOW also lets a claim end when it is officially renounced ([terrcode.pdf](https://www.paulhensel.org/Data/terrcode.pdf), as read by an independent adviser on 2027-01-01).
- Score ([trial](../experiments/claim-waiver/README.md), 78 claims, two readers each): 1 one answer changes, and its source was read: about 15 places of Karabakh stay Azerbaijan; 2 and 3 untouched, no boundary of the edition changes; 4 no difference in 78; 5 no waiver that was taken back; 6 1.75 million weighted tokens; 7 the claimant says so itself; 8 one sentence in rule 11.
- Considered and dropped: to take "settled" from Wikipedia's list (it gives no criterion, and calls Hatay settled for new logos); one statement in ten years instead of two (may bring in Olivenza); a statement within the last five years (settles Hatay by the choice of a number); to look for statements only on land with places (before outlines exist nobody knows which that is, and 84 lands would become territories unchecked); new maps and school books as the end of a claim (D093 stands).
- Rules: R079 added; notes on R051 and R078; rule 11 of [process/rules.md](../process/rules.md).
- Counterarguments: a careless remark of a prime minister could end a claim; the next government would have to claim the land in two years before it is disputed again. The trial holds one case only in which the rule does something.
- Status: accepted.
- Open: the consumer's page still says that only an act in force ends a claim. The session that keeps it agrees with the change and asks the owner there; until then the two pages differ on this point.
- Basis: decided by the agent (D111), 2027-01-01. It changes D068, which was the owner's.

### D113 — Small readings after run 5, and four choices that stay as they are

- Decision, readings: (a) a zone (R052) is one only when its administration works on the ground, not when it exists on paper; (b) an authority that runs its part because the agreement gives it that part has not made it its own in the sense of R072, item 1; (c) when a place is cut, the piece with the old point keeps the name.
- Decision, four choices that were prepared for the review of the rules and now go by the criteria. None changes: (1) the Korean demilitarised zone is not cut along its middle (2 places; only North Korea's view would gain an answer, and R052 would need an exception); (2) statements of a fallen government go on counting (Hatay, 9 places; the product's page says "its government said" and the claim leaves by itself with the edition of 2028); (3) a state whose position was not found has no view, and never that of the holder (Crimea, 59 places; requirement 2 allows "none", and a guess would be a wrong answer); (4) overseas lands with an ISO entry stay territories (Martinique and others; no place would count for another country).
- Rationale: (a) Gaza (7 places) came out as a zone of its own because of Resolution 2803, whose administration had not taken over by the sources found; (b) the West Bank (36 places) came out as two, against D092.
- Rules: notes on R052 and R072; no boundary of the edition changes.
- Counterarguments: on (2), the view of a third state does not count words of a fallen regime (R066), so the two rules differ.
- Status: accepted.
- Basis: decided by the agent (D111), 2027-01-01. The mended words are to be tried on the lands they touch before run 5 goes on.

### D114 — What the whole run from nothing found in the edition: the cayes of Belize are claimed too

- Decision: the islands along the coast of Belize, except Saint George's Caye, belong to the political territory that Guatemala claims (`area/belize-guatemala-claim`), beside the land south of the Sibun. The Sapodilla Cayes stay a territory of their own, since Honduras claims them too.
- Rationale: the edition left the islands with Belize because no source had a line around them. Two readers of a trial, who knew nothing of the edition, both wrote that the claim takes them in, and the words bear it out: "Guatemala claims the adjacent islands which, except for Saint George Caye, were not part of the Concession Treaties of 1783 and 1786" ([letter of its foreign minister, 1999-10-18](https://www.pressoffice.gov.bz/wp-content/uploads/2019/12/SteinEnglishOctober99.pdf), translation published by Belize); the case before the Court is about a "territorial, insular and maritime" claim. An island needs no line: its coast is its outline.
- Score: 1 the answer "who claims it" becomes right for six places on or beside the cayes; 2 and 3 by the checks of the package; 4 both readers agree on the islands; 5 the claim has been before the Court since 2019; 6 done by one script; 7 a caye off the coast is as disputed as the coast behind it; 8 no new rule.
- Other findings of run 5, each looked at, no change: the no-man's-lands of 1949 stay a territory of their own (2 places; what third states say about the West Bank and East Jerusalem does not name them); the UNDOF zone stays for this edition (no place; two readers found Israeli and Syrian forces in it and no zone at work, to be looked at next year); where the claim runs from the source of the Sibun to the western border no source says, so the line of OpenStreetMap stays (1 place near it).
- Counterarguments: the letter is 27 years old, and the memorial to the Court is not public. It names no island but the one it leaves out, so Ambergris Caye in the north counts as claimed.
- Status: accepted.
- Basis: decided by the agent (D111), 2027-01-01.
