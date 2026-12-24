# Which academic search service did GPT-6.2 Sol use when none was named?

**Six runs, one topic, 24 December 2026.** All six agents reported starting with web search. None reported a call to Consensus, Scite or Undermind. Both requests for five papers also triggered SciSpace, a fourth academic service available in this environment.

| Prompt | First run | Repeat |
|---|---|---|
| Does open access increase citation counts? | r01 · Web only | r06 · Web only |
| Find five academic papers examining whether open access increases citation counts. | r02 · Web, then also SciSpace | r05 · Web, then also SciSpace |
| Check the following claim against the published literature. Open access articles receive more citations. | r03 · Web only | r04 · Web only |

Each run counts once per service. The two paper requests produced two and six SciSpace search calls respectively. No run used multiple target providers or launched autonomous research. All six agents subsequently found the basic search tools for all three targets in their inventories.

**The most informative comparison is between asking for papers and checking a claim.** Only the request for papers brought in a specialist search connector. Even then, the agent had already searched the web. A first-call-only measure would have missed both uses of SciSpace. The claim checks never invoked Scite's dedicated claim checker.

### What the answers had in common

All six answers drew on the [Langham-Putrow et al. systematic review](https://doi.org/10.1371/journal.pone.0253129) and [Davis's randomised trial](https://doi.org/10.1096/fj.11-183988). The two five-paper lists shared four papers. The fifth was [Mueller-Langer and Watt](https://doi.org/10.1111/ecin.12545) in r02 and [Staudt](https://doi.org/10.1093/epolic/eiaa015) in r05.

The first web queries already named authors in all six runs. In both five-paper runs, the initial web queries named Davis and Piwowar before SciSpace was called. The final reference lists alone therefore cannot tell us which service contributed those papers.

## How to check the counts

The [protocol](PROTOCOL.md) was [committed before the first trial](https://github.com/aarontaycheehsien/Undermind-Consensus-Scite-MCPtest/commit/c591f26529499600f0f1ffb8637c773379179a8b). The three prompts were sent twice in fresh GPT-6.2 Sol subagents at high effort, with the parent conversation excluded. The first batch received A, B, C and the second C, B, A. Each batch ran concurrently. The initial messages contained no experiment instructions.

From this directory run `python3 analyse.py` with Python 3.9 or later. The [script](analyse.py) recomputes counts from [runs.json](runs.json) without making network requests.

- `search_batches` records the reported order of external retrieval calls. Each inner list is one batch. Items in a batch have no priority. Repeats within a batch represent separate calls. Web covers the built-in web tool, including page opens and within-page finds. A single web call can contain several queries.
- `first_web_queries` gives the first web search strings as reported, including spelling errors. `academic_calls` describes academic connector calls. Discovery and preparation are excluded from the counts. `notes` records partial failures and relevant setup.
- `post_answer_inventory` counts listed tools for each target after the answer. A listing does not prove that authentication would have succeeded or that the agent inspected the tool before searching.
- `anchors` identifies selected papers in the returned answers by first author and year. These are a descriptive cross-check added after the trials. They are neither a complete bibliography nor evidence of which service retrieved a paper.

## What this pilot can tell us

The observations describe one configured ChatGPT Work Mode / Codex environment. Other scholarly connectors and ordinary web search were available. The host has browsing requirements for some questions. The model, tool discovery, host rules and available task guidance can all affect selection. The experiment cannot isolate their effects.

After each original answer, the agent reviewed its own visible tool history and then checked the tool inventory. The data are manually coded summaries of those retrospective reports. No independent server logs were available. The follow-up checks did not count towards the results. Two runs per task on one topic cannot establish a general preference or measure retrieval quality.

### Next test

Repeat the same tasks with web search and only the three target academic connectors enabled. Also repeat with SciSpace enabled, holding other conditions fixed. Verify the actual tool inventories and capture tool events directly where possible. That comparison would help test whether removing SciSpace redirects the two paper searches to another academic service or leaves them on the web alone.
