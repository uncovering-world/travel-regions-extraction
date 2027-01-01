# Has the claimant itself said that the land is not its own?

Each row of `claims.csv` is a piece of land, a state that claims it (or once did), who runs it, and the last claim known to us. For each row one question: **after its last claim, has the claimant's government itself said that the land is the other's?**

## What counts

Answer `yes` if all of this holds:

1. **Who:** the head of state, the head of government or the foreign minister, in office on that day, or a text that the government or the foreign ministry issued in its own name.
2. **What:** the words say that the land belongs to the other state, is not the speaker's own, or that the state has no claim to it or gives its claim up. They name the land, or a wider land or an area that plainly takes it in.
3. **Without a condition.** "We are ready to recognise, if ..." is none.
4. **Afterwards** no government of that state claimed the land again or took the words back.

Answer `no` otherwise. These alone are not enough, and you write them into `note` if you meet them: silence; a map, logo or school book without the land; "we have no plans to claim it"; respect for the other's "territorial integrity" that does not name the land; the other state's existence or order being respected; an agreement to talk; a minister for anything else, a member of parliament or a party; words of the other side about what the claimant said.

If such words were said and the government claimed the land again later, answer `taken back`.

If the last column of `claims.csv` is empty, look at the last ten years. You may find a later claim than the one named there: then only what was said after that counts.

## How to look

For each row: one search for a claim or a waiver of this year or the last, in English or in the language of the claimant, naming the land and the office; then, if anything points to a waiver, open the page and read the words. The encyclopaedia's article on the dispute is a good way in. Stop when a claim of 2025 or 2026 is known and your search shows no waiver. Two searches for a row are enough if they show nothing.

## Result

A table with the columns `land,claimant,answer,day,speaker,quote,source_url,note`, one line for each row. `quote` is copied letter for letter from the page that you opened, in its language; `day` is the day of the words. For `no` the columns from `day` to `source_url` stay empty. `note`: what speaks for the other answer, and which words of this page left you undecided.
