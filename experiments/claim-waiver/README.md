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

## Result of change 1, 2027-01-01

Four readers, 78 pairs, 1.75 million weighted tokens. Tables: [outputs/](outputs/).

| Criterion | Result | |
|---|---|---|
| Right answers on land with places | one claim of the 43 ends, Armenia's to Nagorno-Karabakh; the other 42 stay, among them all of the 34 disputed territories | met |
| The same answer from independent readers | 0 differences of 43 and 0 of 35 | met |
| No coming and going | no case `taken back` | met |
| Cost | 1.75 million of the 10 allowed; about 0.9 for one reader of all 78 | met |
| Common sense | Karabakh is Azerbaijan: its claimant's own prime minister says so. Nothing else changes | met |

The words that end the claim, read in the saved page afterwards: "Yes, we recognized Karabakh as part of Azerbaijan, but we did so only after the top leadership of the Russian Federation publicly stated this twice" (Prime Minister Pashinyan, [Armenpress, 2026-04-01](https://armenpress.am/en/article/1246249)). Both readers found this page, and a second statement of May 2026. Both set aside the words of May 2023, which carry a condition.

**What this does not show**

- 77 of the 78 answers are `no`, so agreement was easy; the trial has one case in which the change does something.
- Most `no` rest on one or two searches and on summaries. For the small lands of lot 2 (Sudan and South Sudan, Mont Blanc, Bhutan) "no waiver" means that none was met.
- Both models come from one maker.
- Hatay stays disputed: both readers found maps, logos or school books without it, and no words of the present government. By the rule of ten years it leaves with the edition of 2028, if Syria does not claim it anew.

**Words to be mended if the change is adopted:** land that a treaty divides (Hans Island, Saint Martin: each side gives up its part only); land that two states own together (Moselle, Pheasant Island); whether a name takes in the districts around it ("Karabakh").
