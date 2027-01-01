# Can a government end its own claim by saying so?

Written on 2027-01-01, before the trial. Two changes of the rules on claims came up after stage B of [run 5](../from-nothing/README.md#stage-b-2027-01-01-passed-by-its-condition-with-two-findings-that-the-condition-did-not-ask-about). The owner wants a proposal tried and scored by our criteria before it is put to them. Nothing here is adopted.

**Change 1.** A claim also ends when the claimant's head of state, head of government or foreign minister officially says that the land is not its own ([page.md](page.md)). It comes back only after new claims in two different years. Today only an act in force ends a claim.

**Change 2.** Statements are looked for only on land that holds places of the consumer; the rest is taken as the ready lists have it.

## Change 2: dropped after a look at the numbers

Counted on the 252 places of run 5 and the consumer's catalogue, without new reading.

- **It saves less than was thought.** Before outlines exist, only the distance from a land's point to the nearest place is known. Within 30 km there are 97 of the 252 lands, within 100 km 172. But of our 34 disputed territories with places eleven have all of theirs more than 30 km from any such point, Western Sahara 241 km. So a cut by distance either misses land that counts or keeps most of the work. The "40 to 50 lands" said before held only if one knew beforehand which land holds a place.
- **It adds work elsewhere.** 84 lands that the list has as ongoing come out as undisputed by the rule in force. Most would become territories without having been looked at, and each needs an outline in step 5 or a reason for having none.
- **The saving is not needed.** The consumer allows a yearly edition a tenth of a week's limit. Stage B from nothing cost 76 million weighted tokens, by our own rate about 6% of a week, by that of the session that keeps the limits about 2%.

## Change 1: the trial

**Input:** [claims.csv](inputs/claims.csv), 78 pairs of a land and a claimant out of run 5. Lot 1: 43 pairs on land that holds places or may hold some. Lot 2: the other 35 whose last known claim is older than 2025, for which a waiver is likeliest to be met. The rest, claims of 2025 and 2026 on land without places, are not tried.

**Method:** two readers for each lot, one Claude Opus 5.6, one Claude Sonnet, who are not told of each other, nor of what is expected or why it is asked. Nobody settles; differences are traced afterwards by the sources.

**Scored by our criteria.** The change is worth proposing only if all hold:

| Criterion | Passed if |
|---|---|
| Right answers on land with places | every claim that the change ends is one that no source read shows as upheld today, and no claim of the 34 territories ends that the claimant upheld in 2025 or 2026 |
| The same answer from independent readers | in lot 1 they differ on at most two of 43, in lot 2 on at most two of 35 |
| No coming and going | no case `taken back` within the last ten years among those that would have ended |
| Cost | at most 10 million weighted tokens for the four readers; a yearly edition would need about half |
| Common sense | Karabakh ends; whatever else changes can be told in one sentence to somebody who knows the place |
