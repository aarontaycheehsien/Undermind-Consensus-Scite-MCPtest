# Results

Pool: 23 works after deduplication: 12 at grade 2 (meet the inclusion criterion), 11 at grade 1, 0 at grade 0. Judgements are provisional LLM judgements (see judgements/README.md).

Strict measures count grade 2 only. P = precision; R = relative recall against the pool's 12 grade-2 works (the union of the runs, not all relevant literature); nDCG uses gains 3/1/0. Positions past the end of a list count as non-relevant, which penalises short lists. D2 is the primary Consensus list; D2c is secondary (protocol section 5.2, C5).

## Each run at each cut-off

| Run | List length | k | P@k | R@k | nDCG@k | Grade-2 works in top k | Lenient P@k |
|---|---|---|---|---|---|---|---|
| D1 | 11 | 10 | 0.70 | 0.58 | 0.867 | 7 | 1.00 |
| D1 | 11 | 11 | 0.64 | 0.58 | 0.836 | 7 | 1.00 |
| D1 | 11 | 20 | 0.35 | 0.58 | 0.702 | 7 | 0.55 |
| D1 | 11 | 30 | 0.23 | 0.58 | 0.676 | 7 | 0.37 |
| D1 | 11 | 40 | 0.17 | 0.58 | 0.676 | 7 | 0.28 |
| D1 | 11 | 50 | 0.14 | 0.58 | 0.676 | 7 | 0.22 |
| D2 | 11 | 10 | 1.00 | 0.83 | 1.000 | 10 | 1.00 |
| D2 | 11 | 11 | 1.00 | 0.92 | 1.000 | 11 | 1.00 |
| D2 | 11 | 20 | 0.55 | 0.92 | 0.840 | 11 | 0.55 |
| D2 | 11 | 30 | 0.37 | 0.92 | 0.809 | 11 | 0.37 |
| D2 | 11 | 40 | 0.28 | 0.92 | 0.809 | 11 | 0.28 |
| D2 | 11 | 50 | 0.22 | 0.92 | 0.809 | 11 | 0.22 |
| D2c | 20 | 10 | 1.00 | 0.83 | 1.000 | 10 | 1.00 |
| D2c | 20 | 20 | 0.60 | 1.00 | 0.981 | 12 | 0.95 |
| D2c | 20 | 30 | 0.40 | 1.00 | 0.945 | 12 | 0.63 |
| D2c | 20 | 40 | 0.30 | 1.00 | 0.945 | 12 | 0.47 |
| D2c | 20 | 50 | 0.24 | 1.00 | 0.945 | 12 | 0.38 |

## Grade composition of each full list

| Run | Works | Grade 2 | Grade 1 | Grade 0 | Duplicate positions |
|---|---|---|---|---|---|
| D1 | 11 | 7 | 4 | 0 | 0 |
| D2 | 11 | 11 | 0 | 0 | 0 |
| D2c | 19 | 12 | 7 | 0 | 1 |

## Overlap, D1 and D2

- All works: 7 shared of 15 (Jaccard 0.47).
- Grade-2 works: 7 found by both, 0 by D1 only, 4 by D2 only (Jaccard 0.64).

### Grade-2 works found by D1 and not by D2 (0)


### Grade-2 works found by D2 and not by D1 (4)

- rank 6: W012 The hunt for the last relevant paper: blending the best of humans and AI (2025)
- rank 7: W013 A comparison of preprint search aggregators: comprehensive identification of preprints in the information retrieval stage of evidence syntheses (2026)
- rank 8: W014 Enhancing the scope of the Trials to Publications tool by identifying ClinicalTrial.gov registry mentions in full-text (2026)
- rank 10: W015 Toward Reliable Forward Snowballing in Systematic Literature Reviews: A Comparative Study and Framework Proposal (2025)


## Overlap, D1 and D2c

