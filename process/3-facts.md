# Step 3: find the facts about each place

What the answers are used for stands in [rules.md](rules.md). Do not open it, nor `4-decide.py`, while you do this step: answer without knowing the result.

**Under test** (`experiments/rule-agreement` in the project): the wording changes where two people who followed it came to different results.

For each row of `places.csv` answer the questions below. Places whose status is `settled` need them too: it shows whether the claims have really ended.

"Today", "this year" and "the last ten years" or "months" are counted from the day of the edition, not from the day on which you read.

## Whose land

Write one row for each place and field.

**Which land?** The place is the land that the claimants' own words describe, not what its short name in `places.csv` happens to mean elsewhere. If their words name it only as a town or a district inside a wider claim, the place is the land of the wider claim, and all questions, that about its edge too, are about that land; say in `doubt` what land you answered for. Where a name fits several pieces of land, the point given in `places.csv` decides which is meant. If one row names several pieces that do not hang together, give each piece a row of its own.

**A cut must not change an answer.** This paragraph is for land that somebody other than its holder claims, that its holder does not claim, or that is a `zone` or has an `owner`; if only the holder claims the place and it is neither, answer for the place alone. Land hangs together if it touches by land; the islands that the claimant names as one group hang together too, other islands do not. If other land with the same `holder`, `claimants`, `zone` and `owner` hangs together with the place, whether `places.csv` has it as another row or leaves it out, answer `civilians`, `front`, `unsettled`, `stated` and later `area_km2` for all of it as one piece and give each row of it the same answer (only `front` may differ: it says itself how far it reaches); name the rows in `doubt`. The same for `act`: an act about any part of the piece, or about all of it, is an act for each of its rows. So look at `places.csv` for such rows before you answer these, also at rows that are not yours: an empty valley or glacier beside villages of the same piece gets `yes`. `3-check.py` lists the rows that may belong together and have different answers. A district, a province or a valley cut out of a larger claim by its name is not judged for itself.

**`civilians`**: does anybody live there on the day of the edition? `yes` or `no`.

- `yes`: a census, an official count or a report by someone who was there names residents, or a village that is lived in, in the last ten years (the year of the count or of the visit, not that of the page).
- A source older than ten years, if nothing newer speaks of residents and nothing later says that they left or that nobody lives there: `yes`, with the year in `doubt`.
- `yes` too: families live there, even if only as long as one of them works there. A school, houses for families or a spouse who came along are enough. But if a dated source says that only employees live there, it wins over a page without a date that names families, and over a census that only counts heads.
- `no`: a source says that the place is uninhabited, abandoned or under water; or it names only people who are there without a family for their work: soldiers, police, scientists, rangers, lighthouse keepers, crews and workers on shifts, however long they stay.
- To live there is to have one's home there through the year. Pastures, huts and fishing camps to which people come for a season only are `no`. Monks and hermits live where they stay.
- Living there without a permission of the holder, or as a settler of one side, is living there. One family is enough, also if the place is long and empty otherwise.
- People who fled or were driven out and cannot go back do not live there, also if their houses stand; those who have come back do.
- No source says anything about it: `unknown`, after two searches for residents (families, a village, farms, evictions), at least one of them in the language of the country; write them into `searches.csv` with `civilians` in the column `who`. Do not conclude `no` from silence, nor from what the land must be like: `no` needs a source that says it.

**`holder`**: who runs it? The state or authority whose police, soldiers, border guards or officials are on the land; if nobody is there, the one that last sent its officials or ships to enforce its rule. Code of ISO 3166-1 (two letters). An authority without a code by its usual English name written as one word, with underscores for spaces (`Northern_Cyprus`), the same in every row; the Sahrawi Republic is `EH`.

- Peacekeepers and observers sent by an international organisation are not a holder. If they decide who may enter a zone, its holder is `none`, also if a state administers single villages in it; name that state in `doubt`.
- Where an authority has officials and police of its own who run daily life, it is the holder, also if soldiers of another state guard the land with its consent.
- Two of them, each in a part of its own: if you can say where the one part ends and the other begins (a line of control, a river, a treaty line, islands named one by one, also a front as it runs on the day of the edition), these are two places. Give each its own row in `places.csv`, with the holder in brackets behind the name, and answer for each. If you cannot, write `split` and name the parts in `doubt`, also if one part is only a few farms. A pass, a line or a zone that each side runs up to the middle or up to where the other side stands is always `split`, also if its middle is marked.
- But the land stays one place if its holders have an agreement, which none of them has ended, that it is one territorial unit or that sharing its administration does not divide it, and none of them has made its part its own: by a law or decree in force, or by running it as a state of its own. Then `holder` is the party whose country the rest of the land belongs to; quote the agreement, and name the other holders in `doubt`. Look for a newer law or an end of the agreement before you use this.
- An armed group that fights the government of its own state and does not call its land a state of its own is not an authority, also if it has set up a government for the whole state: its land is held by the state. Name the group in `doubt`.
- Two of them in the same part, or nobody ever: `none`. Nobody is there and both have sent ships, patrols or officials within the last ten years, and no source says that one turned the other away: `none` too. If one turned the other away, it is the holder; so it is if only it has come in these ten years; if neither has, the one that came last. A state that says that the land is not its own and has nobody there is no holder. Two states that take turns by an agreement run the land together: `none`, and see `zone`. You found no source that says who is there: `unknown`.

