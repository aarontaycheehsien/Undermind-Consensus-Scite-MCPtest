# Cross-experiment comparison (post hoc)

Compares the four deep research experiments run on 10 December 2026 (Undermind deep search against
Consensus deep research at `max` effort):

- [LLM title and abstract screening](../2026-12-llm-screening-deep-research/README.md)
- [LLM-generated Boolean search strategies](../2026-12-llm-boolean-search-deep-research/README.md)
- [Willingness to pay for academic library services](../2026-12-library-wtp-deep-research/README.md)
- [OpenAlex alone for systematic reviews](../2026-12-openalex-sr-deep-research/README.md)

[analysis/COMPARISON.md](analysis/COMPARISON.md) gives precision@k, relative recall@k and nDCG@k at
k = 5, 10, 20, 30, 50, full list length and matched depth (the length of the shorter list in each pairing), for Undermind, Consensus's ranked table and the table
plus its cited-only papers. [analysis/metrics.csv](analysis/metrics.csv) has every value. All are
recomputed by `python3 -I tools/compare.py` from the committed pools, judgements and lists; they
match each experiment's own results. Not pre-registered; provisional LLM judgements.

## Summary table

| Topic (research question) | Qualifying papers found by both services combined | Undermind: results returned (qualifying) | Consensus: results in ranked table (qualifying) | Consensus with cited-only papers | Time: Undermind / Consensus | Depth compared | Undermind P / R at that depth | Consensus P / R at that depth |
|---|---|---|---|---|---|---|---|---|
| How well do LLMs work as title and abstract screeners for evidence synthesis? | 154 | 173 (151) | 30 (30) | 45 (42) | under 6 min / 22 to 25 min | 30 | 1.00 / 0.19 | 1.00 / 0.19 |
| How well do LLMs generate Boolean search strategies for evidence synthesis? | 45 | 40 (35) | 35 (32) | 41 (37) | about 5 min / 18 to 21 min | 35 | 0.89 / 0.69 | 0.91 / 0.71 |
| How willing are users to pay for academic library services? | 28 | 29 (24) | 34 (23) | 40 (24) | about 5 min / 14 to 18 min | 29 | 0.83 / 0.86 | 0.76 / 0.79 |
| Can OpenAlex alone be used for systematic review searching? | 9 | 10 (7) | 20 (9) | 29 (9) | about 5 min / about 15 min | 10 | 0.70 / 0.78 | 0.90 / 1.00 |

- **Results returned (qualifying):** papers in each service's list, with those meeting the inclusion
  criterion in brackets. Duplicate versions count as returned but not as qualifying.
- **Consensus with cited-only papers:** the ranked table plus papers its report cites outside the table.
- **Depth compared:** the length of the shorter of the two lists; P and R are precision and recall with
  both lists cut to that length.
- **R is relative recall:** the share of the qualifying papers both services found between them, not of
  all the literature.
- Screening: the cited-only list's 42 qualifying papers are out of 155, because one cited-only paper was
  new to the pool.
- Times are from the call logs: Consensus from its own creation time to the first poll that found it idle;
  Undermind from launch to the first poll that found it complete.
- Grades are provisional LLM judgements, unchecked by a person.

The written comparison is in [REPORT.md](REPORT.md).

[analysis/comparison_chart.png](analysis/comparison_chart.png) plots relative recall@k and precision@k
for each topic (`python3 -I tools/chart.py`; needs matplotlib). Each line stops at the end of its own
list, so no run is penalised for empty positions.

![Comparison chart](analysis/comparison_chart.png)
