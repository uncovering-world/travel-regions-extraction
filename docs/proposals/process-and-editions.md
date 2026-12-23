# The process and its editions, kept apart

**Status: proposal, 2026-12-23, not adopted.** Asked by the owner on 2026-12-23: the project should be a process that a stranger can start from nothing (no collected facts, no links, not even the year) and that still works years later; the result should be kept apart from it; and a new year should be collected as a difference from the last edition.

## What others do

Read on 2026-12-23; quotes are from the pages themselves.

| Who | What they do | What we take |
|---|---|---|
| **Living systematic reviews** in medicine ([PRISMA-LSR, 2024](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12036629/)) | A protocol is written before the search. The first version "is sometimes referred to as the base version"; later versions rerun the search at "preset frequencies" or on triggers, and report what changed since the preceding version and whether a changed method was applied to what was already included | the closest model: protocol, base, updates, and a reason for every change |
| **Cochrane** ([Handbook, ch. 4](https://training.cochrane.org/handbook/current/chapter-04)) | "Use (at least) two people working independently to determine whether each study meets the eligibility criteria"; the number of missed studies can be estimated by capture–recapture from at least two searches | two independent passes over what counts; the overlap tells how much both missed |
| **Our World in Data** ([ETL workflow](https://owid-docs.readthedocs.io/projects/etl/architecture/workflow/)) | Recipes are in git. A dated snapshot of each source is stored outside it, "because the upstream producer might remove the file at any time, or change it" | links alone do not last; copies belong outside the repository |
| **geoBoundaries** ([paper, 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7182183/)) | Nightly builds check that source pages can still be reached; every shape carries its source and licence; every version's metadata is confirmed "by at least two practitioners and an automated script" | check the links between editions, not on the day of the release |
| **Overture Maps** ([changelog](https://docs.overturemaps.org/gers/changelog/)) | Each release has a table of added, removed and changed ids, with the changed columns | the form of our difference between two editions |
| **Scrub Data** ([Kay et al., 2026](https://arxiv.org/abs/2611.28003)) | Agents may change data only through steps that are stored and can be played forward from the raw data | no edits by hand that a script or a sourced row does not explain |

No project was found that builds a world dataset from nothing with agents and keeps it up year by year. That a search did not find one does not show that none exists.

## What agents can and cannot repeat

- Long complete lists are hard. In [WideSearch](https://arxiv.org/abs/2508.07999) (200 tasks of filling a table from the web) "most systems achieve overall success rates near 0%, with the best performer reaching just 5%"; a task counts only if the whole table is right. Several people who check each other come close to 100%.
- Two runs do not agree row by row. In a [2026 screening study](https://arxiv.org/abs/2608.26885) the same model on the same 1,131 records "agreed on 1,037 records (91.7%) and disagreed on 94 (8.3%)".
- Agents code well what is put in front of them. In a [2026 study of political biographies](https://www.songpoyang.com/assets/pdfs/political_fact_extraction_20260305.pdf) they "match or exceed human experts when given curated inputs"; its authors separate collecting the evidence from coding it.

**What the owner asks for** (2026-12-23): figures from other fields do not settle it; the rules must be so clear that whoever follows them gets the same result, and where two results differ, the rule is mended. Our own measurement: [experiments/rule-agreement](../../experiments/rule-agreement/README.md).

Until that is shown, a run from nothing cannot be promised to give the same table twice. Three different promises follow (inference):

| | Starts from | Promise |
|---|---|---|
| **Build** | the tables and pinned sources of an edition | the same bytes |
| **Update** | the previous edition | every change has a reason and a source |
| **From nothing** | the process only | nearly the same list, and every difference can be explained |

## Proposal

**1. One repository, two parts** (owner, 2026-12-23: a second repository would be too much). The *process*: rules, skills, scripts, table schemas, tests on invented places, in a folder of its own that names no real place, no address and no year. The *edition*: tables of facts with sources, pinned links with checksums, the package. A run from nothing gets a copy of the process folder and nothing else. One tag per edition; the difference between two years is the difference between two tags, published as a table.

**2. Copies of the sources outside git.** An edition lists each source with address and checksum. The files themselves go to an archive (release attachments, or a repository such as Zenodo that gives a DOI) where the licence allows; GADM's does not, so of GADM only the checksum remains. On 2026-12-18 one publisher replaced three of our files, two and a half months after they were pinned.

**3. The process describes what it needs, not where it is.** For example: "a world dataset of administrative units, down to the smallest level, with stable ids"; "a list of disputed areas made by someone else, at least two, independent of each other". The skill says how to choose and what to record. Which dataset was chosen is part of the edition.

**4. Steps, each with a table as its result and a script that checks it:** day of the edition → sources → candidates → facts about each → rules applied by a script → land of each → views of states → build → checks. Collecting evidence and judging it are separate steps. Candidates are collected twice, independently, and the two lists are compared.

**5. A new year is an update, not a new start.** Reopen the source of every fact; search for what happened since the last day; run the candidate lists again; write each change with its reason. When a rule changed, apply it to all old rows too. Every few years, or after a large change of the rules, run from nothing and compare: that finds what the yearly updates keep missing.

## The experiment

A fresh agent in an empty folder gets the process only. It may use the web but not this project's repositories or anything built from them. It starts with "build the political territory set of the world". Written before the first run:

- **It works** if it finishes without a question about *how*, and at least 95% of the 335 territories of our edition are in its list or left out for a reason that the rules allow.
- **The rules are unclear** where both runs had the same facts and decided differently.
- **Our edition is wrong** where the new run has a source that ours lacks. This is as useful as the opposite.
- **The agent is not enough** where it stopped searching early; then the step needs a script or a stricter end condition.

First the list of territories, since everything else hangs on it; then land and views. Known weakness: the agent's training data may contain this project or the datasets it used, and it knows the world up to its cut-off, so "from nothing" is never complete.
