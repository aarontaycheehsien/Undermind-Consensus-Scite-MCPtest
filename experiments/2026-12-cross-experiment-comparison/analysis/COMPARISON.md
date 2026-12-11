# POST HOC: comparison of the four deep research experiments

Undermind deep search (D1) against Consensus deep research at `max` effort: its ranked table (D2)
and the table followed by papers it cited outside the table (D2c). Every number is recomputed
by `tools/compare.py` from each experiment's committed pool, judgements and ranked lists.

- **P@k**: grade-2 (meets the inclusion criterion) works in the top k, divided by k. Positions past
  the end of a list count as non-relevant, so short lists are penalised at large k.
- **R@k**: relative recall: grade-2 works in the top k divided by all grade-2 works the runs found
  between them in that experiment (the pool). It is not recall against all relevant literature.
- **nDCG@k**: gains 3 for grade 2, 1 for grade 1, 0 for grade 0; ideal ranking over the pool.
- **Full list** means k = that run's own list length. Full-list precision and recall describe the
  whole list; full-list nDCG is normalised at a different k for each run, so compare runs on the
  fixed cut-offs instead.
- Later copies of a work already listed score 0. Judgements are provisional LLM judgements.

Pool sizes differ (154, 45, 28 and 9 relevant works), so recall is comparable *within* a topic,
not across topics.

## Precision@k

| Topic | Run | List length | @5 | @10 | @20 | @30 | @50 | Full list |
|---|---|---|---|---|---|---|---|---|
| Screening | Undermind | 173 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.87 |
| Screening | Consensus table | 30 | 1.00 | 1.00 | 1.00 | 1.00 | 0.60 | 1.00 |
| Screening | Consensus table + cited-only | 45 | 1.00 | 1.00 | 1.00 | 1.00 | 0.84 | 0.93 |
| Boolean search | Undermind | 40 | 1.00 | 1.00 | 1.00 | 0.90 | 0.70 | 0.88 |
| Boolean search | Consensus table | 35 | 1.00 | 1.00 | 0.95 | 0.90 | 0.64 | 0.91 |
| Boolean search | Consensus table + cited-only | 41 | 1.00 | 1.00 | 0.95 | 0.90 | 0.74 | 0.90 |
| Library WTP | Undermind | 29 | 1.00 | 1.00 | 0.95 | 0.80 | 0.48 | 0.83 |
| Library WTP | Consensus table | 34 | 1.00 | 1.00 | 0.85 | 0.77 | 0.46 | 0.68 |
| Library WTP | Consensus table + cited-only | 40 | 1.00 | 1.00 | 0.85 | 0.77 | 0.48 | 0.60 |
| OpenAlex for SRs | Undermind | 10 | 1.00 | 0.70 | 0.35 | 0.23 | 0.14 | 0.70 |
| OpenAlex for SRs | Consensus table | 20 | 1.00 | 0.90 | 0.45 | 0.30 | 0.18 | 0.45 |
| OpenAlex for SRs | Consensus table + cited-only | 29 | 1.00 | 0.90 | 0.45 | 0.30 | 0.18 | 0.31 |

## Relative recall@k

| Topic | Run | List length | @5 | @10 | @20 | @30 | @50 | Full list |
|---|---|---|---|---|---|---|---|---|
| Screening | Undermind | 173 | 0.03 | 0.06 | 0.13 | 0.19 | 0.32 | 0.98 |
| Screening | Consensus table | 30 | 0.03 | 0.06 | 0.13 | 0.19 | 0.19 | 0.19 |
| Screening | Consensus table + cited-only | 45 | 0.03 | 0.06 | 0.13 | 0.19 | 0.27 | 0.27 |
| Boolean search | Undermind | 40 | 0.11 | 0.22 | 0.44 | 0.60 | 0.78 | 0.78 |
| Boolean search | Consensus table | 35 | 0.11 | 0.22 | 0.42 | 0.60 | 0.71 | 0.71 |
| Boolean search | Consensus table + cited-only | 41 | 0.11 | 0.22 | 0.42 | 0.60 | 0.82 | 0.82 |
| Library WTP | Undermind | 29 | 0.18 | 0.36 | 0.68 | 0.86 | 0.86 | 0.86 |
| Library WTP | Consensus table | 34 | 0.18 | 0.36 | 0.61 | 0.82 | 0.82 | 0.82 |
| Library WTP | Consensus table + cited-only | 40 | 0.18 | 0.36 | 0.61 | 0.82 | 0.86 | 0.86 |
| OpenAlex for SRs | Undermind | 10 | 0.56 | 0.78 | 0.78 | 0.78 | 0.78 | 0.78 |
| OpenAlex for SRs | Consensus table | 20 | 0.56 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| OpenAlex for SRs | Consensus table + cited-only | 29 | 0.56 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |

## nDCG@k

