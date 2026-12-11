# Undermind, Consensus and Scite: an MCP search experiment and two replications

This repository holds an experiment comparing three academic search services through their
MCP servers (Model Context Protocol, the interface an AI agent uses to call a service). It
also holds two replications of that experiment and a comparison across all three runs.

The services are Scite, Consensus and Undermind. On one topic, the experiment compared
Boolean, keyword and natural-language queries in basic search, and the two deep research
agents (Undermind deep search and Consensus deep research). Everything is recorded: the
pre-registered protocol, every tool call with its verbatim (redacted) response, the pooled
results, the relevance judgements and the scripts that compute the metrics.

**Status: provisional.** Relevance was judged by language models, and no person has checked
the grades. One topic, three runs on one day.

## Contents

| Folder | What it is | Agent and model |
|---|---|---|
| [`experiments/2026-12-mcp-query-formulation/`](experiments/2026-12-mcp-query-formulation/) | The original experiment, with the draft appendix for the post "Not all academic search MCP servers are created equal" and the replication instructions | Claude Code, Claude Opus 5.5, high effort |
| [`experiments/2026-12-mcp-query-formulation-codex/`](experiments/2026-12-mcp-query-formulation-codex/) | Replication 1 | OpenAI Codex, GPT-6 |
| [`experiments/2026-12-mcp-query-formulation-opus/`](experiments/2026-12-mcp-query-formulation-opus/) | Replication 2 | Claude Code, Claude Opus 5.5, high effort |
| [`experiments/2026-12-mcp-query-formulation-three-way/`](experiments/2026-12-mcp-query-formulation-three-way/) | Post hoc comparison of all three runs | |
| [`experiments/2026-12-scite-boolean-optimisation/`](experiments/2026-12-scite-boolean-optimisation/) | Post hoc: why Scite's Boolean did badly, and a field-restricted Boolean that does better | Claude Code |
| [`experiments/2026-12-llm-screening-deep-research/`](experiments/2026-12-llm-screening-deep-research/) | New topic (LLMs as title and abstract screeners): Undermind deep search against Consensus deep research at `max` effort, deep agents only | Claude Code, Claude Opus 5.5 |
| [`experiments/2026-12-llm-boolean-search-deep-research/`](experiments/2026-12-llm-boolean-search-deep-research/) | Same design on LLM-generated Boolean search strategies, with Consensus's cited-only papers pre-registered as a secondary list | Claude Code, Claude Opus 5.5 |
| [`experiments/2026-12-library-wtp-deep-research/`](experiments/2026-12-library-wtp-deep-research/) | Same design on users' willingness to pay for academic library services, a library-science topic outside AI | Claude Code, Claude Opus 5.5 |
| [`experiments/2026-12-openalex-sr-deep-research/`](experiments/2026-12-openalex-sr-deep-research/) | Same design on whether OpenAlex alone can serve systematic-review searching | Claude Code, Claude Opus 5.5 |
| [`experiments/2026-12-cross-experiment-comparison/`](experiments/2026-12-cross-experiment-comparison/) | Post hoc: precision, relative recall and nDCG at 5, 10, 20, 30, 50 and full length across the four deep research experiments | |
| [`experiments/2026-12-deep-research-sol-xhigh/`](experiments/2026-12-deep-research-sol-xhigh/) | Fresh replication of the four deep research experiments, with call logs, relevance judgements, ranking metrics and the screening follow-up | OpenAI Codex, GPT-6.2 Sol, extra-high reasoning |
| [`experiments/2026-12-consensus-high-vs-max/`](experiments/2026-12-consensus-high-vs-max/) | Consensus deep research at `high` effort against the two `max` runs on the same four topics | Claude Code, Claude Opus 5.5 |
| [`experiments/2026-12-gold-standard-arm-b/`](experiments/2026-12-gold-standard-arm-b/) | Draft protocol, not yet run: the deep research agents scored against published reviews' included studies, with leak controls | Claude Code |

Start with the [three-way comparison](experiments/2026-12-mcp-query-formulation-three-way/COMPARISON.md).
Each folder's README explains its files and how to rebuild its figures. The scripts need only
Python 3 and its standard library.

## Main findings so far

- The basic searches returned the same lists in all three runs, and the findings about query
  formulation held each time.
- The deep research agents returned different lists on each run: Consensus deep research
  more so than Undermind deep search. One run per service cannot rank them.

- On a second topic (LLMs as title and abstract screeners), both deep research agents were
  precise, but Undermind returned 151 relevant works against 30 in Consensus's ranked table
  (`max` effort). Consensus's table, not its search, set the limit: it reported 100 included
  papers and cited 15 papers it left out of the table
  ([details](experiments/2026-12-llm-screening-deep-research/README.md)).

- On LLM-generated Boolean search strategies, a smaller literature, the two agents were close:
  Undermind 35 relevant works from 40, Consensus 32 from its 35-row table (37 counting papers it
  cited outside the table). Each found works the other missed (Jaccard 0.60)
  ([details](experiments/2026-12-llm-boolean-search-deep-research/README.md)).

- On users' willingness to pay for academic library services, a small literature with much
  non-English and grey material, the two agents found almost the same studies (Jaccard 0.74 on
  relevant works): Undermind 24 relevant works from 29, Consensus 23 from a 34-row table that
  ended with four broad valuation reviews. Neither found a qualifying review
  ([details](experiments/2026-12-library-wtp-deep-research/README.md)).

- On whether OpenAlex alone can serve systematic reviews, a very small literature (9 relevant
  studies), Consensus found all nine in its top 10 and Undermind seven; Consensus then padded its
  list with general coverage studies
  ([details](experiments/2026-12-openalex-sr-deep-research/README.md)).

- Consensus at `high` effort, on the same four briefs, found fewer relevant papers than either `max`
  run on three topics (Boolean search 24 against 29 and 32; willingness to pay 11 against 20 and 23;
  OpenAlex 5 against 9 and 10), by more than the two `max` runs differ, and added almost nothing they
  missed. On screening, all three tables held 30 to 40 relevant papers: the table size, not effort,
  sets the limit there. `high` finished in under 8.5 minutes against 10 to 25 at `max`
  ([details](experiments/2026-12-consensus-high-vs-max/README.md)).

## Provenance

The work was moved here from another repository with its commit history.
[PROVENANCE.md](PROVENANCE.md) maps the commit hashes cited in the READMEs to this repository.
