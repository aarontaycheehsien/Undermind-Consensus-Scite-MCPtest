# Results

Pool: 43 works after deduplication: 28 at grade 2 (meet the inclusion criterion), 15 at grade 1, 0 at grade 0. Judgements are provisional LLM judgements (see judgements/README.md).

Strict measures count grade 2 only. P = precision; R = relative recall against the pool's 28 grade-2 works (the union of the runs, not all relevant literature); nDCG uses gains 3/1/0. Positions past the end of a list count as non-relevant, which penalises short lists. D2 is the primary Consensus list; D2c is secondary (protocol section 5.2, C5).

## Each run at each cut-off

| Run | List length | k | P@k | R@k | nDCG@k | Grade-2 works in top k | Lenient P@k |
|---|---|---|---|---|---|---|---|
| D1 | 29 | 10 | 1.00 | 0.36 | 1.000 | 10 | 1.00 |
| D1 | 29 | 20 | 0.95 | 0.68 | 0.968 | 19 | 0.95 |
| D1 | 29 | 29 | 0.83 | 0.86 | 0.910 | 24 | 0.90 |
| D1 | 29 | 30 | 0.80 | 0.86 | 0.903 | 24 | 0.87 |
| D1 | 29 | 40 | 0.60 | 0.86 | 0.842 | 24 | 0.65 |
| D1 | 29 | 50 | 0.48 | 0.86 | 0.826 | 24 | 0.52 |
| D2 | 34 | 10 | 1.00 | 0.36 | 1.000 | 10 | 1.00 |
| D2 | 34 | 20 | 0.85 | 0.61 | 0.913 | 17 | 0.95 |
| D2 | 34 | 30 | 0.77 | 0.82 | 0.880 | 23 | 0.90 |
| D2 | 34 | 34 | 0.68 | 0.82 | 0.884 | 23 | 0.91 |
| D2 | 34 | 40 | 0.57 | 0.82 | 0.849 | 23 | 0.78 |
| D2 | 34 | 50 | 0.46 | 0.82 | 0.832 | 23 | 0.62 |
| D2c | 40 | 10 | 1.00 | 0.36 | 1.000 | 10 | 1.00 |
| D2c | 40 | 20 | 0.85 | 0.61 | 0.913 | 17 | 0.95 |
| D2c | 40 | 30 | 0.77 | 0.82 | 0.880 | 23 | 0.90 |
| D2c | 40 | 40 | 0.60 | 0.86 | 0.901 | 24 | 0.93 |
| D2c | 40 | 50 | 0.48 | 0.86 | 0.884 | 24 | 0.74 |

## Grade composition of each full list

| Run | Works | Grade 2 | Grade 1 | Grade 0 | Duplicate positions |
|---|---|---|---|---|---|
| D1 | 26 | 24 | 2 | 0 | 3 |
| D2 | 31 | 23 | 8 | 0 | 3 |
| D2c | 37 | 24 | 13 | 0 | 3 |

## Overlap, D1 and D2

- All works: 20 shared of 37 (Jaccard 0.54).
- Grade-2 works: 20 found by both, 4 by D1 only, 3 by D2 only (Jaccard 0.74).

### Grade-2 works found by D1 and not by D2 (4)

- rank 10: W010 برآورد ارزش پولی خدمات کتابخانههای دانشگاهی ایران و تعیین عوامل مؤثر بر تمایل به پرداخت کاربران (2019)
- rank 14: W014 مقایسه کاربرد روشهای اقتصاد سنجی در ارزشگذاری اقتصادی خدمات کتابخانهها (2019)
- rank 19: W019 The Value of Interlibrary Loan (1997)
- rank 27: W024 CVM-based analysis of return for investment of college and university libraries (2014)

### Grade-2 works found by D2 and not by D1 (3)

- rank 20: W029 O impacto das fontes electrónicas de informação no ensino superior em Portugal: uma contribuição para a sua análise no contexto das bibliotecas (2012)
- rank 24: W030 O impacto das fontes electrónicas de informação nas bibliotecas académicas portuguesas (None)
- rank 27: W032 The Role of the Academic Library in Facilitating Research: Perceptions of Postgraduate Students (2007)


## Overlap, D1 and D2c

- All works: 20 shared of 43 (Jaccard 0.47).
- Grade-2 works: 20 found by both, 4 by D1 only, 4 by D2c only (Jaccard 0.71).

