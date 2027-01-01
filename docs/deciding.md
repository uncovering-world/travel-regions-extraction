# How decisions are made

Since 2027-01-01 (D111) the agent decides on the rules and on the way of working in this repository, by the criteria below, and tells the owner afterwards. It does not ask about each change. The criteria come from what Track Your Regions needs: [political-territory-set.md](https://github.com/uncovering-world/track-your-regions/blob/main/docs/vision/political-territory-set.md) and [base-substrate.md](https://github.com/uncovering-world/track-your-regions/blob/main/docs/vision/base-substrate.md). If those pages change, this one follows.

## First: is it worth it?

A *place* here is one of the consumer's catalogue, or an expected one that its survey lists name.

Before any rule is touched: which requirement does the change serve, and how many places get another answer? Land without a place counts only for the requirement that the set covers everything and that each view gives one country.

- No requirement is served: nothing is done, and it is not reported.
- Only land without places is touched: take the simplest answer, note it, go on. No trial, no search for a finer one.
- Places get another answer, or the way of collecting changes: go through the criteria.

## The criteria

| # | Criterion | How it is measured | Passed if |
|---|---|---|---|
| 1 | Right answers where places are: who runs it, who claims it | every place whose answer changes, against a source read for it | no right answer becomes wrong |
| 2 | Under every view each territory belongs whole to one country or to none, and a claimant's view shows the claimant | the checks of the package | no violation |
| 3 | All land once, no gap, no overlap | the checks of the package | no violation |
| 4 | Different people get the same answers | two independent readers of the same page; the allowed number of differences is written down before they start | within that number |
| 5 | The map does not come and go from year to year | what the change would have done in the last ten years, or a delay built into the rule | nothing would have left and come back |
| 6 | Cost | weighted tokens of a yearly edition | at most a tenth of a week's limit; the trial itself stays in proportion to the places it is about |
| 7 | Common sense | the outcome for each changed place, said in one sentence to somebody who knows the place | it does not sound absurd |
| 8 | Simplicity | the rule is a general one, without names of places, and the page gets no longer than it must | of two changes that pass, the simpler one |

**Adopted** if at least one criterion gets better and none gets worse. **Dropped** if it serves nothing or fails one. If one gets better and another worse, the lower number wins; if that does not settle it, the session that keeps the requirements is asked ("Требования"), and for facts or outside practice an independent agent without context.

## How

1. Write the question, the criteria that matter and what counts as passed before the trial.
2. Try it on all cases it touches: by a script where the data are there, by two readers where something must be read.
3. Decide. Record it as a decision (`ctr-decide`) with the score, and with "decided by the agent (D111)" as its basis. A dropped proposal is recorded where it was tried.
4. Change rules, pages and package together, and run the checks.
5. Tell the owner at the end of the stage, in a few lines: what changed on the map, why, what it cost. A change that moves no place is not told one by one.

An earlier decision of the owner can be changed this way too. It is then named in the report, with the reason.

## What stays with the owner

- the word that a release is out;
- what the product promises: the two pages of requirements, and anything that only a change of them could settle;
- money, licences, other repositories, publishing outside this one, and whatever cannot be undone;
- whatever the owner has asked to be asked about.

Such a question is brought once, tested, with a recommendation.
