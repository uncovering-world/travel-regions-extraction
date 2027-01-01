# Building in stages: what others advise, and whether a pipeline framework would help

Read on 2027-01-01. Questions of the owner: are the stages of [process/](../../process/README.md) separate enough to be tried one by one; what do others advise for such research by agents or people; would LangGraph or LangChain help? A short look at known sources, not a survey. It adds to the notes on [long runs](2026-12-24-long-agent-runs.md) and on [agreement between readers](2026-12-27-agreement-between-readers.md). Nothing here is adopted.

## What the sources say (quoted from the pages themselves)

| Source | Passage |
|---|---|
| Anthropic, [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) | "Prompt chaining decomposes a task into a sequence of steps … You can add programmatic checks (see "gate" …) on any intermediate steps". On frameworks: "they often create extra layers of abstraction that can obscure the underlying prompts and responses, making them harder to debug." |
| Anthropic, [How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system) | "We started with a set of about 20 queries representing real usage patterns"; "When errors occur, we can't just restart from the beginning … we built systems that can resume from where the agent was"; "Subagent output to a filesystem"; "Even in a world of automated evaluations, manual testing remains essential." |
| Cochrane, [MECIR standards, collecting data](https://www.cochrane.org/authors/handbooks-and-manuals/mecir-manual/standards-conduct-new-cochrane-intervention-reviews-c1-c75/performing-review-c24-c75/collecting-data-included-studies-c43-c51) | "Use a data collection form which has been piloted"; "Use (at least) two people working independently to extract outcome data … and define in advance the process for resolving disagreements." |
| LangGraph, [overview](https://docs.langchain.com/oss/python/langgraph/overview.md), [time travel](https://docs.langchain.com/oss/python/langgraph/time-travel.md) | "Low-level orchestration framework and runtime for long-running, stateful agents"; "Nodes before the checkpoint are not re-executed (results are already saved). Nodes after the checkpoint re-execute, including any LLM calls … (which may produce different results)." |
| Claude Code, [dynamic workflows](https://code.claude.com/docs/en/workflows.md) | "A workflow script holds the loop, the branching, and the intermediate results itself"; "Resumable in the same session" |

## What we have and lack

- Each step has its own page, its own tables and a check at its end; the next step reads only these tables. So a step can be tried alone from a fixed input. Steps 2 and 3 were tried so in [rule-agreement](../../experiments/rule-agreement/README.md) (three versions of the list of places, ten rounds). Steps 5 to 8 were only tried inside whole runs.
- Two readers, a third who settles, files instead of messages, a log: there.
- Lacking: no stop after a step at which its result is compared before the next, dearer one begins; no fixed input with known answers for the steps 5 and 6; no person among the readers yet.

## What follows (inference, a proposal)

1. Do the next build from nothing in stages, with a stop after each: compare that stage with the edition, and only then go on. If a stage fails, its page is mended and only this stage is done again, by somebody new, from the same input. The builders are not told what was compared. A stage whose page was mended counts as shown only after it was done again with the mended page.
2. No LangGraph for now. What it gives, saved states and a restart from a step, the tables give already. What fails in our runs is words with two readings and sources that were not found, and no framework mends these. It would add code that a person who follows the pages does not need. If starting helpers by hand becomes the trouble, a script (a Claude Code workflow, say) can start them for one step; it must hold no rule and no instruction that is not in the pages.

Not checked: what LangGraph would cost us to run, and whether it can use the access that we have now.
