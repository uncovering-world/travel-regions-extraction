# Step 7: names and countries

**Not tested yet.**

One row in `names.csv` for each entry of `countries.csv` and each place that `decided.csv` calls a territory: `territory,name,country,source_url,doubt`. `territory` is the code, or the place's name as in `places.csv`.

**`name`**: what a reader calls the land.

- An entry of `countries.csv`: the English name of the code in the Unicode Consortium's list of territory names (CLDR), latest release. If the list has a short form that is a word, the short form; not if it is only initials ("UK") or leaves out a part of a double name.
- Any other territory: the title of the article about the land, not about the dispute, in the English encyclopaedia with the most articles. If there is no such article, or it is about more land, about a part of it or about a town in it, the name in `places.csv`.
- Two territories never have the same name: add in brackets what tells them apart, for instance who holds each.
- A title that says whose the land is ("occupied", "liberated") is not taken: use the name in `places.csv`.

An entry whose land is all in other territories needs no row.

**`country`**: the code of the state that the land belongs to, if nobody disputes it.

- An entry that is a state: its own code.
- An entry that is a dependent or integral part of a state: that state's code; the standard's own page of the entry says it, else an encyclopaedia's list of dependent territories. A state's crown or realm is written as that state.
- A territory with an entry rule of its own: its state's code.
- Land leased or run by treaty (`owner` in `facts.csv`): the owner's code.
- Disputed, claimed by nobody, or a zone of its own: `none`. An entry whose only claim is not kept up is not disputed. The names of holder and claimants say the rest.

## Check

- Every territory has its row; no name is there twice; every `country` is a code of `countries.csv` or `none`.
