# Results

Pool: 54 works after deduplication: 31 at grade 2 (meet the inclusion criterion), 23 at grade 1, 0 at grade 0. Judgements are provisional LLM judgements (see judgements/README.md).

Strict measures count grade 2 only. P = precision; R = relative recall against the pool's 31 grade-2 works (the union of the runs, not all relevant literature); nDCG uses gains 3/1/0. Positions past the end of a list count as non-relevant, which penalises short lists. D2 is the primary Consensus list; D2c is secondary (protocol section 5.2, C5).

## Each run at each cut-off

| Run | List length | k | P@k | R@k | nDCG@k | Grade-2 works in top k | Lenient P@k |
|---|---|---|---|---|---|---|---|
| D1 | 36 | 10 | 1.00 | 0.32 | 1.000 | 10 | 1.00 |
| D1 | 36 | 20 | 0.95 | 0.61 | 0.978 | 19 | 1.00 |
| D1 | 36 | 30 | 0.83 | 0.81 | 0.923 | 25 | 1.00 |
| D1 | 36 | 36 | 0.75 | 0.87 | 0.934 | 27 | 0.97 |
| D1 | 36 | 40 | 0.68 | 0.87 | 0.911 | 27 | 0.88 |
| D1 | 36 | 50 | 0.54 | 0.87 | 0.859 | 27 | 0.70 |
| D2 | 30 | 10 | 0.90 | 0.29 | 0.951 | 9 | 1.00 |
| D2 | 30 | 20 | 0.95 | 0.61 | 0.968 | 19 | 1.00 |
| D2 | 30 | 30 | 0.80 | 0.77 | 0.898 | 24 | 1.00 |
| D2 | 30 | 40 | 0.60 | 0.77 | 0.827 | 24 | 0.75 |
| D2 | 30 | 50 | 0.48 | 0.77 | 0.780 | 24 | 0.60 |
| D2c | 49 | 10 | 0.90 | 0.29 | 0.951 | 9 | 1.00 |
| D2c | 49 | 20 | 0.95 | 0.61 | 0.968 | 19 | 1.00 |
| D2c | 49 | 30 | 0.80 | 0.77 | 0.898 | 24 | 1.00 |
| D2c | 49 | 40 | 0.62 | 0.81 | 0.892 | 25 | 0.95 |
| D2c | 49 | 49 | 0.53 | 0.84 | 0.903 | 26 | 0.94 |
| D2c | 49 | 50 | 0.52 | 0.84 | 0.898 | 26 | 0.92 |

## Grade composition of each full list

| Run | Works | Grade 2 | Grade 1 | Grade 0 | Duplicate positions |
|---|---|---|---|---|---|
| D1 | 35 | 27 | 8 | 0 | 1 |
| D2 | 30 | 24 | 6 | 0 | 0 |
| D2c | 46 | 26 | 20 | 0 | 3 |

## Overlap, D1 and D2

- All works: 22 shared of 43 (Jaccard 0.51).
- Grade-2 works: 21 found by both, 6 by D1 only, 3 by D2 only (Jaccard 0.70).

### Grade-2 works found by D1 and not by D2 (6)

- rank 19: W019 Large language models streamline automated systematic review: A preliminary study (2025)
- rank 21: W021 Enhancing systematic reviews in orthodontics: a comparative examination of GPT-3.5 and GPT-4 for generating PICO-based queries with tailored prompts and configurations. (2024)
- rank 25: W025 The Use of Generative Artificial Intelligence in Systematic Literature Reviews: A Rapid Review of the Literature. (2026)
- rank 28: W028 Towards the use of LLMs to generate search strings in Systematic Literature Review in Software Engineering: How the medical field is studying the uses of LLMs to elaborate search strings (2026)
- rank 31: W031 The Utility of Artificial Intelligence for Systematic Reviews and Boolean Query Formulation and Translation (2023)
- rank 35: W034 Use of generative artificial intelligence in medical libraries: A scoping review (2026)

### Grade-2 works found by D2 and not by D1 (3)

- rank 12: W037 Evaluating the utility of large language models in generating search strings for systematic reviews in anesthesiology (2025)
- rank 22: W039 Evaluation of a Popular Large Language Model in Orthopedic Literature Review (2025)
- rank 28: W042 A Collection of Systematic Reviews in Computer Science (None)


## Overlap, D1 and D2c

- All works: 27 shared of 54 (Jaccard 0.50).
- Grade-2 works: 22 found by both, 5 by D1 only, 4 by D2c only (Jaccard 0.71).

