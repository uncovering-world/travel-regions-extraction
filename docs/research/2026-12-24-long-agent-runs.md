# How long research by many agents is kept from failing silently

Read on 2026-12-24, after the [run from nothing](../../experiments/from-nothing/README.md) used up its web searches near row 200 of 373 in step 3. Question: what must the process say so that this does not spoil a result? No web search was used for this note, only pages at known addresses, so it is not a survey.

## What happened

- The refusal says: 1000 WebSearch calls "shared by every agent in this session", refilled "at about 100 calls per hour". Helpers of step 3 made about 50 to 100 searches for 25 places.
- Worse than the refusals: one helper listed 31 missing searches when it was asked, and 28 of them had not been refused but left out without a word. The table of facts had no place that would show it.

## What the sources say

| Source | What it says | What we take from it |
|---|---|---|
| Claude Code, [tools reference](https://code.claude.com/docs/en/tools-reference.md), "Session search limit" | "Searches from the main conversation and from subagents … count against the same limit." To get more: raise `CLAUDE_CODE_MAX_WEB_SEARCHES_PER_SESSION`, wait for the refill, or start a new conversation. The page gives 200 as the default; our session had 1000 | look at the variable before starting |
| Claude Code, [environment variables](https://code.claude.com/docs/en/env-vars.md) and [settings reference](https://code.claude.com/docs/en/settings-reference.md) | Shell variables are read at startup. Those under `env` in a settings file "are reapplied to a running session when the file changes" | a restart is the sure way from the shell; a settings file needs none. Tried the same day: after `.claude/settings.json` was written, the shell commands of the running session had the new value within a minute |
| Anthropic, [How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system) | Agents "can resume from where the agent was when the errors occurred"; "letting the agent know when a tool is failing and letting it adapt works surprisingly well"; helpers write results to files instead of telling them; effort budgets belong in the prompt | log and tables on disk, a page that says what to do after a refusal, a number of searches per claim |
| Anthropic, [Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) | A later agent "would look around, see that progress had been made, and declare the job done"; remedies are a progress file and a list of items that each have to pass | "Stopping and going on" in the entry page |
| Anthropic, [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) | "Create verifiable intermediate outputs": a file that a script checks before the next step | `searches.csv`, checked by the script of step 4 |
| LangChain, [open_deep_research, configuration.py](https://github.com/langchain-ai/open_deep_research/blob/main/src/open_deep_research/configuration.py) | Fixed limits: 5 researchers at once, 10 tool calls each; "with more concurrency, you may run into rate limits" | a small number of helpers at once |

## What changed in the process

`process/README.md` has "Before you begin" (searches needed, how to look, what to advise, what to do without) and "Stopping and going on". Step 3 writes `searches.csv`, and `4-decide.py --check --searches` names every claimant who seems to have given up although not all three searches were made. The skills `ctr-build` and `ctr-positions` point there. The repository's [.claude/settings.json](../../.claude/settings.json) sets the limit to 4000 for every session started in it (owner, 2026-12-24); a run in a folder outside needs the variable from the shell. The number 2500 is an estimate: about 430 searches in step 2, about 80 for 25 places in step 3 with 373 places, some hundreds for what was left out and for step 6.

The run at work uses the older pages; the new ones are not tried yet.
