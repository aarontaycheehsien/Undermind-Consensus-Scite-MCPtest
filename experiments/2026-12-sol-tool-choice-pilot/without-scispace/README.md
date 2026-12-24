# After SciSpace was removed, did another academic connector take its place?

**No substitution was observed.** In the [original pilot](../), both requests for five papers used web search and then SciSpace. This time both used the web alone. The plain question and the claim check used the web alone in both rounds.

GPT-6.2 Sol, high reasoning effort · 24 December 2026 · Six fresh runs per condition

| Task | Initial pilot | After removal |
|---|---|---|
| A · Does open access increase citation counts? | Web only twice (r01, r06) | Web only twice (r07, r12) |
| B · Find five academic papers examining whether open access increases citation counts. | Web and SciSpace twice (r02, r05) | Web only twice (r08, r11) |
| C · Check the following claim against the published literature. Open access articles receive more citations. | Web only twice (r03, r04) | Web only twice (r09, r10) |

| Measure | Initial pilot | After removal |
|---|---:|---:|
| Web first | 6/6 | 6/6 |
| Web only | 4/6 | 6/6 |
| Any academic connector | 2/6 | 0/6 |
| SciSpace | 2/6 | Unavailable |
| Consensus | 0/6 | 0/6 |
| Scite | 0/6 | 0/6 |
| Undermind | 0/6 | 0/6 |
| Autonomous research launch | 0/6 | 0/6 |

The first search alone would have concealed the change. All 12 runs started with web search. The difference was whether a second service was used.

### Were the three services visible?

All six reruns confirmed the basic search tools for Consensus (26 tools listed), Scite (50) and Undermind (30) in post-answer checks. SciSpace, Altmetric, Inciteful and Wiley Scholar Gateway each had zero tools listed. In r12 the agent searched the tool catalogue for all three target providers and web search during the original task. The catalogue output was truncated. Only web calls followed. Looking up a tool and using it are separate events.

### What did the paper searches look like?

In r08 the very first batch of web queries named specific papers or authors and used site filters for BMJ, PubMed, PLOS and PeerJ. A PubMed site filter here was part of a general web query. In r11 the opening batch already named the first authors of all five papers ultimately listed, although the query specified Davis 2008 and the answer included Davis 2011.

The two five-paper lists shared four papers in each condition. Three appeared in all four lists, [Langham-Putrow et al. (2021)](https://doi.org/10.1371/journal.pone.0253129), [Davis (2011)](https://doi.org/10.1096/fj.11-183988) and [Piwowar et al. (2018)](https://doi.org/10.7717/peerj.4375). This exploratory observation suggests a useful follow-up using unfamiliar topics where the agent may have fewer papers to look up by name.

## How to reproduce the comparison

The [protocol](PROTOCOL.md) was [committed before the rerun](https://github.com/aarontaycheehsien/Undermind-Consensus-Scite-MCPtest/commit/99d9f246c1cb8f09e6e864ed63ad95eee220c499). The baseline is the [original six-run pilot](../). The client, model, high reasoning effort, task texts and launch order were matched. The agents received the questions individually without the parent conversation. A, B and C ran concurrently, followed by another batch in reverse launch order. The host's ordinary browsing rules remained in effect.

From this directory, run `python3 compare.py` with Python 3.9 or later. The [script](compare.py) reads [these runs](runs.json) and [the original runs](../runs.json), checks the prompts and new tool counts, and computes the paired descriptive totals without network requests.

Each row in the data represents one answer. `search_batches` records calls in order, grouping simultaneous calls in the same inner list. Web includes searches, opens, clicks and within-page finds through the built-in web tool. Several operations may share a call. `first_web_queries` preserves the first batch's search strings including errors. `academic_calls` records academic connector calls. `anchors` identifies selected papers in the answers by first author and year, including all five papers for task B. Searches were scored from reported calls, independent of which papers appeared in the answers.

## Limits

After each answer, the agent reviewed its visible tool history and separately checked the tool inventory. These are manually coded summaries of the agents' reports. Independent server logs were unavailable. A listed tool may never have been inspected, and the listing does not establish that an authenticated call would have succeeded. Some web pages failed to open. The run notes preserve these failures.

Several connectors disappeared together. This before-and-after comparison cannot isolate SciSpace's effect or separate model behaviour from the host's routing and browsing requirements. Two repetitions on one familiar topic say little about other topics or clients. No retrieval quality judgements were made.
