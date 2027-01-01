# Step 2: find the places whose status is not ordinary

**Changed on 2027-01-01 (the lists are named now and fetched by a script), not tried since.**

You start from `countries.csv` alone. The result is a list of all places in the world, on land, for which "whose is it, and who lets you in?" has no ordinary answer on the day of the edition.

## What counts as a place

A piece of land counts if at least one of these is true:

1. Two states or authorities say that it is theirs, or one says so about land that another runs. An authority that calls itself a state counts like a state, as long as it runs some land. Land that a state holds by force although it does not say that it is its own counts too, if the state it was taken from wants it back.
2. A state runs it under a lease or a treaty, and both sides say that it belongs to the other: it decides who may enter. A base on which the host's own law and officers still decide who may enter the country does not count.
3. An agreement or a resolution of the United Nations makes it a zone where neither side's ordinary rule applies: a buffer zone, a neutral zone, land that two states run together. Land that one state runs as usual, but may not fortify or enter with soldiers, does not count.
4. No state says that it is theirs.
5. Two states meet there and have not agreed where the border runs on that stretch. The place is the land between their two lines.

Also list a place for which one of 1 to 5 was true and was settled within the last ten years by an agreement or judgment in force; its `status` is `settled`. If one side rejects the agreement or judgment, or the claim only fell silent, the status is `now`.

Leave out:

- an entry of `countries.csv` as a whole, unless 1 is true for all of its land (then list it, even if the claim looks like a formality: step 3 finds out whether it is kept up); a member of the United Nations that only some states do not recognise is not such a case;
- sea and seabed, and reefs that are never above water at high tide, unless a state has built on them;
- a dispute inside one country between its own parts;
- a claim that no government makes, only a party, a movement or a person; land held by an armed movement that does not call itself a state;
- single buildings, embassies and airports.

Land for which a treaty in force sets all claims aside is one place, whatever the claims overlap.

**One place or several?** Land with the same holder and the same claimants is one place if it hangs together or is one group of islands. Where the holder or the claimants change, a new place begins. (One exception, for land that its holders have agreed to treat as one unit: see *Which land* in step 3.) If there is an edition before this one, keep its division: do not join or split its territories unless a fact about them has changed. Without one, a different division of land with the same holder and the same claimants is no error, because every point of view shows both the same, and step 3 answers for the whole piece. Still, do not cut it by provinces or districts only because a list has one row for each. No two places overlap: if you know lists that cut the same land differently, take one cut and name the other in `doubt`. A part for which 6 is true is a place of its own, also inside another place, and the larger place is then the rest without it.

A part of an entry of `countries.csv` with the same holder and the same claimants as the entry itself is no place of its own for 1 to 5, wherever it lies: whoever's side one takes, it goes with the entry.

Of an entry of `countries.csv`, list the parts for which something above is true, not the rest that remains. If the places together take in all land of an entry, the entry itself has no territory left; that is no error.

## How to search

You do not look for disputes yourself: others keep lists of them. You take these lists, always the same ones, and judge each of their rows.

1. `python3 process/2-lists.py --day <the day>` fetches the lists as they stood on the day of the edition and writes `lists.csv` and `rows.csv`, one row for each entry: the encyclopaedia's lists of territorial disputes, of military occupations, of states with limited recognition, of leases, of demilitarized zones, of condominia and of unclaimed land, and the disputed areas of Natural Earth. If it says that a page has been rebuilt, take the entries of that page by hand, and say so in the report. Add no list of your own.
2. Go through every row of `rows.csv`. A row that names several places, each with its own location, gives several places; a row that names none ("several islands in the river") gives one. The same place in several lists is one place. Each row ends either in `places.csv` or in `left_out.csv` with the reason. Many rows are old or settled long ago, and a list may be wrong: a row is no proof that the land is disputed today, only the order to look.
3. For every place that you now have, open one page about it and look whether parts of it have another holder or other claimants, and whether it names similar places nearby that you do not have.

4. A dispute of the last months may be missing in every list. Make three searches for the year of the edition: for land that a state annexed or occupied, for a border treaty or judgment that came into force, and for a land that declared itself a state or was recognised as one. A place found so has `news` in `found_in`.

Stop when every row is accounted for: `python3 process/2-lists.py --check` counts them.

## Result

- `places.csv`: `name,lat,lon,questions,parties,status,found_in,source_url,doubt`. `name` is the usual English name; `lat`, `lon` a point inside, from a source; if no source gives one, the nearest place that has one, and say so in `doubt`; never leave it empty; `questions` the numbers above that are true, separated by spaces; `parties` the states or authorities concerned, ISO 3166-1 alpha-2 codes where they have one, the holder first, separated by spaces; `status` is `now` or `settled`; `found_in` the rows that it comes from, as `list:row`, separated by spaces (`disputes:42 natural_earth:72`); `parts` for a place that you found under 3, `news` under 4.
- `left_out.csv`: `list,row,reason`.
- `lists.csv` and `rows.csv`, as the script wrote them.

## Check

- `python3 process/2-lists.py --check` ends without an error: every row of every list is used in `places.csv` or stands in `left_out.csv`.
- No two places have the same name, or lie within one kilometre of each other, unless you can say how they differ.
