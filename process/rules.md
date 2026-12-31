# The rules

This page is the one register of the rules (D096). The pages of the steps say how to find the facts and refer to the rules by number; [4-decide.py](4-decide.py) and [8-build.py](8-build.py) apply them. If a page or a script says something else than this page, that is a defect: write it down.

The rules have no exceptions. No rule names a place, and none may be left aside because of its result. Words written `like_this` are fields of [3-facts.md](3-facts.md); how to answer them is told there. In brackets: where the rule comes from in the project's specification and decisions, for whoever wants the reasons; you do not need them for the work.

## What a territory is

1. **The set.** All land of the world, each piece once. A political territory is the largest piece of land for which "whose is it, and who lets you in?" has one answer, whichever state you ask. Where neither answer changes, there is no boundary. (R003, R045, R057)
2. **Countries.** Every entry of ISO 3166-1 is a territory: its land without the parts that the rules below make territories of their own. (R045)
3. **Antarctica** and any other land for which a treaty in force sets all claims aside is one piece, whatever the claims. (R026, D040)

## Whose land: rules for a place of the questions 1 to 5

> **Decided on 2026-12-31 (D104, R076): land with a claim that is kept up is always a territory**, however small, also where nobody lives, where the parties state no edge, and where a front runs through it. Only land without a place of Track Your Regions and without an outline in the sources on our list stays out. **A lease makes no territory** (D105): leased land stays with its owner, and who runs it is stated beside the set. The rules 4, 7, 8 and 9 are rewritten with the next build; they stand here because the present candidate was made by them.

The first that applies decides. Somebody lives there (`civilians` = `yes`) if anybody has a home there through the year and is not kept away from it; the families of people who work there count, people who are there alone for their work do not. The same holds for rule 17. `unknown` counts as nobody.

4. **No edge, no territory.** A place has an edge if somebody states every stretch of it (`stated` = `yes`), no moving front is part of it (`front` is not `yes`), and the two governments do not both say that nothing has been agreed there (`unsettled` is not `yes`; for a `zone` this is not asked, because there the two have agreed about the land itself). A place without an edge, or of which no source has an outline (`drawn` = `no`), is no territory. The project draws no line of its own. (R047, R049, R058)
5. **Zones.** A `zone` is a territory if somebody lives there; otherwise not. (R052)
6. **Unclaimed land.** Land that no state claims is a territory: there is no country that it could be drawn with. (R058)
7. **Leased land.** Land that the `holder` runs for another `owner` is a territory if somebody lives there; otherwise not. (R053)
8. **Parts.** Land under the same holder, with the same claimants and the same standing (zone, lease) that hangs together is judged as one piece: it may stand in several rows, but no cut changes what the rules 4 and 9 say about it. Where several states or authorities each hold a part, each part is a place of its own, with its own facts. If nobody can say where the parts end, the whole is no territory. But land whose holders have agreed to treat it as one unit stays one place. (R048, R072)
9. **Claimed land** is a territory if at least one state or authority other than its holder claims it, that claim is kept up (rule 10), and somebody lives there or one unbroken piece of it measures at least 2,500 km². (R045, R050, R051, R069, R070)
10. **A claim is kept up** if the claimant itself said so officially in at least 2 different calendar years of the last 10, the year of the edition counted. This is asked of every claim, by whichever government the acts were made. (D071, D095)
11. **A claim ends** only by an explicit act in force: a treaty, a judgment that the claimant accepts, or a change of the claimant's own constitution or law. What a government says, draws on a map or leaves out ends nothing; if it stops raising the claim, rule 10 sees to it. (D068, D093)
12. **A part like the whole.** A part of a country's entry, or of a wider place, with the same holder and the same claimants as the whole is no territory of its own. For whole entries the script of step 8 finds such parts. (R045)

## Who may enter: rules for a place of the question 6

> **Decided on 2026-12-30 (D101, R075): an entry rule makes no territory any more.** The rules 13 to 18, 27 (its first half) and 29, question 6 and the script go together with the next build. They stand here because the present candidate was made by them; do not collect anything for them.

A place that the rules 4 to 12 do not make a territory may still become one here. It must meet all of 13 to 17.

