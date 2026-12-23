# Step 2: find the places whose status is not ordinary

**Under test** (`experiments/rule-agreement` in the project): the wording changes where two people who followed it came to different results.

You start from nothing. The result is a list of all places in the world, on land, for which "which country is this, and who lets you in?" has no ordinary answer today.

## What counts as a place

A piece of land counts if at least one of these is true today:

1. a state other than the one that runs it claims it, or a part of it;
2. it is run by an authority that calls itself a state and that some states do not recognise as one;
3. it is held by a state against the will of the state that it was taken from;
4. a state runs it under a lease or a treaty, while both sides agree that it belongs to the other;
5. a zone there has a regime of its own, which is neither side's ordinary territory: a buffer zone, a demilitarised zone, a neutral zone, land run by two states together;
6. no state claims it;
7. two states meet there and have no agreed border on that stretch, or disagree on where it runs;
8. foreigners enter this part of a country under another rule than the rest of the country: its own visa, permit or visa-free entry, laid down for this part by name.

Also list a place where one of 1 to 7 was true and was settled within the last ten years; mark it `settled`.

Leave out: sea and seabed without land; a dispute inside one country between its own provinces; a claim made only by a party, a movement or a person and by no government; a single border crossing, airport, building or embassy.

One place is one piece of land with one answer. Where parts of it are run by different parties, or are claimed by different parties, each part is a place of its own. Islands that the same parties dispute as one group are one place.

## How to search

1. Find lists made by others. You need for the questions 1 to 7 at least two that were made independently of each other, one of them a dataset with map features if there is one; and for question 8 at least one that goes through the countries of the world. Choose lists that cover the whole world, name their sources and were updated within the last two years; note why you chose them.
2. Go through every row of every list. Each row ends either as a place in your result or in the table of rows left out, with the reason. No row is dropped silently. Use a script for the reading; judge the rows yourself.
3. Then look for what lists miss: search once for each of the questions 2 to 6 for a list of that kind alone.
4. Stop when every row of every list is accounted for.

Nothing from memory: a place enters only from a page or file you opened.

## Result

- `places.csv`: `name,lat,lon,questions,parties,status,found_in,source_url`. `name` is the usual English name; `lat`, `lon` a point inside, from a source; `questions` the numbers above that are true; `parties` the states or authorities concerned, ISO 3166-1 alpha-2 codes where they have one; `status` is `now` or `settled`; `found_in` the lists that have it.
- `left_out.csv`: `list,row,reason`.
- `lists.csv`: `list,url,version,rows,why_chosen`.
