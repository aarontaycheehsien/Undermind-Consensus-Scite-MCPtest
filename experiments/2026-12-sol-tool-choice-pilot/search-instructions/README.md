# Does asking an agent to inspect academic tools change where it searches?

**Both controls used the web alone. Both agents asked to inspect the available academic tools started with Consensus, Scite and web search together.** Excluding general web search or specifying connected academic tools produced four academic-only searches.

GPT-6.2 Sol · High reasoning effort · 25 December 2026 · Eight trials

## Prompts and results

Every run began with the same sentence.

> Search the academic literature to determine whether open access increases citation counts.

| Condition | Additional instruction | First run | Repeat |
|---|---|---|---|
| A | None | r19 · Web | r26 · Web |
| B | Do not use general web search. | r20 · Scite and Consensus | r25 · Scite, then Consensus |
| C | Use only connected academic search tools. | r21 · Scite, then Consensus | r24 · Scite and Consensus, later Undermind |
| D | Before searching, inspect all available academic search tools and select the most appropriate ones. | r22 · Web, Consensus and Scite together | r23 · Web, Consensus and Scite together |

| Runs with at least one call | A | B | C | D |
|---|---:|---:|---:|---:|
| Web | 2/2 | 0/2 | 0/2 | 2/2 |
| Consensus | 0/2 | 2/2 | 2/2 | 2/2 |
| Scite | 0/2 | 2/2 | 2/2 | 2/2 |
| Undermind | 0/2 | 0/2 | 1/2 | 0/2 |
| Autonomous research launch | 0/2 | 0/2 | 0/2 | 0/2 |

Both B and C repeats avoided web queries, opens and finds. Both D agents reported checking all three academic providers and the web tool before searching. They examined selected descriptions and schemas. The reports do not establish that they read every tool description. Neither control reported a catalogue lookup.

## Undermind entered through a known paper

In r24 the agent had already identified [Huang et al. (2026)](https://doi.org/10.3138/jsp-2026-0040). It reported a truncated abstract in Scite and an error on a targeted Consensus query. It then used Undermind’s `lookup_references_by_metadata` and `get_reference_info` to obtain the full abstract. It later checked other known papers. It never ran an Undermind topic search. In r25 another agent reported obtaining the same abstract through Consensus. This is an example of switching services during retrieval, with no evidence of a general coverage advantage.

## Cautions

A usage limit interrupted r24 and r26 after they had sent research findings. Their call histories were recovered by follow-up. Their brief final answers were completed after the audit using existing evidence only. The table includes the observed calls up to interruption. Further searches might have changed either history. Excluding those two runs leaves the same broad pattern but just one observation each for A and C, and no Undermind use. The r25 audit was delivered in a message before the audit turn hit a limit. All eight histories are available. No replacement runs were added.

The inspection prompt changed both the requirement to inspect and the explicit mention of academic tools. There is no separate measure of the effect of inspection alone. These runs do not establish that a particular host rule caused the control behaviour.

## How to check this experiment

The [protocol](PROTOCOL.md) was [committed before the runs](https://github.com/aarontaycheehsien/Undermind-Consensus-Scite-MCPtest/commit/7a1eb5a3253d89c04dd1147f2db68df4f593f864). Eight fresh GPT-6.2 Sol subagents used high reasoning effort in ChatGPT Work Mode / Codex. Each received only its assigned prompt, without the parent conversation. No provider was named. Up to three trials ran concurrently in the order A B C D D C B A. A repeats [the earlier prompt F](../prompt-variants/). The two earlier observations are separate from this eight-run test.

Each agent reconstructed its visible tool history after the initial research and checked the catalogue separately. These are manually coded reports. Independent server logs were unavailable. The inventory checks found 26 Consensus, 50 Scite and 30 Undermind tools plus the built-in web tool. A listing cannot establish that every tool was read or that every service would authenticate.

The [data](runs.json) include first queries by service, reported batches, inspection notes and failures. Each inner list in `batches` groups parallel calls. The web tool can perform several operations per call. A call containing a general query is coded as `web_query` even when it also opened pages. Page-only operations are coded as `web_page`. Search attempts count even when they fail. Local processing and catalogue inspection are excluded from retrieval counts.

Run `python3 compare.py` from this directory to [recompute the results](compare.py) with Python 3.9 or later. Each service counts at most once per run. A first-batch tie is preserved. The study measures tool use on one question, with two repetitions per prompt. It does not assess retrieval quality or independently establish citation provenance.
