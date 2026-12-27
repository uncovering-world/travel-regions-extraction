# Does it matter which places two runs disagree on?

## Question

The owner noted on 2026-12-27: divide the places by how much it matters that two runs agree; the most important must agree, for the less important (little is known about them, for instance) a difference counts less. Assumes nothing adopted; the condition of 95% (D094) stands until the owner changes it.

1. Can the importance of a place be told by a sign that is seen before anybody answers a question about it, and that does not depend on the answers?
2. How do the differences of runs 1 to 3 and of round 9 spread over such classes?

Related: D094, D099, [from-nothing](../from-nothing/README.md), [rule-agreement](../rule-agreement/README.md), issue [#31](https://github.com/uncovering-world/travel-regions-extraction/issues/31).

## The classes, fixed before the count

Written down on 2026-12-27 after seeing the figures of residents and languages for each place, and before counting any agreement by class.

| Class | A place is in it if | What a mistake does to a traveller |
|---|---|---|
| 1, large or widely known | at least 100,000 residents, **or** an article in at least 50 language editions of Wikipedia | very many see it: the count of visited places changes for them, or a well-known dispute is missing from the map |
| 2, small but known | not 1, and at least 1,000 residents, or articles in at least 20 languages | those who went there on purpose see it |
| 3, tiny or hardly known | everything else | almost nobody sees it |

- Residents: the newest figure in Wikidata (P1082). Languages: Wikipedia editions with an article about this land (Wikidata sitelinks).
- The article must be about the land itself or about the authority on it, not about a river, a border or a dispute beside it; if there are several, the one with the most languages counts. No article: 0 languages.
- Unknown residents never lower a class: then the languages decide alone. If a place is a part of a named unit (the Russian-held part of an oblast), the unit's figures count.
- "Little information" (D099) is no class: it is a result of the search, so it cannot tell beforehand what matters.

## What would change our mind

- If the classes come out differently for many places when the thresholds are halved or doubled, the sign is too weak to carry a condition.
- If class 1 has fewer than about 60 places, a share of 95% cannot be shown for it in one run.
- If the differences lie in class 1 as often as elsewhere, the division does not help.

## Status

Planned.
