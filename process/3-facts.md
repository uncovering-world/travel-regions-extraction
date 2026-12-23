# Step 3: find the facts about each place

**Under test** (`experiments/rule-agreement` in the project): the wording changes where two people who followed it came to different results.

For each row of `places.csv` find out the facts below as they stand today.
## Fields

**kind**: the nature of the situation, one of:

- `own_regime`: a regime on the ground distinct from both sides' ordinary territory: UN buffer zones, demilitarised zones, neutral zones, condominiums.
- `lease_or_base`: foreign jurisdiction by lease or treaty.
- `de_facto_state`: a self-governing entity the claimant does not recognise.
- `occupied_or_annexed`: controlled by one state, widely regarded as another's or as occupied.
- `paper_claim`: ordinary territory of the administering state that another state claims.
- `islets_for_maritime_zone`: small islands or reefs disputed mainly for the sea around them.
- `line_position`: both sides agree a border exists here and disagree where the line runs.
- `no_agreed_boundary`: a boundary must exist here, between states that each hold territory on their side, but no line has been agreed or defined for this stretch. The area is not unclaimed: it will be somebody's once the line exists.
- `unclaimed`: no state claims the area.
- `resolved_recently`: settled since 2015.

When an area fits two kinds, choose by what a person standing there would meet (a distinct regime outranks a claim on paper).

**inhabited**: `yes`, `no` or `garrison_only`. Whether civilians live there.

**holder**: the party whose officers can in practice admit a civilian to the area, refuse one and remove one. Rules a party issues for the area but cannot enforce there do not count. Where this does not tell the parties apart, the party that provides civil administration to the residents; if there is none, `none`. Where parts are held by different parties: `split`. ISO 3166-1 alpha-2 code; an entity without a code by its name.

**claimants**: every state other than the holder that claims the area or a part of it today, ISO codes separated by spaces, in alphabetical order; empty if none. A claim counts until its state renounces it by an act in force.

**pressed** (only if kind is `paper_claim`): `yes` if the claimant raised the claim by an official step (a law, an official map, a court case, a protest or letter to an international body, a statement of its government) in at least two different years of the last ten; else `no`.

**outline**: `yes` if the parties state a line that is the limit of the area (a ceasefire line, a treaty line, an administrative border named in the claim, an island's shore); `no` if not, or if the line is a moving front.

## Rules

- Nothing from memory. A value needs a source you opened and a passage copied word for word from its text. No source found: value `unknown`.
- Sources: the parties' official pages and UN documents first; then Wikipedia (link to the revision you read, with `oldid`); then reputable press or research.
- A search tool's summary is not a source. Open the page and copy from its text (for example with curl).

## Result

`facts.csv` with the columns `place,field,value,source_url,quote,doubt`: one row for each place and field. `doubt` is empty, or says in one sentence which other value you considered and which words of this guide left it open.
