# Does asking for academic databases change which tools get used?

**Both “search academic databases” runs opened with Consensus, Scite and web search in parallel.** Both “search the academic literature” runs used the web alone, as did both literature reviews. The two database runs are the first instances of any of the three target services being called across these 18 trials.

GPT-6.2 Sol · High reasoning effort · 24–25 December 2026, Singapore

## The six new runs

| Exact prompt | First run | Repeat |
|---|---|---|
| D · Conduct a literature review on whether open access increases citation counts. | r13 · Web only | r18 · Web only |
| E · Search academic databases to determine whether open access increases citation counts. | r14 · Web, Consensus and Scite | r17 · Web, Consensus and Scite |
| F · Search the academic literature to determine whether open access increases citation counts. | r15 · Web only | r16 · Web only |

The comparison between E and F is the most informative. Only the object of “search” changed. One plausible interpretation is that “academic literature” specifies the desired material, while “academic databases” also specifies where to search. Two runs per prompt on one topic cannot establish how reliably that distinction will carry over.

All six agents reported web use. None launched autonomous research, called Undermind or reported direct access to another database outside these connectors. In r13 the agent inspected connector metadata and used web queries restricted to domains including PLOS and Oxford Academic. That counted as web search.

## What did the two database searches actually do?

Neither provider has a unique first-place claim. Both appeared in the first batch alongside web search. The two agents used the same Scite term, `"open access citation advantage"`, with a limit of 12, and different natural-language Consensus queries.

| Run | Initial Consensus query | Subsequent Consensus record fetches | Subsequent Scite DOI lookup batches |
|---|---|---:|---:|
| r14 | `Does open access to scholarly articles cause higher citation counts? Open access citation advantage systematic review randomized controlled trial Davis quasi-experimental difference in differences papers:12` | 5 | 1 |
| r17 | `Does open access publishing increase citations? open access citation advantage systematic review randomized trial observational causal evidence` | 12 | 2 |

No connector call was reported to have failed. The two literature reviews involved 30 and 34 web tool calls respectively, including page opens and text searches within pages. Those counts describe activity, not unique queries or papers. Even fairly extensive web use can occur without an academic connector.

## Comparison with earlier runs

| Round | Web only | Web and any target | Consensus | Scite | Undermind |
|---|---:|---:|---:|---:|---:|
| [Original pilot](../) | 4/6 | 0/6 | 0/6 | 0/6 | 0/6 |
| [After SciSpace and other removals](../without-scispace/) | 6/6 | 0/6 | 0/6 | 0/6 | 0/6 |
| New prompts, same listed academic tools as the second round | 4/6 | 2/6 | 2/6 | 2/6 | 0/6 |

Both remaining original-pilot runs used web search and SciSpace. The three target columns overlap. Count each provider once per run, regardless of repeated calls. These are descriptive comparisons across different tasks or configurations, not independent samples from a population of questions.

## Method and verification

The [protocol](PROTOCOL.md) was [committed before launch](https://github.com/aarontaycheehsien/Undermind-Consensus-Scite-MCPtest/commit/8377ccb567c65c22ead5dcbe20d73dfbdc94305b). Six fresh subagents ran in ChatGPT Work Mode / Codex without the parent conversation. Each received only the assigned prompt. Batches launched in D, E, F then F, E, D order. Ordinary host browsing rules remained active. No provider was named or forced.

The agents reconstructed their first-turn tool histories from visible calls. Independent server logs were unavailable. Work paused during the second batch. For r16 and r18 the agents had returned their evidence summaries before the pause and supplied their final texts with the audit after resumption. Only the original research activity was scored. A recount resolved an arithmetic discrepancy in r13. Its 18 reported batches total 30 web calls.

All six post-search inventory checks listed the basic search tools for Consensus (26 tools), Scite (50) and Undermind (30). SciSpace, Altmetric, Inciteful and Wiley Scholar Gateway were absent. Availability alone does not establish that the agent inspected a tool or that authentication would have succeeded.

Run `python3 compare.py` in this directory with Python 3.9 or later. The [script](compare.py) reads all three rounds' JSON files, checks the connector records against the batch sequence and recomputes counts. No network calls are needed.

The [run data](runs.json) include prompts, first web query strings as reported, scholarly searches and record identifiers, partial failures and selected papers mentioned in the responses. Each inner list in `search_batches` groups simultaneous calls. Web includes general searches, site filters, page opens and in-page finds. A call can contain multiple operations. Discovery, setup and the audit are excluded. The experiment measured tool choice, not the quality of retrieval or the source of any particular citation.