**`claimants`**: every state or authority whose government says that the land, or a part of it, is its own. The holder is among them only if it says so itself: some states run land that they do not claim. If the holder says that it does not claim the land, quote that in `doubt`, with its address; it decides whose land the place is drawn with. Codes in alphabetical order, separated by spaces; `none` only if a source says that nobody claims it. You found nothing about it: `unknown`.

- To claim means to say "this is our territory". Owning a road or a building there is not a claim. Nor is a protest against what the other side does there, a demand that it leave, a word like "colonial", or a border left out of a map, if it does not say whose the land is; the word "disputed" alone does not say it. One statement is enough to make a claimant, if it is of a kind that counts as an `act` (see below) and covers this land.
- A province or a member state of a federation is not an authority of its own; what it says counts as said by its state only if the state says it too. An authority that calls itself an independent state is one, as long as it runs some land; a government in exile that runs none is not.
- A resolution that binds nobody, a bill not yet adopted, or a plan or call to annex the land is no claim: it says that the land is not yet its own.
- If a treaty in force has divided the place, each side is a claimant of its own part only.
- Before you leave out a state that `places.csv` or your source names as a claimant, now or earlier, look for the act that ended its claim. If you find none, it is a claimant, and its acts are asked for below like those of every other.
- A claim ends only by an act in force: a treaty, a judgment about whose the land is that the claimant accepts, or a change of the claimant's own constitution or law. The treaty must itself say whose the land is or where the border runs there. A joint statement, a treaty that is signed or initialled and not yet in force, and the rules by which a border commission works end nothing. It accepts a judgment if its government says so, signs an agreement to carry it out, or has carried it out. As long as it rejects the judgment or has said nothing, it stays a claimant; quote in `doubt` what it said. What its government or a politician says does not end it, also if they say that the land is the other's: the state stays a claimant, and such a statement is no `act`. Nor do maps, logos or school books on which the claimant leaves the land out; and acts of an earlier government count like those of the present one.
- A judgment or treaty of the last months may not be in reference works yet: look for the newest news on the dispute before you answer.

**`act`**: for each claimant except a sole holder (if `holder` is `split`, `none` or `unknown`: for every claimant): when did it last say so officially? One row for each act, `value` = code and day, for instance `XX 2020-05-17` (`2020-05` or `2020` if the source gives no more). Find two acts in two different calendar years among the last ten years, this year counted; then stop. In each source start with the newest and go back. Look in this order, and stop as soon as you have two years:

  1. the encyclopaedia's articles on the place and on the dispute: open every footnote of the last ten years that reports what the claimant's government did or said (no search needed);
  2. a search with the name of the place and the claimant's foreign ministry;
  3. one with the United Nations or the regional organisation;
  4. one in the claimant's language;
  5. two for the head of state, the government or parliament and the place, one naming the first five of the ten years, one naming the last five.

  Then write the acts that you found.

  Write each of the five searches into `searches.csv` when you make it: `place,who,query,made`; `who` is the claimant, `made` is `yes`, or `no` if the search engine refused or you left it out. Without all five, "no act found" is not an answer: the claim would look given up although nobody looked. Rows with `no` are made up before step 4.