### Grade-2 works found by D1 and not by D2c (4)

- rank 10: W010 برآورد ارزش پولی خدمات کتابخانههای دانشگاهی ایران و تعیین عوامل مؤثر بر تمایل به پرداخت کاربران (2019)
- rank 14: W014 مقایسه کاربرد روشهای اقتصاد سنجی در ارزشگذاری اقتصادی خدمات کتابخانهها (2019)
- rank 19: W019 The Value of Interlibrary Loan (1997)
- rank 27: W024 CVM-based analysis of return for investment of college and university libraries (2014)

### Grade-2 works found by D2c and not by D1 (4)

- rank 20: W029 O impacto das fontes electrónicas de informação no ensino superior em Portugal: uma contribuição para a sua análise no contexto das bibliotecas (2012)
- rank 24: W030 O impacto das fontes electrónicas de informação nas bibliotecas académicas portuguesas (None)
- rank 27: W032 The Role of the Academic Library in Facilitating Research: Perceptions of Postgraduate Students (2007)
- rank 39: W042 Charging for registration at the Delta State University Library (2005)

## Reviews and primary studies (protocol section 9)

Grade-2 works split into evidence syntheses (rule S5 or S10) and primary empirical studies.

| Run | Reviews found | Primary studies found |
|---|---|---|
| D1 | 0 of 0 | 24 of 28 |
| D2 | 0 of 0 | 23 of 28 |
| D2c | 0 of 0 | 24 of 28 |

## Sensitivity (fixed in the protocol)

**S1. Studies covering several library types regraded 1:** 1 grade-2 works carry rule S1; grade-2 works fall from 28 to 27.

| Run | k | P@k | R@k | nDCG@k | P@k (alt) | R@k (alt) | nDCG@k (alt) |
|---|---|---|---|---|---|---|---|
| D1 | 20 | 0.95 | 0.68 | 0.968 | 0.90 | 0.67 | 0.945 |
| D1 | 29 | 0.83 | 0.86 | 0.910 | 0.79 | 0.85 | 0.906 |
| D1 | 50 | 0.48 | 0.86 | 0.826 | 0.46 | 0.85 | 0.822 |
| D2 | 20 | 0.85 | 0.61 | 0.913 | 0.85 | 0.63 | 0.913 |
| D2 | 34 | 0.68 | 0.82 | 0.884 | 0.65 | 0.81 | 0.882 |
| D2 | 50 | 0.46 | 0.82 | 0.832 | 0.44 | 0.81 | 0.830 |
| D2c | 20 | 0.85 | 0.61 | 0.913 | 0.85 | 0.63 | 0.913 |
| D2c | 40 | 0.60 | 0.86 | 0.902 | 0.57 | 0.85 | 0.900 |
| D2c | 50 | 0.48 | 0.86 | 0.884 | 0.46 | 0.85 | 0.883 |

**S3. Studies using only direct willingness-to-pay questions regraded 1:** 4 grade-2 works carry rule S3; grade-2 works fall from 28 to 24.

| Run | k | P@k | R@k | nDCG@k | P@k (alt) | R@k (alt) | nDCG@k (alt) |
|---|---|---|---|---|---|---|---|
| D1 | 20 | 0.95 | 0.68 | 0.968 | 0.80 | 0.67 | 0.896 |
| D1 | 29 | 0.83 | 0.86 | 0.910 | 0.72 | 0.88 | 0.911 |
| D1 | 50 | 0.48 | 0.86 | 0.826 | 0.42 | 0.88 | 0.822 |
| D2 | 20 | 0.85 | 0.61 | 0.913 | 0.80 | 0.67 | 0.888 |
| D2 | 34 | 0.68 | 0.82 | 0.884 | 0.59 | 0.83 | 0.888 |
| D2 | 50 | 0.46 | 0.82 | 0.832 | 0.40 | 0.83 | 0.834 |
| D2c | 20 | 0.85 | 0.61 | 0.913 | 0.80 | 0.67 | 0.888 |
| D2c | 40 | 0.60 | 0.86 | 0.902 | 0.53 | 0.88 | 0.907 |
| D2c | 50 | 0.48 | 0.86 | 0.884 | 0.42 | 0.88 | 0.889 |

**S2.** Undermind's written summary has no numbered ranked list, so S2 could not be computed.