- All works: 7 shared of 23 (Jaccard 0.30).
- Grade-2 works: 7 found by both, 0 by D1 only, 5 by D2c only (Jaccard 0.58).

### Grade-2 works found by D1 and not by D2c (0)


### Grade-2 works found by D2c and not by D1 (5)

- rank 6: W012 The hunt for the last relevant paper: blending the best of humans and AI (2025)
- rank 7: W013 A comparison of preprint search aggregators: comprehensive identification of preprints in the information retrieval stage of evidence syntheses (2026)
- rank 8: W014 Enhancing the scope of the Trials to Publications tool by identifying ClinicalTrial.gov registry mentions in full-text (2026)
- rank 10: W015 Toward Reliable Forward Snowballing in Systematic Literature Reviews: A Comparative Study and Framework Proposal (2025)
- rank 19: W022 Two Vocabularies, One Phenomenon: Metadata Bias in AI Evidence Synthesis on Fertility Decline (2026)

## Reviews and primary studies (protocol section 9)

Grade-2 works split into evidence syntheses (rule S5 or S10) and primary empirical studies.

| Run | Reviews found | Primary studies found |
|---|---|---|
| D1 | 0 of 0 | 7 of 12 |
| D2 | 0 of 0 | 11 of 12 |
| D2c | 0 of 0 | 12 of 12 |

## Sensitivity (fixed in the protocol)

**S1. Multi-source comparisons regraded 1:** 8 grade-2 works carry rule S1; grade-2 works fall from 12 to 4.

| Run | k | P@k | R@k | nDCG@k | P@k (alt) | R@k (alt) | nDCG@k (alt) |
|---|---|---|---|---|---|---|---|
| D1 | 11 | 0.64 | 0.58 | 0.836 | 0.27 | 0.75 | 0.825 |
| D1 | 20 | 0.35 | 0.58 | 0.702 | 0.15 | 0.75 | 0.674 |
| D1 | 50 | 0.14 | 0.58 | 0.676 | 0.06 | 0.75 | 0.639 |
| D2 | 11 | 1.00 | 0.92 | 1.000 | 0.27 | 0.75 | 0.728 |
| D2 | 20 | 0.55 | 0.92 | 0.840 | 0.15 | 0.75 | 0.596 |
| D2 | 50 | 0.22 | 0.92 | 0.809 | 0.06 | 0.75 | 0.565 |
| D2c | 20 | 0.60 | 1.00 | 0.981 | 0.20 | 1.00 | 0.795 |
| D2c | 50 | 0.24 | 1.00 | 0.945 | 0.08 | 1.00 | 0.754 |

**S3. Evaluations of tools built on openalex regraded 1:** 1 grade-2 works carry rule S3; grade-2 works fall from 12 to 11.

| Run | k | P@k | R@k | nDCG@k | P@k (alt) | R@k (alt) | nDCG@k (alt) |
|---|---|---|---|---|---|---|---|
| D1 | 11 | 0.64 | 0.58 | 0.836 | 0.55 | 0.55 | 0.790 |
| D1 | 20 | 0.35 | 0.58 | 0.702 | 0.30 | 0.55 | 0.685 |
| D1 | 50 | 0.14 | 0.58 | 0.676 | 0.12 | 0.55 | 0.659 |
| D2 | 11 | 1.00 | 0.92 | 1.000 | 0.91 | 0.91 | 0.958 |
| D2 | 20 | 0.55 | 0.92 | 0.840 | 0.50 | 0.91 | 0.831 |
| D2 | 50 | 0.22 | 0.92 | 0.809 | 0.20 | 0.91 | 0.799 |
| D2c | 20 | 0.60 | 1.00 | 0.981 | 0.55 | 1.00 | 0.977 |
| D2c | 50 | 0.24 | 1.00 | 0.945 | 0.22 | 1.00 | 0.939 |

**S2.** Undermind's written summary has no numbered ranked list, so S2 could not be computed.