- An act is: a law, decree or official map issued in that year; an application, written pleading or hearing before an international court, each in its year; a letter, note or speech to another state or an international organisation; a statement or press release of the head of state, the government, any ministry or government agency speaking for it, or a resolution of parliament. The words of a minister, a spokesperson of the government or a ministry, an embassy or an ambassador in office count wherever they were said, also in an interview. The words of a single member or the speaker of parliament, a governor or a party do not. A draft that was not adopted is none, nor is a word of somebody not yet in office, nor a document that does not show its year. A paper about several years counts for the year in which it was written; the day on which a catalogue entry was changed is not the day of the map. Words that a newspaper gives without telling who said them are none.
- It names the place; or it names a wider piece of land and says that this is the claimant's own or that its bounds are such and such, and a law, an official map or an earlier statement of the claimant, of whatever year, shows that the place lies in this wider land. Quote the act, and give the law or map with its address in `doubt`. So, for a claim that stands in the claimant's constitution or law, a statement in which the government upholds those bounds is an act for every place inside them. If the claimant's law or official map has the land as its own, a statement that the other side occupies it is an act too: it says that the claim stands. The words must say whose the land is: "ours", "our sovereignty", "occupied", "we are one of the states that claim it". A name such as "the dependency" alone does not. A protest against a road, a visit or an arrest there that does not say it is none. Words that only promise to protect the state, its unity or its independence, without saying what land it has, are none. Official talks with the other side about whose the place is, which the report names, are an act of both, in the year in which they were held. A statement that the border runs along a line which leaves the place on the claimant's side says whose the place is: it is an act, also if it names the line and not the place; so are talks if the report gives this as the claimant's position. Talks "about the border" of which no more is told are none. To appoint a body or an envoy whose task is to get the land back is an act of whoever appoints them. A note or protest of which only the subject is reported, not that the claimant called the land its own, is none. An act about the sea beside it, or about another place, is none, for instance land that the claimant wants in exchange. So is a remark that the government itself called personal.

**The edge** is asked in three questions, `front`, `unsettled` and `stated`. Each has a row of its own with its own source. Answer each for itself, also if another one seems to settle the matter. `front` and `unsettled` ask whether something is reported or said: if you searched and found nothing of it, the answer is `no`. `stated` is `unknown` only if a source names a map or a text that has the line and you could not open it; name it in `doubt`. Look for such a map by its title and year, also in a collection of free pictures and in the treaty's own publication, before you say so. You never draw or guess a line yourself; you look whether somebody has stated one. If `holder` is `split`, the line between the parts counts as part of the edge for `front`; `unsettled` and `stated` ask about the edge of the whole place. If a list joins an island with other land, make the island a place of its own. The places in the examples are invented.

**`front`**: is a front in a war that still goes on part of the edge?

- `no`, whatever else is true: the line has not moved since a ceasefire. Later shots and deaths do not change that as long as both stand where they stood.
- `yes`: otherwise, if a source of the last twelve months reports people killed in fighting between the two sides there. The word of one of the two sides alone is not enough: a neutral body, the other side, or a news agency that does not only repeat it must report them too.
- `no`: nothing of this kind is reported.
- How far it reaches: the front counts for the whole piece of land that lies behind it and hangs together under the same holder and claimants, up to the nearest line that stands still: a state border, a coast between the piece and the front, a ceasefire line, or the border of a first-level unit (of the state that held the land before the war) that one side holds whole. The border of a unit that it holds in part is no such line, nor is an older line that the holder has gone beyond in this war. What lies beyond the line that stands still is a place of its own, with that line as its edge and `front` = `no`.
- *Example for `yes` (invented):* Graustark holds the west of the Orsa valley and Ruritania the east. In the spring of this year a neutral observer mission counted eleven dead in fighting along the trenches between them. The trenches are the eastern edge of the part that Graustark holds.
- *Example for `no` (invented):* Graustark and Ruritania agreed on a ceasefire four years ago. This year observers counted six dead in a clash, but the posts of both stand where they stood on that day.

**`unsettled`**: do both governments say themselves that no border has been agreed on a stretch of the edge, and that they still have to settle where it runs?

- `yes`: both say so. "Both" are the two states or authorities that meet at that stretch. What they say must name the place or a sector of the border in which it lies; of each, the last such statement counts, whatever its year. It is not enough that they negotiate. Signed minutes of a commission of both are words of both, if they say that the border has still to be fixed.
- `no`: not both say so; above all if one of them says that the border is fixed already, by a treaty, by custom or by an old line. That the land is its own is not yet a statement that the border is fixed: it must name the treaty, the custom or the line. If it says in one statement that the matter is still open and that such a line holds, the answer is `no`.
- `no` too: the border is agreed in a text and only not yet marked on the ground.
- `no` too: the place is an island, a rock or a reef; its shore is the edge, and no border has to be agreed there. These last two win over `yes`.
- For every place where two states meet, search for what each government says about this, and write into `doubt` what you found, whatever the answer is.
- *Example for `yes` (invented):* the foreign ministries of Ruritania and Graustark publish a joint statement: the border on the Karsk plateau has never been delimited, and a commission of both will settle where it runs.
- *Example for `no` (invented):* the same two hold talks about the Lomna meadows. Ruritania says that the border there has still to be settled; Graustark says that the treaty of 1902 fixed it along the river.

