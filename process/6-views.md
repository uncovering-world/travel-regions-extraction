# Step 6: find what each state says about each disputed territory

**Changed on 2026-12-31, not tried since.**

A territory is disputed if `facts.csv` names a claimant other than its holder, and `decided.csv` calls it a territory. What the parties say is already in `facts.csv`: for each claimant the land is its own. This step is about all other states.

What a state "really thinks" is not to be found out for every state and every place. Three kinds of lists answer for all states at once; use them completely, and nothing else. A single statement that you happen to meet does not go in: somebody else would meet another.

## 1. Who recognises whom

For every holder and claimant in `facts.csv` that calls itself a state and is not a member of the United Nations, and for every entry of `countries.csv` that another state claims as a whole (North Korea): find a list of all states and their answer. Prefer the authority's own list for "recognises" and compare it with an encyclopaedia's; where they differ, open the state's own statement. If a list contradicts the text around it, the list counts, state by state.

No other member of the United Nations belongs in this table, even if some states do not recognise it. Whoever recognises a member says that it exists, and nothing about how far its land goes: most states that recognise Israel do not count the Golan Heights to it.

`recognition.csv`: `entity,state,answer,since,source_url,quote,doubt`, one row for each member of the United Nations and each entity. `answer`:

- `recognises`: the latest word of the state is that the entity is a state;
- `withdrew`: it recognised it and took that back. Breaking off diplomatic relations takes nothing back;
- `no`: a list that claims to be complete does not have it among those that recognise. If the only complete list names those that do not recognise it, turn this round: `no` for those it names, `recognises` for all others.

## 2. How states voted

For every disputed territory: find the latest resolution of the General Assembly of the United Nations that was put to a recorded vote and whose title names the territory together with the state it belongs to, or calls it that state's. If no title does, take the latest whose text speaks of the dispute over this land itself and says whose the land is, or that the dispute takes nothing from that state's territory (Belize: A/RES/35/20 of 1980); put the sentence into `doubt`. The vote of a former member goes to the state that continued the same membership (the USSR's to Russia, that of the Federal Republic of Germany to Germany) and to no other. Negotiations, decolonisation or "territorial integrity" in general say nothing. Take the vote of every member from the record of the United Nations.

If the newest vote cannot be opened, take the newest that can, and write into `doubt` which one is missing. A title that names two places counts for both. A title that names a wider piece of disputed land, or "the occupied territories" of a state, counts for every territory that lies in it and that this state claims; say so in `doubt`.

`votes.csv`: `place,resolution,date,owner,state,vote,source_url,doubt`. `owner` is the state that the title or the text names, as a code; `vote` is `yes`, `no`, `abstained` or `absent`. If there is no such resolution, no rows: write the place into `no_vote.csv` (`place,searched`).

## 3. What states say, where two complete lists tell it

For a disputed territory about which somebody has collected the words of **every** member of the United Nations (Taiwan: the Lowy Institute's "Five One-Chinas" and Wikipedia's "International recognition of Taiwan"): take two such lists, made by different people. A state counts as saying whose the land is only if both lists have it so. "Takes note of", "acknowledges" and "respects" another state's claim do not say it; "is a part of" does.

Where the two differ, open the state's own latest text (a joint statement of two governments is the text of both). If its words say whose the land is, it counts; if they only name a policy ("one China"), it does not. An account of the talks that only a party to the dispute published does not count.

If there is only one such list, or none (Kashmir, on 2026-12-31), no rows: write the place into `no_list.csv` (`place,searched`).

`stated.csv`: `place,state,country,source_url,quote,second_source,doubt`. `country` is the code of the state that the land is said to belong to.

## What becomes of it

The script of step 8 decides, the first that applies:

1. a party: the land is its own;
2. a state with a row in `stated.csv`: the country it names;
3. a state that recognises the entity which holds the territory and is no member of the United Nations, or whose own entry in `countries.csv` the territory is: the entity's;
4. a state that does not recognise that entity, if the entity has no code in `countries.csv` and exactly one other state claims the territory: that state's;
5. a state that does not recognise the only claimant beside the holder, if this claimant has no code in `countries.csv`: the holder's;
6. a state that voted yes: the owner that the resolution names;
7. otherwise unknown. Unknown stays unknown: it does not mean the holder's.

## Check

- `recognition.csv` has the same number of rows for each entity, and no state twice.
- No state stands in `stated.csv` twice for one place, and none that recognises an entity gives the entity's land to another there.
- For each vote, the numbers of yes, no and abstained are those that the United Nations gives.
