# Step 3: find the facts about each place

**Under test** (`experiments/rule-agreement` in the project): the wording changes where two people who followed it came to different results.

For each row of `places.csv` with a number from 1 to 5 in `questions`, answer the questions of part A; for each row with the number 6, those of part B; for a row with both, both. Places whose status is `settled` need part A too: it shows whether the claims have really ended.

## A. Whose land

Write one row for each place and field.

**`civilians`**: does anybody have a home there? `yes` or `no`.

- `yes`: a census, an official count or a report by someone who was there names residents, or a village that is lived in, in the last ten years.
- `no`: a source says that the place is uninhabited, abandoned or under water; or it names only people who are there for their work: soldiers, police, scientists, rangers, lighthouse keepers, crews and workers on shifts, however long they stay.
- Families that are there only as long as one of them works there count with the workers. Somebody who stays on without such work, for instance after retiring, has a home there.
- Living there without a permission of the holder, or as a settler of one side, is living there.
- No source says anything about it: `unknown`. Do not conclude `no` from silence.

**`holder`**: who runs it? The state or authority whose police, soldiers, border guards or officials are on the land; if nobody is there, the one that last sent its officials or ships to enforce its rule. Code of ISO 3166-1 (two letters). An authority without a code by its usual English name written as one word, with underscores for spaces (`Northern_Cyprus`), the same in every row; the Sahrawi Republic is `EH`.

- Peacekeepers and observers sent by an international organisation are not a holder.
- Two of them, each in a part of its own: `split`, and name the parts in `doubt`. This is also the answer for a pass, a line or a zone that each side runs up to the middle or up to where the other side stands.
- Two of them in the same part, or both only send ships or patrols and neither keeps the other out, or nobody ever: `none`. You found no source that says who is there: `unknown`.

**`claimants`**: every state or authority whose government says that the land, or a part of it, is its own. The holder is among them only if it says so itself: some states run land that they do not claim. If the holder says that it does not claim the land, quote that in `doubt`, with its address; it decides whose land the place is drawn with. Codes in alphabetical order, separated by spaces; `none` if there is none.

- To claim means to say "this is our territory". Owning a road or a building there is not a claim. Nor is a protest against what the other side does there, or a border left out of a map, if it does not say whose the land is.
- A province or a member state of a federation is not an authority of its own; what it says counts as said by its state only if the state says it too. An authority that calls itself an independent state is one.

- A claim ends only by a treaty in force, by a law, or by a judgment that decides whose the land is, once that is binding on the claimant; or when the claimant's own government states that the land is the other's or that it has no claim. Remarks by a single politician do not end it.
- A judgment or treaty of the last months may not be in reference works yet: look for the newest news on the dispute before you answer.

**`act`**: for each claimant except a sole holder (if `holder` is `split`, `none` or `unknown`: for every claimant): when did it last say so officially? One row for each act, `value` = code and day, for instance `XX 2020-05-17` (`2020-05` or `2020` if the source gives no more). Find two acts in two different calendar years among the last ten years, this year counted; then stop. If you do not find them after one search with the name of the place and the claimant's foreign ministry, one with the United Nations, one in the claimant's language, stop too, and write the acts that you found.

  Write each of these searches into `searches.csv` when you make it: `place,who,query,made`; `who` is the claimant, `made` is `yes`, or `no` if the search engine refused or you left it out. Without all three, "no act found" is not an answer: the claim would look given up although nobody looked. Rows with `no` are made up before step 4.

- An act is: a law, decree or official map issued in that year; an application, written pleading or hearing before an international court, each in its year; a letter, note or speech to another state or an international organisation; a statement or press release of the head of state, the government, any ministry or government agency speaking for it, or a resolution of parliament. A draft that was not adopted is none, nor is a word of somebody not yet in office.
- It names the place, or a wider piece of land that the place is part of and that it claims. Talks "about the border" that do not name the place are none. An act about the sea beside it, or about another place, is none. So is a remark that the government itself called personal.

**`line`**: could you draw the edge of the claimed land on a map? `yes` or `no`. What counts is the land that is claimed, not a park, district or former state that has a similar name.

- `yes`: the place is an island, a rock or a reef (its shore is the edge); or a treaty, a ceasefire, an official map or the borders of administrative units that the claimant names give the edge; or a river whose two banks the sides claim; or each side states a line of its own and the place is the land between them.
- `no`: sources give only a name, a direction or a size; or the edge is a front that still moves and the claim names no other.
- If only a part of the place has such an edge, answer for the whole and name the part in `doubt`.

**`owner`**: only if the holder runs the land under a lease or a treaty and says itself that it belongs to another state: the code of that state. Otherwise `-`. Land leased together with a town is one place with the town.

**`zone`**: `yes` if an agreement or a resolution of the United Nations, in force today, makes this land a zone in which neither side's ordinary rule applies (buffer, demilitarised, neutral, run jointly). Otherwise `no`.

## B. Who may enter

**`rule`**: is there a group of travellers who, travelling alone, need something for this part of the country that they do not need for the rest, or need not have it although the rest asks for it? A group is everybody of one or more nationalities; the state's own citizens from elsewhere in the country are one too. One such group is enough; name it in `doubt`. One of `closed`, `visa`, `permit`, `visa_free`, `stay_limit`, `check` (everybody's passport or identity card is checked by immigration officers between this part and the rest), `none`; if several are true, the first of them in this order. With `none`, write `-` for the other three.

- `none` if it concerns only: a fee, a tax or an insurance to be bought; customs; people in transit; organised groups; residents of the other side of the border; people who come to live or work there.
- A place that can be reached only by booking with a tour company is `permit`.

**`in_force`**: `yes` if a source of the last twelve months, or the text of the law as it stands today, has the rule; else `no`. **`since`**: the year in which it began; if it was lifted for more than a year and came back, the year in which it came back. If sources give several years, take the first in which the rule of today was in force. `unknown` if no source says.

**`unit`**: what is the place that you were given? Look at this place only, even if other places have the same rule. `top` if it is one whole unit of the first level below the state and the rule holds in all of it; `detached` if it is a smaller unit that is an island or has no land connection with the rest of the country, and the rule is made for it by name, not for a list of such places; `other` for everything else.

**`people`**: does anybody live there? `yes` or `no`.

- `yes`: somebody has a home there (`civilians` in part A), or families live there, even if only as long as one of them works there. A school is enough.
- `no`: a source says that the place is uninhabited, or it names only soldiers, scientists, rangers or crews who take turns.
- No source says anything about it: `unknown`.

## Sources

1. Use the newest source that speaks about the day of the edition, not the most famous one. Where two sources disagree, the one whose observation is later wins (a newer article that only mentions the fact in passing has not observed anything); where both are from the same year, the one that was there or the authority concerned wins over one that repeats others. Name the losing source in `doubt`.
2. Wikipedia is a way in and may be quoted (with the address of the revision you read, `oldid`), but follow its footnote when the fact decides something and the footnote can be opened.
3. An old source is better than none: write its year in `doubt`.

## Result

`facts.csv`: `place,field,value,source_url,quote,doubt`. `place` is the name in `places.csv`, or its number if it has one. And `searches.csv`, see `act`.

## Check

- Every place has exactly one row for `civilians`, `holder`, `claimants`, `line`, `owner`, `zone`, and/or for `rule`, `in_force`, `since`, `unit`, `people`. `act` may have none or several.
- Every quote is on the page that its row names: open each page again with a script and look for the passage.
- `python3 process/4-decide.py --check facts.csv --searches searches.csv` finds no unknown value and no claimant without acts for whom a search is missing.