**`stated`**: is every stretch of the edge, all the way round, stated by somebody?

- `yes`: the place is an island, a rock or a reef: its shore is the edge.
- `yes` too: every stretch of the edge is one of these. Write in `doubt` which stretch is which. For each you have opened a map, or a text that says where the line runs at this place, and the place can be drawn from it in step 5: a text that names the points of the line, or units whose borders are published, is enough; an overview map on which the place is a mark or a thin strip is not. A map of a third publisher that shows both lines and says whose they are will do. So will an open map that anybody can edit, if the line on it, its note or a text that you quote says whose line it is.
  - A line that a claimant states: in a treaty that it invokes, on its official map, by the borders of administrative units that it names, by a river. Its own words, or a source that reports them (Sources 0). A district, a park or a former state that happens to have the name of the place does not tell how far the claim goes.
  - The national outline that each side publishes, if the place is the land that both include. That such maps exist is not enough. If one side has named more than one line, take the one that it stated last.
  - Where the place ends inside disputed land because another holder begins: the line up to which each holds, as a party, a neutral publisher or an open map draws it, if `front` is `no` there. Look for a map or a dataset before you say that there is none; names of towns are no line.
  - A state border that nobody disputes, or a coast.
- `no`: everything else, for instance if sources give only a name, a direction or a size.
- If the holder does not claim the land, or nobody does, ask the same of whoever states the edge.
- *Example for `yes` (invented):* Ruritania claims the districts of Upper and Lower Lomna, which Graustark holds, and names both in its law. Their borders are on Graustark's official map; on the fourth side the edge is a state border that nobody disputes.
- *Example for `no` (invented):* newspapers write that Ruritania claims "about 300 km² of pasture north of the town of Karsk". No law, map or statement says where this land ends.

**`owner`**: only if the holder runs the land under a lease or a treaty and says itself that it belongs to another state: the code of that state. Otherwise `-`. Land leased together with a town is one place with the town.

**`zone`**: `yes` if an agreement or a resolution of the United Nations, in force today, makes this land a zone in which neither side's ordinary rule applies: it has an administration of its own or of both, together or in turns, or peacekeepers or an agreement decide who may enter. Otherwise `no`. Land from which only soldiers or arms are kept out, while one state's officials, police and laws stay, is `no`, also if it is called demilitarised or a buffer zone.

`owner` and `zone` with the answer that there is nothing (`-`, `no`) need no quote: write in `doubt` where you looked.

## Sources

0. A fact needs one source that says it itself: the authority concerned, the text of the rule, somebody who was there, or a publisher that names where it has it from. The article of a newspaper, a magazine or a news agency counts as such a publisher if it has a day and names its author or editor, also in a travel magazine; a site of travel tips does not. A page that anybody can edit, without a footnote for the sentence, a forum or a travel agent's page is not enough for `rule`, `who`, `in_force`, `civilians` or `act`: look for a better one, and if there is none, write `unknown` and the weak source in `doubt`.

1. Use the newest source that speaks about the day of the edition, not the most famous one. Where two sources disagree, the one whose observation is later wins (a newer article that only mentions the fact in passing has not observed anything); where both are from the same year, the one that was there or the authority concerned wins over one that repeats others. Name the losing source in `doubt`.
2. Wikipedia is a way in and may be quoted (with the address of the revision you read, `oldid`), but follow its footnote when the fact decides something and the footnote can be opened.
3. An old source is better than none: write its year in `doubt`.

## When you have finished

Two people do this step for every place, without knowing each other's answers. [3-settle.md](3-settle.md) says how their tables become one. Do not read it before you have finished if you are one of the two.

## Result

`facts.csv`: `place,field,value,source_url,quote,doubt`. `place` is the name in `places.csv`, or its number if it has one. And `searches.csv`, see `act`.

## Check

- Every place has exactly one row for `civilians`, `holder`, `claimants`, `front`, `unsettled`, `stated`, `owner`, `zone`. `act` may have none or several. The fields `drawn` and `area_km2` are not yours: step 5 writes them.
- Every quote is on the page that its row names: open each page again with a script and look for the passage.
- Every one of your places is in `facts.csv`: the script does not know which were yours.
- `python3 process/3-check.py facts.csv --searches searches.csv` finds no unknown value and no claimant without acts for whom a search is missing.
