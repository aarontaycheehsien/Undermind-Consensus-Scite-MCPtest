# Results

Pool: 42 works after deduplication: 20 at grade 2 (meet the inclusion criterion), 21 at grade 1, 1 at grade 0. Judgements are provisional LLM judgements (see judgements/README.md).

Strict measures count grade 2 only. P = precision; R = relative recall against the pool's 20 grade-2 works (the union of the runs, not all relevant literature); nDCG uses gains 3/1/0. Positions past the end of a list count as non-relevant, which penalises short lists. D2 is the primary Consensus list; D2c is secondary (protocol section 5.2, C5).

## Each run at each cut-off

| Run | List length | k | P@k | R@k | nDCG@k | Grade-2 works in top k | Lenient P@k |
|---|---|---|---|---|---|---|---|
| D1 | 30 | 10 | 1.00 | 0.50 | 1.000 | 10 | 1.00 |
| D1 | 30 | 20 | 0.75 | 0.75 | 0.836 | 15 | 0.80 |
| D1 | 30 | 30 | 0.57 | 0.85 | 0.869 | 17 | 0.80 |
| D1 | 30 | 40 | 0.42 | 0.85 | 0.802 | 17 | 0.60 |
| D1 | 30 | 50 | 0.34 | 0.85 | 0.796 | 17 | 0.48 |
| D2 | 29 | 10 | 0.90 | 0.45 | 0.931 | 9 | 0.90 |
| D2 | 29 | 20 | 0.80 | 0.80 | 0.876 | 16 | 0.90 |
| D2 | 29 | 29 | 0.55 | 0.80 | 0.850 | 16 | 0.79 |
| D2 | 29 | 30 | 0.53 | 0.80 | 0.843 | 16 | 0.77 |
| D2 | 29 | 40 | 0.40 | 0.80 | 0.778 | 16 | 0.57 |
| D2 | 29 | 50 | 0.32 | 0.80 | 0.772 | 16 | 0.46 |
| D2c | 38 | 10 | 0.90 | 0.45 | 0.931 | 9 | 0.90 |
| D2c | 38 | 20 | 0.80 | 0.80 | 0.876 | 16 | 0.90 |
| D2c | 38 | 30 | 0.57 | 0.85 | 0.869 | 17 | 0.80 |
| D2c | 38 | 38 | 0.45 | 0.85 | 0.869 | 17 | 0.82 |
| D2c | 38 | 40 | 0.42 | 0.85 | 0.856 | 17 | 0.78 |
| D2c | 38 | 50 | 0.34 | 0.85 | 0.850 | 17 | 0.62 |

## Grade composition of each full list

| Run | Works | Grade 2 | Grade 1 | Grade 0 | Duplicate positions |
|---|---|---|---|---|---|
| D1 | 24 | 17 | 7 | 0 | 6 |
| D2 | 23 | 16 | 7 | 0 | 6 |
| D2c | 32 | 17 | 14 | 1 | 6 |

## Overlap, D1 and D2

- All works: 14 shared of 33 (Jaccard 0.42).
- Grade-2 works: 14 found by both, 3 by D1 only, 2 by D2 only (Jaccard 0.74).

### Grade-2 works found by D1 and not by D2 (3)

- rank 10: W010 A Conjoint Analysis of Reference Services in Academic Libraries. (1994)
- rank 21: W017 Ökonomischer Mehrwert von Bibliotheken, aufgezeigt anhand ausgewählter Dienste der Zentral- und Hochschulbibliothek Luzern (2011)
- rank 30: W024 CAPM User Benefits Study (2011)

### Grade-2 works found by D2 and not by D1 (2)

- rank 16: W025 Characteristics of Interlibrary Loan Usage in the Small College Library (1991)
- rank 19: W027 The Role of the Academic Library in Facilitating Research: Perceptions of Postgraduate Students (2007)


## Overlap, D1 and D2c

- All works: 14 shared of 42 (Jaccard 0.33).
- Grade-2 works: 14 found by both, 3 by D1 only, 3 by D2c only (Jaccard 0.70).

