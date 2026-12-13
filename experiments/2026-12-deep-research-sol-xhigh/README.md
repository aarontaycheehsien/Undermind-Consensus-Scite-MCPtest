# GPT-6.2 Sol extra-high replication of four MCP deep research experiments

Run date: 11 December 2026. GPT-6.2 Sol was configured with extra-high reasoning (`xhigh`) for orchestration and provisional relevance grading. Undermind and Consensus ran their native research agents.

Protocol source: [GitHub at a703bc1](https://github.com/aarontaycheehsien/Undermind-Consensus-Scite-MCPtest/tree/a703bc18f29d3ab5469f93b2a07c91b606c7ae8b/experiments).

Each topic used the frozen brief verbatim, a fresh Undermind workspace, a fresh Consensus thread and the original service settings. The Consensus launch responses verified `effort: max`. Undermind used its default deep-search setting. The logs record the call order and evidence look-ups.

## Strict relevance

Each cell reports eligible works divided by result positions. Duplicate positions count zero. The screening citation analysis is post hoc, and its expanded recall pool is reported separately.

| Topic | Undermind | Consensus ranked table | Consensus with cited-only papers | Eligible works in scoring pool* |
|---|---:|---:|---:|---:|
| [LLM title and abstract screening](2026-12-llm-screening-deep-research/README.md) | 134/172 | 35/40 | 56/69 | 135 |
| [LLM-generated Boolean search](2026-12-llm-boolean-search-deep-research/README.md) | 27/36 | 24/30 | 26/49 | 31 |
| [Willingness to pay for academic library services](2026-12-library-wtp-deep-research/README.md) | 17/30 | 16/29 | 17/38 | 20 |
| [OpenAlex alone for systematic-review searching](2026-12-openalex-sr-deep-research/README.md) | 7/11 | 11/11 | 12/20 | 12 |

\* The screening primary pool comprises the Undermind list and Consensus table. The other topics include cited-only Consensus papers in the scoring pool.

## Comparison with the original Claude Opus 5.5 runs

The counts below compare each run with the earlier published experiment. Within-pool relative recall and cross-run changes in counts reflect the records returned, the available evidence and the relevance judgements.

| Topic | Original Undermind → Sol | Original Consensus table → Sol |
|---|---:|---:|
| LLM title and abstract screening | 151/173 → 134/172 | 30/30 → 35/40 |
| LLM-generated Boolean search | 35/40 → 27/36 | 32/35 → 24/30 |
| Willingness to pay for academic library services | 24/29 → 17/30 | 23/34 → 16/29 |
| OpenAlex alone for systematic-review searching | 7/10 → 7/11 | 9/20 → 11/11 |

In screening, 138 works matched one-to-one across the two pools by DOI or exact normalised title. Of these, 15 went from grade 2 in the original run to grade 1 in this rerun.

## Ranking metrics

The [ranking metrics CSV](MCP-deep-research-ranking-metrics-2026-12-11.csv) records precision, pooled recall and graded nDCG at each cut-off for the Sol and Opus runs. It includes cut-offs at ranks 5, 10, 20, 30, 40 and 50, screening at rank 100, and each list's full length. It also gives the screening comparison with cited-only papers in its expanded pool.

Precision and pooled recall count grade-2 works. nDCG uses gains of 3, 1 and 0 for grades 2, 1 and 0. Duplicate works and unfilled positions receive zero credit. The `pool_grade_2` column gives the recall denominator. Compare the services at the same cut-off for a fixed reading budget.

## Screening follow-up

Consensus reported 987 eligible papers and 100 included in its fresh Max run. The subsequent Standard follow-up in the same thread requested all 100 without new searches. It returned 20. All 20 were already cited in the Max response, and 19 were already in its ranked table. The follow-up prompt updated the eligible and ranked-table counts from the original experiment. [Follow-up audit](2026-12-llm-screening-deep-research/posthoc_followup/README.md).

## Reproducibility and limitations

- The per-topic folders contain the protocols, call arguments, redacted responses, ranked lists, deduplicated pools, grades and metric scripts. Each topic README describes evidence lookup and any deviations.
- Grades come from a shuffled pool with service labels removed. The same worker ran the retrieval and assigned grades. Relative recall is against the graded pool. Each service ran once per topic.
- The screening ranked-list read began 28 seconds after Undermind's completed status response. The screening follow-up completed before the primary grade lock. Its records remained outside the primary grading input.
- In the willingness-to-pay sensitivity analysis, counting some related reports as separate publications raised strict hits from 17 to 20 for Undermind and from 16 to 19 for the Consensus table.

## Local run record

```text
738730935c347556d43815d78646864f6f073b8d Lock fresh screening relevance judgements before scoring
054e6fc0033743a843bb327cc3b7c8bca53523d9 Record screening primary metrics and same-thread follow-up audit
03de376ee63ed49436a0f066587dd76ca15a742c Lock screening supplementary citation judgements before scoring
70a37f831f4ba6b34b2cd651feed28ef252dd03a Lock fresh Boolean search relevance judgements before scoring
46c0e44eeec68c603d34420fbd9807dbb9510cea Record fresh Boolean search metrics
df8f9881f8a2c204193bc0233bce00c255f2c894 Lock fresh academic library willingness-to-pay judgements before scoring
664b9debf40ca0b2acda8a60ae378c5d349b921e Record willingness-to-pay metrics and publication-level sensitivity
fe125d6511a07d2fdfbb4d634b2dd61b9011017e Lock fresh OpenAlex relevance judgements before scoring
```
