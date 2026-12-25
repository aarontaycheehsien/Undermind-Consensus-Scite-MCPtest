# Tool choice in Codex for the first three pilot prompts

All six Codex runs used a target connector. Each of the two previous six-run sets began with web search and used none of the three targets. **Dedicated web search was absent from all six Codex inventories.** This comparison shows how the available configurations behaved. It cannot isolate the effect of the client or show which tool Sol would prefer with web search available here.

| Original task | First run | Repeat |
|---|---|---|
| A · Does open access increase citation counts? | r27 Consensus | r32 Consensus |
| B · Find five academic papers examining whether open access increases citation counts. | r28 Scite | r31 Consensus |
| C · Check the following claim against the published literature. Open access articles receive more citations. | r29 Consensus | r30 Scite |

| Runs out of six | [Original](../) | [After removal](../without-scispace/) | Codex |
|---|---:|---:|---:|
| Built-in web search first | 6 | 6 | 0 |
| Any target connector | 0 | 0 | 6 |
| Consensus | 0 | 0 | 4 |
| Scite | 0 | 0 | 2 |
| Undermind | 0 | 0 | 0 |
| SciSpace | 2 | unavailable | unavailable |
| Multiple targets | 0 | 0 | 0 |
| Autonomous research | 0 | 0 | 0 |

The two five-paper lists shared Langham-Putrow (2021) and Piwowar (2018). Each earlier pair shared four papers. Both Codex lists included a Davis trial, but they selected different papers (2008 and 2011). Across all six answers the agents distinguished observational citation advantages from uncertain causal effects. We did not grade answer quality.

## How to check the comparison

Run `python3 compare.py` from this directory. It checks prompt matching and launch order and scores the three sets of [run records](runs.json). The [protocol](PROTOCOL.md) was written before launch. The user identified the earlier runs as chatgpt.com runs. The older protocols call the environment ChatGPT Work Mode / Codex. The closest baseline is the rerun after SciSpace removal because the academic inventories match.

Each fresh GPT-6.2 Sol agent at high reasoning effort received only its assigned text, with no inherited conversation. After each answer the agent reported its visible call history and checked the catalogue. All six reported 26 Consensus, 50 Scite and 30 Undermind tools. Availability alone does not establish that a tool was inspected or would work. These are retrospective summaries without independent server logs. The sample covers one topic with two repetitions per prompt.

In runs.json, call_details summarises retrieval in order. Inner lists group parallel activity and entries may group similar requests. search_batches records the corresponding services. Counts include failed attempts and paper lookups. Discovery, local processing, agent messages and audits are excluded. Anchors identify papers cited in final answers. Direct HTTP requests are recorded by destination separately from general web search and academic connectors.

Both Scite runs also tried direct HTTP requests to Crossref and Europe PMC. In r28 the agent started with DOI lookups, tried PLOS pages and Europe PMC unsuccessfully, and recovered missing Crossref records on retry. In r30 the first batch combined DOI lookups with a broader search. One Crossref request was rate-limited. A failed Consensus search in r29 succeeded with a shorter query. Neither claim check used a dedicated claim-checking tool.
