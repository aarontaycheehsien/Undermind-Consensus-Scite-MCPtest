# Results

Pool: 50 works after deduplication: 45 at grade 2 (meet the inclusion criterion), 5 at grade 1, 0 at grade 0. Judgements are provisional LLM judgements (see judgements/README.md).

Strict measures count grade 2 only. P = precision; R = relative recall against the pool's 45 grade-2 works (the union of the runs, not all relevant literature); nDCG uses gains 3/1/0. Positions past the end of a list count as non-relevant, which penalises short lists. D2 is the primary Consensus list; D2c is secondary (protocol section 5.2, C5).

## Each run at each cut-off

| Run | List length | k | P@k | R@k | nDCG@k | Grade-2 works in top k | Lenient P@k |
|---|---|---|---|---|---|---|---|
| D1 | 40 | 10 | 1.00 | 0.22 | 1.000 | 10 | 1.00 |
| D1 | 40 | 20 | 1.00 | 0.44 | 1.000 | 20 | 1.00 |
| D1 | 40 | 30 | 0.90 | 0.60 | 0.947 | 27 | 0.97 |
| D1 | 40 | 40 | 0.88 | 0.78 | 0.933 | 35 | 0.97 |
| D1 | 40 | 50 | 0.70 | 0.78 | 0.841 | 35 | 0.78 |
| D2 | 35 | 10 | 1.00 | 0.22 | 1.000 | 10 | 1.00 |
| D2 | 35 | 20 | 0.95 | 0.42 | 0.965 | 19 | 0.95 |
| D2 | 35 | 30 | 0.90 | 0.60 | 0.934 | 27 | 0.93 |
| D2 | 35 | 35 | 0.91 | 0.71 | 0.941 | 32 | 0.94 |
| D2 | 35 | 40 | 0.80 | 0.71 | 0.861 | 32 | 0.82 |
| D2 | 35 | 50 | 0.64 | 0.71 | 0.776 | 32 | 0.66 |
| D2c | 41 | 10 | 1.00 | 0.22 | 1.000 | 10 | 1.00 |
| D2c | 41 | 20 | 0.95 | 0.42 | 0.965 | 19 | 0.95 |
| D2c | 41 | 30 | 0.90 | 0.60 | 0.934 | 27 | 0.93 |
| D2c | 41 | 40 | 0.93 | 0.82 | 0.946 | 37 | 0.95 |
| D2c | 41 | 41 | 0.90 | 0.82 | 0.936 | 37 | 0.95 |
| D2c | 41 | 50 | 0.74 | 0.82 | 0.858 | 37 | 0.78 |

## Grade composition of each full list

| Run | Works | Grade 2 | Grade 1 | Grade 0 | Duplicate positions |
|---|---|---|---|---|---|
| D1 | 39 | 35 | 4 | 0 | 1 |
| D2 | 33 | 32 | 1 | 0 | 2 |
| D2c | 39 | 37 | 2 | 0 | 2 |

## Overlap, D1 and D2

- All works: 26 shared of 46 (Jaccard 0.57).
- Grade-2 works: 25 found by both, 10 by D1 only, 7 by D2 only (Jaccard 0.60).

### Grade-2 works found by D1 and not by D2 (10)

- rank 16: W016 Chatbots for Conducting Systematic Reviews in Pediatric Dentistry. (2025)
- rank 23: W023 Large language models streamline automated systematic review: A preliminary study (2025)
- rank 27: W026 GEAR-Up: Generative AI and External Knowledge-based Retrieval Upgrading Scholarly Article Searches for Systematic Reviews (2023)
- rank 32: W031 AI-assisted search strategy construction with step-by-step instructions to execute and manage searches across major databases (2025)
- rank 34: W033 PICOT questions and search strategies formulation: A novel approach using artificial intelligence automation (2024)
- rank 35: W034 Artificial Intelligence Tools for Automating Evidence Synthesis: Scoping Review (2025)
- rank 36: W035 AI‐Augmented Search for Systematic Reviews: A Comparative Analysis (2025)
- rank 37: W036 Development of search strategies for systematic reviews in health using ChatGPT: a critical analysis (2024)
- rank 39: W038 Inteligência artificial no levantamento bibliográfico em bases de dados científicos (2025)
- rank 40: W039 Use of generative artificial intelligence in medical libraries: A scoping review (2026)

### Grade-2 works found by D2 and not by D1 (7)

- rank 7: W040 Evaluating the utility of large language models in generating search strings for systematic reviews in anesthesiology (2025)
- rank 22: W041 Assessing the Efficacy of ChatGPT Versus Human Researchers in Identifying Relevant Studies on mHealth Interventions... (2024)
- rank 23: W042 Evaluation of a Popular Large Language Model in Orthopedic Literature Review: Comparison to Previously Published Reviews (2025)
- rank 27: W043 A Collection of Systematic Reviews in Computer Science (None)
- rank 29: W044 Large language models for conducting systematic reviews: on the rise, but not yet ready for use—a scoping review (2025)
- rank 31: W045 Role of Generative Artificial Intelligence in Assisting Systematic Review Process in Health Research: A Systematic Review (2025)
- rank 34: W046 Artificial intelligence tools for evidence synthesis in the biomedical field: A living rapid review and evidence map (2026)


## Overlap, D1 and D2c

- All works: 28 shared of 50 (Jaccard 0.56).
- Grade-2 works: 27 found by both, 8 by D1 only, 10 by D2c only (Jaccard 0.60).

