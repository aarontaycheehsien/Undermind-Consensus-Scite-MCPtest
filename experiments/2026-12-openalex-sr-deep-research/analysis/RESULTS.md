# Results

Pool: 30 works after deduplication: 9 at grade 2 (meet the inclusion criterion), 21 at grade 1, 0 at grade 0. Judgements are provisional LLM judgements (see judgements/README.md).

Strict measures count grade 2 only. P = precision; R = relative recall against the pool's 9 grade-2 works (the union of the runs, not all relevant literature); nDCG uses gains 3/1/0. Positions past the end of a list count as non-relevant, which penalises short lists. D2 is the primary Consensus list; D2c is secondary (protocol section 5.2, C5).

## Each run at each cut-off

| Run | List length | k | P@k | R@k | nDCG@k | Grade-2 works in top k | Lenient P@k |
|---|---|---|---|---|---|---|---|
| D1 | 10 | 10 | 0.70 | 0.78 | 0.905 | 7 | 1.00 |
| D1 | 10 | 20 | 0.35 | 0.78 | 0.760 | 7 | 0.50 |
| D1 | 10 | 30 | 0.23 | 0.78 | 0.669 | 7 | 0.33 |
| D1 | 10 | 40 | 0.17 | 0.78 | 0.669 | 7 | 0.25 |
| D1 | 10 | 50 | 0.14 | 0.78 | 0.669 | 7 | 0.20 |
| D2 | 20 | 10 | 0.90 | 1.00 | 0.998 | 9 | 1.00 |
| D2 | 20 | 20 | 0.45 | 1.00 | 0.999 | 9 | 1.00 |
| D2 | 20 | 30 | 0.30 | 1.00 | 0.879 | 9 | 0.67 |
| D2 | 20 | 40 | 0.23 | 1.00 | 0.879 | 9 | 0.50 |
| D2 | 20 | 50 | 0.18 | 1.00 | 0.879 | 9 | 0.40 |
| D2c | 29 | 10 | 0.90 | 1.00 | 0.998 | 9 | 1.00 |
| D2c | 29 | 20 | 0.45 | 1.00 | 0.999 | 9 | 1.00 |
| D2c | 29 | 29 | 0.31 | 1.00 | 0.999 | 9 | 1.00 |
| D2c | 29 | 30 | 0.30 | 1.00 | 0.987 | 9 | 0.97 |
| D2c | 29 | 40 | 0.23 | 1.00 | 0.987 | 9 | 0.72 |
| D2c | 29 | 50 | 0.18 | 1.00 | 0.987 | 9 | 0.58 |

## Grade composition of each full list

| Run | Works | Grade 2 | Grade 1 | Grade 0 | Duplicate positions |
|---|---|---|---|---|---|
| D1 | 10 | 7 | 3 | 0 | 0 |
| D2 | 20 | 9 | 11 | 0 | 0 |
| D2c | 29 | 9 | 20 | 0 | 0 |

## Overlap, D1 and D2

- All works: 9 shared of 21 (Jaccard 0.43).
- Grade-2 works: 7 found by both, 0 by D1 only, 2 by D2 only (Jaccard 0.78).

### Grade-2 works found by D1 and not by D2 (0)


### Grade-2 works found by D2 and not by D1 (2)

- rank 3: W011 Automated evidence surveillance with AI-enabled preranking with cutoff in living guideline maintenance: a simulation study (2026)
- rank 10: W013 Orchestrating literature landscaping in drug discovery by coupling citation expansion with large language models (2026)


## Overlap, D1 and D2c

- All works: 9 shared of 30 (Jaccard 0.30).
- Grade-2 works: 7 found by both, 0 by D1 only, 2 by D2c only (Jaccard 0.78).

### Grade-2 works found by D1 and not by D2c (0)


### Grade-2 works found by D2c and not by D1 (2)

- rank 3: W011 Automated evidence surveillance with AI-enabled preranking with cutoff in living guideline maintenance: a simulation study (2026)
- rank 10: W013 Orchestrating literature landscaping in drug discovery by coupling citation expansion with large language models (2026)

## Reviews and primary studies (protocol section 9)

Grade-2 works split into evidence syntheses (rule S5 or S10) and primary empirical studies.

| Run | Reviews found | Primary studies found |
|---|---|---|
| D1 | 0 of 0 | 7 of 9 |
| D2 | 0 of 0 | 9 of 9 |
| D2c | 0 of 0 | 9 of 9 |

## Sensitivity (fixed in the protocol)

**S1. Multi-source comparisons regraded 1:** 4 grade-2 works carry rule S1; grade-2 works fall from 9 to 5.

| Run | k | P@k | R@k | nDCG@k | P@k (alt) | R@k (alt) | nDCG@k (alt) |
|---|---|---|---|---|---|---|---|
| D1 | 10 | 0.70 | 0.78 | 0.906 | 0.40 | 0.80 | 0.833 |
| D1 | 20 | 0.35 | 0.78 | 0.760 | 0.20 | 0.80 | 0.672 |
| D1 | 50 | 0.14 | 0.78 | 0.669 | 0.08 | 0.80 | 0.578 |
| D2 | 20 | 0.45 | 1.00 | 0.998 | 0.25 | 1.00 | 0.910 |
| D2 | 50 | 0.18 | 1.00 | 0.879 | 0.10 | 1.00 | 0.782 |
| D2c | 20 | 0.45 | 1.00 | 0.998 | 0.25 | 1.00 | 0.910 |
| D2c | 29 | 0.31 | 1.00 | 0.999 | 0.17 | 1.00 | 0.922 |
| D2c | 50 | 0.18 | 1.00 | 0.987 | 0.10 | 1.00 | 0.909 |

**S3. Evaluations of tools built on openalex regraded 1:** 3 grade-2 works carry rule S3; grade-2 works fall from 9 to 6.

| Run | k | P@k | R@k | nDCG@k | P@k (alt) | R@k (alt) | nDCG@k (alt) |
|---|---|---|---|---|---|---|---|
| D1 | 10 | 0.70 | 0.78 | 0.906 | 0.50 | 0.83 | 0.936 |
| D1 | 20 | 0.35 | 0.78 | 0.760 | 0.25 | 0.83 | 0.765 |
| D1 | 50 | 0.14 | 0.78 | 0.669 | 0.10 | 0.83 | 0.662 |
| D2 | 20 | 0.45 | 1.00 | 0.998 | 0.30 | 1.00 | 0.986 |
| D2 | 50 | 0.18 | 1.00 | 0.879 | 0.12 | 1.00 | 0.854 |
| D2c | 20 | 0.45 | 1.00 | 0.998 | 0.30 | 1.00 | 0.986 |
| D2c | 29 | 0.31 | 1.00 | 0.999 | 0.21 | 1.00 | 0.988 |
| D2c | 50 | 0.18 | 1.00 | 0.987 | 0.12 | 1.00 | 0.975 |

**S2.** Undermind's written summary has no numbered ranked list, so S2 could not be computed.
