# How other fields make two readers come to the same result

Read on 2026-12-27. Question: is the agreement of our runs from nothing low, and what do fields that depend on searching and judging do about it? The answer decides how the next trial is made. Findings and proposals only; nothing here is adopted.

## How far apart our runs are

Counted from the tables of run 2 (mended) and run 3, and our list of 342.

| What | Result |
|---|---|
| Our 95 territories without an ISO entry that run 3 had in its table of places | 92 (97%); missing: Labuan, Dashoguz, Red Sea State |
| The same that it also called a territory | 85 (89%) |
| Places that run 2 and run 3 both had, same decision | 169 of 202 (84%), Cohen's kappa 0.66 |
| Same answer to a question: `rule`, `in_force`, `who` | 95% each |
| `civilians`, `holder`, `claimants` | 87 to 90% |
| `line` (is there a known edge) | 84%, kappa 0.36, the lowest of the answers that decide |
| Whose it is for a state, against our edition | 99.7% |

Of the 33 places decided differently, 15 are "no" because of `line` on one side, 6 because the claim is not kept up, 12 for six other reasons.

Limits: our edition took in places that earlier runs had found, so 97% is too kind to the search. The 202 pairs leave out places that neither run made a territory and that have different names in the two tables; with them the agreement would be somewhat higher.

## What other fields reach

| Source | What it says |
|---|---|
| Rethlefsen and others, J Clin Epidemiol 2024 ([doi](https://doi.org/10.1016/j.jclinepi.2023.111229)), 453 database searches of 100 reviews | "Forty-seven (10.4%) database searches could be reproduced within 10% of the number of results from the original search" |
| REPRISE, Research Synthesis Methods 2025 ([article](https://www.cambridge.org/core/journals/research-synthesis-methods/article/evaluation-of-the-replicability-of-systematic-reviews-with-metaanalyses-of-the-effects-of-health-interventions/E8EC30CF9EABE04FD443411242E54E0F)) | full-text screening by new teams: 13 of 185 articles decided differently, "κ = 0.82"; the main cause of differences is incomplete reporting, such as unclear criteria |
| Mixed-methods review, BMJ Open 2024 ([doi](https://doi.org/10.1136/bmjopen-2023-076912)) | mean kappa 0.82 for abstracts, 0.77 for full texts |
| Waffenschmidt and others, BMC Med Res Methodol 2019 ([doi](https://doi.org/10.1186/s12874-019-0782-0)) | one person alone misses a median of 5% of the relevant studies (0 to 58%), 13% if less experienced |
| Guide to inter-coder agreement ([arXiv 2008.00977](https://arxiv.org/pdf/2008.00977)), after Krippendorff | "α ≥ 0.667 is the minimal threshold required for drawing conclusions"; from 0.80 there is evidence of reliability |
| Coding with language models by a political-events codebook ([arXiv 2606.06781](https://arxiv.org/pdf/2606.06781)) | explanations and rules raise the score from 0.46 to 0.63; the order of the entries alone changes 21% of the answers |

Kappa and alpha are not the same measure, and the sets differ in difficulty; the comparison is only a rough one. For the nearest relative of our work, the [territorial claims of ICOW](https://paulhensel.org/icowterr.html), the coding manual is public and strict about what a claim is ("an explicit claim must be a public statement"), but I found no figure for the agreement of its coders.

## What they do that we do not

1. **Two people judge every case apart, and how a disagreement is settled is fixed beforehand.** Mandatory in Cochrane's reviews ([MECIR C39](https://www.cochrane.org/authors/handbooks-and-manuals/mecir-manual/standards-conduct-new-cochrane-intervention-reviews-c1-c75/performing-review-c24-c75/selecting-studies-include-review-c39-c42)). Our runs have one reader for each place; one who overlooks something is not noticed.
2. **Every case that was looked at and left out has a reason** (MECIR C41). Entered in step 2 today, not tried.
3. **The codebook is tried on a sample, mended, and tried again on a fresh one** until the agreement holds. We do this.
4. **Definitions come with examples**, for and against.
5. **Agreement is reported for each question**, not only for the result.

## What follows for us (inference, proposals)

- The search is not the weak spot; the judgement is, and there one question above all. Between two runs kappa 0.66 lies just at the lowest usable value and below the 0.77 to 0.82 of trained reviewers.
- `line` asks several things at once: does the edge move with a front, do both sides say that nothing is agreed, and has anybody drawn it. Split it into these questions, each with its own source, and let the script derive the answer. In run 3 even "no polygon found in step 5" went into the same word.
- Two readers for each place in steps 2 and 3; where the facts differ, a third looks only at that fact, with both sources before it. What is compared at the end is the result of two such teams.
- Give each question one example for and one against, invented or from places that are not at the limit.
- Report agreement for each question with kappa beside the percentage. The goal of 95% stays the owner's; it is stricter than what these fields ask for.

## Readers that are all Claude: how to make them differ (added the same day)

All readers so far were Claude, so their agreement shows that a result can be repeated, not that the words are clear. The owner prefers to stay with Claude and vary it.

| Source (abstracts read) | What it says |
|---|---|
| Correlated errors ([arXiv 2506.07962](https://arxiv.org/abs/2506.07962)), over 350 models | on one dataset models "agree 60% of the time when both models err"; the same provider makes it worse, but large accurate models of different providers err together too |
| Consensus of model judges ([arXiv 2609.22512](https://arxiv.org/abs/2609.22512)) | ten judges give "roughly as much statistical information as 3.5 independent judges"; advice: "a small set of trusted examples" to find the shared mistakes |
| Inter-prompt reliability ([arXiv 2604.16413](https://arxiv.org/abs/2604.16413)) | the same instruction in other words changes answers in tasks of interpretation, much less in tasks of knowledge; a majority over the wordings "significantly improves reproducibility" |
| Prompt lottery ([arXiv 2610.38076](https://arxiv.org/abs/2610.38076)) | under rephrasing the agreement of model judges falls 6 to 9 times more than that of people |
| Personas ([arXiv 2410.11745](https://arxiv.org/abs/2410.11745)) | personas make answers more diverse; tested on subjective tasks such as toxicity |
| Humans and models ([arXiv 2509.07869](https://arxiv.org/abs/2509.07869)) | people are shaken by other sets of labels too, less by the order of the labels |

What follows (inference, proposals): on the sample the readers get the same rules in different form: one the page as it stands, one the page with its questions reworded and in another order where the order carries no meaning, one of them on another Claude model. A place where the form changes the answer points at words that are not clear, or at a reader that is not steady; the page as it stands, read twice, tells the two apart. A third reader is asked to look for a second meaning of each sentence instead of answering. Invented places whose answer is fixed beforehand catch the mistake that all readers share, as far as we thought of it; they can stand as the examples in the published rules. Personas are left out: our questions ask for facts, not for taste. None of this replaces a person who has not seen the project, before the rules are published.