### Grade-2 works found by D1 and not by D2c (8)

- rank 23: W023 Large language models streamline automated systematic review: A preliminary study (2025)
- rank 27: W026 GEAR-Up: Generative AI and External Knowledge-based Retrieval Upgrading Scholarly Article Searches for Systematic Reviews (2023)
- rank 32: W031 AI-assisted search strategy construction with step-by-step instructions to execute and manage searches across major databases (2025)
- rank 34: W033 PICOT questions and search strategies formulation: A novel approach using artificial intelligence automation (2024)
- rank 35: W034 Artificial Intelligence Tools for Automating Evidence Synthesis: Scoping Review (2025)
- rank 36: W035 AI‐Augmented Search for Systematic Reviews: A Comparative Analysis (2025)
- rank 37: W036 Development of search strategies for systematic reviews in health using ChatGPT: a critical analysis (2024)
- rank 40: W039 Use of generative artificial intelligence in medical libraries: A scoping review (2026)

### Grade-2 works found by D2c and not by D1 (10)

- rank 7: W040 Evaluating the utility of large language models in generating search strings for systematic reviews in anesthesiology (2025)
- rank 22: W041 Assessing the Efficacy of ChatGPT Versus Human Researchers in Identifying Relevant Studies on mHealth Interventions... (2024)
- rank 23: W042 Evaluation of a Popular Large Language Model in Orthopedic Literature Review: Comparison to Previously Published Reviews (2025)
- rank 27: W043 A Collection of Systematic Reviews in Computer Science (None)
- rank 29: W044 Large language models for conducting systematic reviews: on the rise, but not yet ready for use—a scoping review (2025)
- rank 31: W045 Role of Generative Artificial Intelligence in Assisting Systematic Review Process in Health Research: A Systematic Review (2025)
- rank 34: W046 Artificial intelligence tools for evidence synthesis in the biomedical field: A living rapid review and evidence map (2026)
- rank 37: W047 Scientific Knowledge Discovery in the Age of Large Language Models (2026)
- rank 39: W048 Accelerating clinical evidence synthesis with large language models (2025)
- rank 40: W049 A foundation model for human-AI collaboration in medical literature mining (2025)

## Reviews and primary studies (protocol section 9)

Grade-2 works split into evidence syntheses (rule S5 or S10) and primary empirical studies.

| Run | Reviews found | Primary studies found |
|---|---|---|
| D1 | 6 of 10 | 29 of 35 |
| D2 | 7 of 10 | 25 of 35 |
| D2c | 8 of 10 | 29 of 35 |

## Sensitivity (fixed in the protocol)

**S1. Multi-stage studies regraded 1:** 6 grade-2 works carry rule S1; grade-2 works fall from 45 to 39.

| Run | k | P@k | R@k | nDCG@k | P@k (alt) | R@k (alt) | nDCG@k (alt) |
|---|---|---|---|---|---|---|---|
| D1 | 20 | 1.00 | 0.44 | 1.000 | 0.90 | 0.46 | 0.950 |
| D1 | 40 | 0.88 | 0.78 | 0.933 | 0.80 | 0.82 | 0.898 |
| D1 | 50 | 0.70 | 0.78 | 0.841 | 0.64 | 0.82 | 0.852 |
| D2 | 20 | 0.95 | 0.42 | 0.965 | 0.90 | 0.46 | 0.943 |
| D2 | 35 | 0.91 | 0.71 | 0.941 | 0.86 | 0.77 | 0.911 |
| D2 | 50 | 0.64 | 0.71 | 0.776 | 0.60 | 0.77 | 0.799 |
| D2c | 20 | 0.95 | 0.42 | 0.965 | 0.90 | 0.46 | 0.943 |
| D2c | 41 | 0.90 | 0.82 | 0.936 | 0.78 | 0.82 | 0.895 |
| D2c | 50 | 0.74 | 0.82 | 0.858 | 0.64 | 0.82 | 0.853 |

**S3. Studies of search-strategy components only regraded 1:** 3 grade-2 works carry rule S3; grade-2 works fall from 45 to 42.

| Run | k | P@k | R@k | nDCG@k | P@k (alt) | R@k (alt) | nDCG@k (alt) |
|---|---|---|---|---|---|---|---|
| D1 | 20 | 1.00 | 0.44 | 1.000 | 0.95 | 0.45 | 0.978 |
| D1 | 40 | 0.88 | 0.78 | 0.933 | 0.82 | 0.79 | 0.906 |
| D1 | 50 | 0.70 | 0.78 | 0.841 | 0.66 | 0.79 | 0.841 |
| D2 | 20 | 0.95 | 0.42 | 0.965 | 0.85 | 0.40 | 0.918 |
| D2 | 35 | 0.91 | 0.71 | 0.941 | 0.83 | 0.69 | 0.894 |
| D2 | 50 | 0.64 | 0.71 | 0.776 | 0.58 | 0.69 | 0.759 |
| D2c | 20 | 0.95 | 0.42 | 0.965 | 0.85 | 0.40 | 0.918 |
| D2c | 41 | 0.90 | 0.82 | 0.936 | 0.83 | 0.81 | 0.893 |
| D2c | 50 | 0.74 | 0.82 | 0.858 | 0.68 | 0.81 | 0.844 |

**S2.** Undermind's written summary has no numbered ranked list, so S2 could not be computed.
