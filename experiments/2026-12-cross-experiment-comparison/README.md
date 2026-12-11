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

[analysis/comparison_chart.png](analysis/comparison_chart.png) plots relative recall@k and precision@k
for each topic (`python3 -I tools/chart.py`; needs matplotlib). Each line stops at the end of its own
list, so no run is penalised for empty positions.

![Comparison chart](analysis/comparison_chart.png)