### Grade-2 works found by D1 and not by D2c (3)

- rank 10: W010 A Conjoint Analysis of Reference Services in Academic Libraries. (1994)
- rank 21: W017 Ökonomischer Mehrwert von Bibliotheken, aufgezeigt anhand ausgewählter Dienste der Zentral- und Hochschulbibliothek Luzern (2011)
- rank 30: W024 CAPM User Benefits Study (2011)

### Grade-2 works found by D2c and not by D1 (3)

- rank 16: W025 Characteristics of Interlibrary Loan Usage in the Small College Library (1991)
- rank 19: W027 The Role of the Academic Library in Facilitating Research: Perceptions of Postgraduate Students (2007)
- rank 30: W034 Charging for registration at the Delta State University Library (2005)

## Reviews and primary studies (protocol section 9)

Grade-2 works split into evidence syntheses (rule S5 or S10) and primary empirical studies.

| Run | Reviews found | Primary studies found |
|---|---|---|
| D1 | 0 of 0 | 17 of 20 |
| D2 | 0 of 0 | 16 of 20 |
| D2c | 0 of 0 | 17 of 20 |

## Sensitivity (fixed in the protocol)

**S1. Studies covering several library types regraded 1:** 1 grade-2 works carry rule S1; grade-2 works fall from 20 to 19.

| Run | k | P@k | R@k | nDCG@k | P@k (alt) | R@k (alt) | nDCG@k (alt) |
|---|---|---|---|---|---|---|---|
| D1 | 20 | 0.75 | 0.75 | 0.836 | 0.75 | 0.79 | 0.854 |
| D1 | 30 | 0.57 | 0.85 | 0.869 | 0.53 | 0.84 | 0.867 |
| D1 | 50 | 0.34 | 0.85 | 0.797 | 0.32 | 0.84 | 0.793 |
| D2 | 20 | 0.80 | 0.80 | 0.876 | 0.80 | 0.84 | 0.895 |
| D2 | 29 | 0.55 | 0.80 | 0.850 | 0.55 | 0.84 | 0.867 |
| D2 | 50 | 0.32 | 0.80 | 0.772 | 0.32 | 0.84 | 0.786 |
| D2c | 20 | 0.80 | 0.80 | 0.876 | 0.80 | 0.84 | 0.895 |
| D2c | 38 | 0.45 | 0.85 | 0.869 | 0.45 | 0.89 | 0.885 |
| D2c | 50 | 0.34 | 0.85 | 0.850 | 0.34 | 0.89 | 0.865 |

**S3. Studies using only direct willingness-to-pay questions regraded 1:** 2 grade-2 works carry rule S3; grade-2 works fall from 20 to 18.

| Run | k | P@k | R@k | nDCG@k | P@k (alt) | R@k (alt) | nDCG@k (alt) |
|---|---|---|---|---|---|---|---|
| D1 | 20 | 0.75 | 0.75 | 0.836 | 0.70 | 0.78 | 0.850 |
| D1 | 30 | 0.57 | 0.85 | 0.869 | 0.53 | 0.89 | 0.884 |
| D1 | 50 | 0.34 | 0.85 | 0.797 | 0.32 | 0.89 | 0.807 |
| D2 | 20 | 0.80 | 0.80 | 0.876 | 0.70 | 0.78 | 0.869 |
| D2 | 29 | 0.55 | 0.80 | 0.850 | 0.48 | 0.78 | 0.843 |
| D2 | 50 | 0.32 | 0.80 | 0.772 | 0.28 | 0.78 | 0.763 |
| D2c | 20 | 0.80 | 0.80 | 0.876 | 0.70 | 0.78 | 0.869 |
| D2c | 38 | 0.45 | 0.85 | 0.869 | 0.39 | 0.83 | 0.863 |
| D2c | 50 | 0.34 | 0.85 | 0.850 | 0.30 | 0.83 | 0.843 |

**S2.** Undermind's written summary has no numbered ranked list, so S2 could not be computed.
