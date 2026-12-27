# Step 3, second half: from two readers' tables to one

One person overlooks things: a statement, a map, a newer law. So two people do step 3 for every place, and neither knows what the other answers. A third settles what they do not agree on, and only that. The result of step 3 is that of the three together.

## Before

The two have finished, and `3-check.py` finds nothing in either table. Nobody has opened `rules.md` or `4-decide.py`. The third is neither of the two.

```bash
python3 process/3-join.py one/facts.csv two/facts.csv --day <the day>
```

This writes `agreed.csv`, the answers that are the same, and `open.csv`, the others side by side with their sources, quotes and doubts. Two readers may have found other acts of a claimant; that is open only if one has acts in two years and the other has not.

## What the third does

Read [3-facts.md](3-facts.md) first. Then take the places of `open.csv` one after the other.

1. **The rows first.** If only one of the two has a row for a part of a place, decide by the words of `holder` whether it is a place of its own. If it is, its answers are settled like the others; if not, write `drop` as the value of each of its fields. If the parts are right and the row of the whole is not, `drop` the whole.
2. **Open both sources** and look for both quotes. An answer whose quote is not there, or does not say what the answer says, falls.
3. **One found something, the other did not:** what was found counts, if it meets the words of the page. That is the most frequent case.
4. **Both found something, and it says different things:** *Sources*, 1, in 3-facts.md says which one wins.
5. **Both have the same facts and read the page differently:** take the reading that is nearest to the words of the page, and write the words into `defects.md`: they have to be mended.
6. **Neither holds:** search yourself, as the page says for this field.
7. **Look at what hangs on it.** If you change `holder` or `claimants` of a place, the acts of a new claimant are asked for too. If `rule` changes, so do `who`, `in_force`, `since` and `unit`, whether they are open or not.

Settle what is open and leave the rest: an answer that both gave is not asked again. If it is plainly wrong all the same, do not change it; write it into `defects.md`.

## Result

`settled.csv`, with the columns of `facts.csv`: one row for each row of `open.csv`; for `act` one row for each act that counts, or one row `none`. `doubt` says in a few words why: `found by the first only`, `later observation`, `words: ...`, `own search`. Your own searches go into `searches.csv`, together with those of the two.

```bash
python3 process/3-join.py one/facts.csv two/facts.csv --day <the day> --settled settled.csv
python3 process/3-check.py facts.csv --searches searches.csv
```

The first writes `facts.csv`, with which step 4 goes on.