| Topic | Run | List length | @5 | @10 | @20 | @30 | @50 | Full list |
|---|---|---|---|---|---|---|---|---|
| Screening | Undermind | 173 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.98 |
| Screening | Consensus table | 30 | 1.00 | 1.00 | 1.00 | 1.00 | 0.71 | 1.00 |
| Screening | Consensus table + cited-only | 45 | 1.00 | 1.00 | 1.00 | 1.00 | 0.89 | 0.96 |
| Boolean search | Undermind | 40 | 1.00 | 1.00 | 1.00 | 0.95 | 0.84 | 0.93 |
| Boolean search | Consensus table | 35 | 1.00 | 1.00 | 0.97 | 0.93 | 0.78 | 0.94 |
| Boolean search | Consensus table + cited-only | 41 | 1.00 | 1.00 | 0.97 | 0.93 | 0.86 | 0.94 |
| Library WTP | Undermind | 29 | 1.00 | 1.00 | 0.97 | 0.90 | 0.83 | 0.91 |
| Library WTP | Consensus table | 34 | 1.00 | 1.00 | 0.91 | 0.88 | 0.83 | 0.88 |
| Library WTP | Consensus table + cited-only | 40 | 1.00 | 1.00 | 0.91 | 0.88 | 0.88 | 0.90 |
| OpenAlex for SRs | Undermind | 10 | 1.00 | 0.91 | 0.76 | 0.67 | 0.67 | 0.91 |
| OpenAlex for SRs | Consensus table | 20 | 1.00 | 1.00 | 1.00 | 0.88 | 0.88 | 1.00 |
| OpenAlex for SRs | Consensus table + cited-only | 29 | 1.00 | 1.00 | 1.00 | 0.99 | 0.99 | 1.00 |

## Matched depth

Each topic is also cut at the length of the shorter list, so both services are scored on the same
number of positions and neither is penalised for empty places. *Undermind vs table*: k = the shorter
of Undermind's list and Consensus's ranked table. *Undermind vs table + cited-only*: k = the shorter
of Undermind's list and the Consensus table plus cited-only papers.

| Topic | Comparison | k | Run | P@k | R@k | nDCG@k | Relevant in top k |
|---|---|---|---|---|---|---|---|
| Screening | Undermind vs table | 30 | Undermind | 1.00 | 0.19 | 1.000 | 30 |
| Screening | Undermind vs table | 30 | Consensus table | 1.00 | 0.19 | 1.000 | 30 |
| Screening | Undermind vs table + cited-only | 45 | Undermind | 1.00 | 0.29 | 1.000 | 45 |
| Screening | Undermind vs table + cited-only | 45 | Consensus table + cited-only | 0.93 | 0.27 | 0.958 | 42 |
| Boolean search | Undermind vs table | 35 | Undermind | 0.89 | 0.69 | 0.939 | 31 |
| Boolean search | Undermind vs table | 35 | Consensus table | 0.91 | 0.71 | 0.941 | 32 |
| Boolean search | Undermind vs table + cited-only | 40 | Undermind | 0.88 | 0.78 | 0.933 | 35 |
| Boolean search | Undermind vs table + cited-only | 40 | Consensus table + cited-only | 0.93 | 0.82 | 0.946 | 37 |
| Library WTP | Undermind vs table | 29 | Undermind | 0.83 | 0.86 | 0.910 | 24 |
| Library WTP | Undermind vs table | 29 | Consensus table | 0.76 | 0.79 | 0.864 | 22 |
| Library WTP | Undermind vs table + cited-only | 29 | Undermind | 0.83 | 0.86 | 0.910 | 24 |
| Library WTP | Undermind vs table + cited-only | 29 | Consensus table + cited-only | 0.76 | 0.79 | 0.864 | 22 |
| OpenAlex for SRs | Undermind vs table | 10 | Undermind | 0.70 | 0.78 | 0.905 | 7 |
| OpenAlex for SRs | Undermind vs table | 10 | Consensus table | 0.90 | 1.00 | 0.998 | 9 |
| OpenAlex for SRs | Undermind vs table + cited-only | 10 | Undermind | 0.70 | 0.78 | 0.905 | 7 |
| OpenAlex for SRs | Undermind vs table + cited-only | 10 | Consensus table + cited-only | 0.90 | 1.00 | 0.998 | 9 |

## Summary

| Topic | Relevant in pool | Undermind found | Consensus table found | Table + cited-only found |
|---|---|---|---|---|
| Screening | 154 | 151 of 173 | 30 of 30 | 42 of 45 |
| Boolean search | 45 | 35 of 40 | 32 of 35 | 37 of 41 |
| Library WTP | 28 | 24 of 29 | 23 of 34 | 24 of 40 |
| OpenAlex for SRs | 9 | 7 of 10 | 9 of 20 | 9 of 29 |

Screening D2c was built post hoc (see that experiment's `analysis/POSTHOC_D2_CITED.md`) and adds one
new grade-2 work, so its relevant set is 155; the other screening rows use the pre-registered 154.
