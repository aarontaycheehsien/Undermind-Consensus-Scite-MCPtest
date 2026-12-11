# Relevance judgements

`judgements.csv`: 30 works, **9 at grade 2**, **21 at grade 1**, 0 at grade 0. Grades follow
protocol section 8 (rules S1 to S11, fixed before the searches) and were committed before any
metric was computed. No rules were added while judging.

- Judge: Claude (`claude-opus-5-5`), in the session that ran the searches, from the shuffled blind
  pool (seed 20261213). Blinding is partial.
- Evidence: 10 Undermind abstracts, 15 Scite abstracts, 4 OpenAlex abstracts; 1 work (W023) on
  title alone.
- No grade has been checked by a person: provisional LLM judgements. Change `grade` and run
  `python3 -I tools/compute_metrics.py` to recompute.

## The main judgement call

Most of the pool is general research on OpenAlex coverage and metadata quality (for
bibliometrics, research assessment or general discovery). Under rule S2 these are grade 1: they
inform whether OpenAlex *could* serve evidence synthesis, but do not test it for that purpose.
A reader who wants these counted should regrade the 17 works tagged S2; doing so would favour
Consensus, which listed most of them.

## Borderline grades

| Work | Grade | Why |
|---|---|---|
| W004 | 2 | Citation-index study aimed at review searching; OpenAlex figures are not in the abstract |
| W005 | 2 | Retrieval benchmark against review reference lists, not included studies |
| W020, W021 | 1 | Known-item coverage studies that rank OpenAlex highly, but for general discovery |
| W012 | 1 | Forward-snowballing tool comparison for reviews; OpenAlex not mentioned in the abstract |
| W023 | 1 | Title only; probably a conference version of W009 |
