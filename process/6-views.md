# Step 6: find what each state says about each disputed territory

**Not tested yet.**

A territory is disputed if `facts.csv` names a claimant other than its holder, and `decided.csv` calls it a territory. A territory by an entry rule that nobody claims by itself, inside a country that somebody claims as a whole, is seen by every state as that country is; the script does this, you write nothing for it. What the parties say is already in `facts.csv`: for each claimant the land is its own. This step is about all other states.

What a state "really thinks" is not to be found out for every state and every place. Two kinds of lists answer for all states at once; use them completely, and nothing else. A single statement that you happen to meet does not go in: somebody else would meet another.

## 1. Who recognises whom

For every holder and claimant in `facts.csv` that calls itself a state and is not a member of the United Nations, and for every entry of `countries.csv` that another state claims as a whole (North Korea): find a list of all states and their answer. Prefer the authority's own list for "recognises" and compare it with an encyclopaedia's; where they differ, open the state's own statement. If a list contradicts the text around it, the list counts, state by state.

No other member of the United Nations belongs in this table, even if some states do not recognise it. Whoever recognises a member says that it exists, and nothing about how far its land goes: most states that recognise Israel do not count the Golan Heights to it.

`recognition.csv`: `entity,state,answer,since,source_url,quote,doubt`, one row for each member of the United Nations and each entity. `answer`:

- `recognises`: the latest word of the state is that the entity is a state;
- `withdrew`: it recognised it and took that back. Breaking off diplomatic relations takes nothing back;
- `no`: a list that claims to be complete does not have it among those that recognise. If the only complete list names those that do not recognise it, turn this round: `no` for those it names, `recognises` for all others.

## 2. How states voted

For every disputed territory: find the latest resolution of the General Assembly of the United Nations that was put to a recorded vote and whose title names the territory together with the state it belongs to, or calls it that state's. Take the vote of every member from the record of the United Nations.

If the newest vote cannot be opened, take the newest that can, and write into `doubt` which one is missing. A title that names two places counts for both. A title that names a wider piece of disputed land, or "the occupied territories" of a state, counts for every territory that lies in it and that this state claims; say so in `doubt`.

`votes.csv`: `place,resolution,date,owner,state,vote,source_url,doubt`. `owner` is the state that the title names, as a code; `vote` is `yes`, `no`, `abstained` or `absent`. If there is no such resolution, no rows: write the place into `no_vote.csv` (`place,searched`).

## What becomes of it

The script of step 8 decides, the first that applies:

1. a party: the land is its own;
2. a state that recognises the entity which holds the territory and is no member of the United Nations, or whose own entry in `countries.csv` the territory is: the entity's;
3. a state that does not recognise that entity, if the entity has no code in `countries.csv` and exactly one other state claims the territory: that state's;
4. a state that does not recognise the only claimant beside the holder, if this claimant has no code in `countries.csv`: the holder's;
5. a state that voted yes: the owner that the title names;
6. otherwise unknown. Unknown stays unknown: it does not mean the holder's.

## Check

- `recognition.csv` has the same number of rows for each entity, and no state twice.
- For each vote, the numbers of yes, no and abstained are those that the United Nations gives.