### Grade-2 works found by D1 and not by D2c (5)

- rank 19: W019 Large language models streamline automated systematic review: A preliminary study (2025)
- rank 21: W021 Enhancing systematic reviews in orthodontics: a comparative examination of GPT-3.5 and GPT-4 for generating PICO-based queries with tailored prompts and configurations. (2024)
- rank 25: W025 The Use of Generative Artificial Intelligence in Systematic Literature Reviews: A Rapid Review of the Literature. (2026)
- rank 28: W028 Towards the use of LLMs to generate search strings in Systematic Literature Review in Software Engineering: How the medical field is studying the uses of LLMs to elaborate search strings (2026)
- rank 31: W031 The Utility of Artificial Intelligence for Systematic Reviews and Boolean Query Formulation and Translation (2023)

### Grade-2 works found by D2c and not by D1 (4)

- rank 12: W037 Evaluating the utility of large language models in generating search strings for systematic reviews in anesthesiology (2025)
- rank 22: W039 Evaluation of a Popular Large Language Model in Orthopedic Literature Review (2025)
- rank 28: W042 A Collection of Systematic Reviews in Computer Science (None)
- rank 32: W044 The role of ChatGPT in developing systematic literature searches: an evidence summary (2024)

## Reviews and primary studies (protocol section 9)

Grade-2 works split into evidence syntheses (rule S5 or S10) and primary empirical studies.

| Run | Reviews found | Primary studies found |
|---|---|---|
| D1 | 3 of 4 | 24 of 27 |
| D2 | 0 of 4 | 24 of 27 |
| D2c | 2 of 4 | 24 of 27 |

## Sensitivity (fixed in the protocol)

**S1. Multi-stage studies regraded 1:** 3 grade-2 works carry rule S1; grade-2 works fall from 31 to 28.

| Run | k | P@k | R@k | nDCG@k | P@k (alt) | R@k (alt) | nDCG@k (alt) |
|---|---|---|---|---|---|---|---|
| D1 | 20 | 0.95 | 0.61 | 0.978 | 0.85 | 0.61 | 0.932 |
| D1 | 36 | 0.75 | 0.87 | 0.934 | 0.69 | 0.89 | 0.940 |
| D1 | 50 | 0.54 | 0.87 | 0.859 | 0.50 | 0.89 | 0.861 |
| D2 | 20 | 0.95 | 0.61 | 0.968 | 0.90 | 0.64 | 0.939 |
| D2 | 30 | 0.80 | 0.77 | 0.898 | 0.73 | 0.79 | 0.885 |
| D2 | 50 | 0.48 | 0.77 | 0.780 | 0.44 | 0.79 | 0.776 |
| D2c | 20 | 0.95 | 0.61 | 0.968 | 0.90 | 0.64 | 0.939 |
| D2c | 49 | 0.53 | 0.84 | 0.903 | 0.49 | 0.86 | 0.904 |
| D2c | 50 | 0.52 | 0.84 | 0.898 | 0.48 | 0.86 | 0.899 |

**S3. Studies of search-strategy components only regraded 1:** 2 grade-2 works carry rule S3; grade-2 works fall from 31 to 29.

| Run | k | P@k | R@k | nDCG@k | P@k (alt) | R@k (alt) | nDCG@k (alt) |
|---|---|---|---|---|---|---|---|
| D1 | 20 | 0.95 | 0.61 | 0.978 | 0.90 | 0.62 | 0.955 |
| D1 | 36 | 0.75 | 0.87 | 0.934 | 0.69 | 0.86 | 0.928 |
| D1 | 50 | 0.54 | 0.87 | 0.859 | 0.50 | 0.86 | 0.851 |
| D2 | 20 | 0.95 | 0.61 | 0.968 | 0.85 | 0.59 | 0.925 |
| D2 | 30 | 0.80 | 0.77 | 0.898 | 0.73 | 0.76 | 0.877 |
| D2 | 50 | 0.48 | 0.77 | 0.780 | 0.44 | 0.76 | 0.771 |
| D2c | 20 | 0.95 | 0.61 | 0.968 | 0.85 | 0.59 | 0.925 |
| D2c | 49 | 0.53 | 0.84 | 0.903 | 0.49 | 0.83 | 0.897 |
| D2c | 50 | 0.52 | 0.84 | 0.898 | 0.48 | 0.83 | 0.892 |

**S2.** Undermind's written summary has no numbered ranked list, so S2 could not be computed.