13. **What counts as a rule.** A visa, a permit, entry without a visa, a limit of stay, no entry, or a check of passports between the place and the rest of the country, made by the state or the government of that part for the place as a whole. Payments, transit, organised groups, residents of the other side of a border, and permissions of landowners or reserves do not count. "The rest of the country" is what holds in most of its units of the first level; the unit that differs from it is the place, also if it is the one where nothing is needed. (R056)
14. **For whom.** The rule concerns foreigners at large (`who` = `all`), the state's own citizens from elsewhere (`own`), or the citizens of at least 20 listed states. (D098)
15. **Where.** The place is one or more whole units of the first level below the state, or an island, a group of islands or a part without a land connection for which the rule was made alone (`unit` = `top` or `detached`). Border zones, closed towns, lists of places, and districts that are no units of the first level are none. (R056)
16. **How long.** The rule is in force and began before the year of the edition; an unknown beginning is not enough. (R055) In force means: the law as it stands, the page of the authority, or another source that holds (*Sources* in [3-facts.md](3-facts.md)) from the year of the edition or one of the three before has the rule. A place that meets all of 13 to 17 but for which there is only older or weaker evidence is no territory; it stays a special place with the mark "little information". (R073)
17. **Somebody lives there.** Land of which a source says that nobody does (`people` = `no`) becomes no territory by an entry rule; here `unknown` counts as lived in. (R071)
18. **One permission, one territory.** Units in which one and the same permission is valid, or between which one may go on without a new permission or check, are one place. If no source says so, each stands alone. (D097)

## Places that are no territory

19. They stay in the list as special places, with their holder, their claimants and the reason.
20. **Whose land they are drawn with.** The holder's, if it says that the land is its own or if nobody says so; the owner's, if it is leased; the only claimant's, if the holder does not claim it; if several others do, the neighbouring territory that the same ones claim. (R053, R070)

## The country of a territory, and what states say

21. A territory that somebody else claims, a zone and unclaimed land have no country of ours: the set says who holds them and who claims them. Leased land has its owner's country, a territory by an entry rule has its state's. (R052, R053, R058, R067)
22. **Each party** says that its own claim is right. A claim to a whole country is a claim to its parts: a territory by an entry rule that nobody claims by itself is seen by every state as the country it lies in. (R045, R067)
23. **Every other state** is asked in the order of [6-views.md](6-views.md); where nothing is found, the answer is `unknown`, never the holder. (R065, R066)

## The land

24. An outline is a line that the parties state: a claim, a ceasefire or armistice line, a treaty or lease line, a unit of administration that they name, or a shore. The front of a war that goes on is none. The land that the official outlines of both sides include has a stated edge. Where the holder is known but publishes no line, the best line of actual control that has held since a ceasefire, or since the fighting there ended, decides. (R047, D061, D066)
25. Where two outlines overlap or leave a gap, [5-land.md](5-land.md) says who gets the land.

## From one edition to the next

26. An edition describes the world at the end of a year. Between editions only errors are corrected. (R055)
27. A territory whose entry rule was lifted, or whose last residents left, stays for three more years, marked; if nothing came back by then, it goes. (R055) This needs the edition before; the script does not do it yet.
28. A territory of claimed land leaves by the rules 9 to 11 alone: the ten years are its delay. (D093)

## What an edition waits for

29. **Two groups.** Beside the countries the set has territories because of *whose land* it is (rules 3 to 12) and territories only because of *who may enter* (rules 13 to 18). The second group is marked in the set: its `basis` is `entry rule`. Such a territory tells nothing new about whose land it is; what states say of it follows rule 22. (R074)
30. **Whose land it is comes first.** An edition is released only when people who start from nothing, by these pages, get the same answers to "who runs it" and "who claims it" for the land where Track Your Regions has places, and the same answers of the states. How many differences are allowed is written down before the check. It does not wait for the second group: rules about entry are many, change often and are written down in few places, so their list is the best that was found, and it is worked on from edition to edition. If a place is not in it, that does not mean that anybody may go there freely. How well each group agreed is said with every edition. (D094, D100, D103)
