# Relevance judgements

`judgements.csv` holds one grade per pooled work (50 works): **45 at grade 2** (meet the
inclusion criterion), **5 at grade 1**, **0 at grade 0**. Grades follow protocol section 8 and
its rules S1 to S12, which were fixed before the searches. They were committed before any metric
was computed.

## Who judged, and how

- Judge: Claude (configured model `claude-opus-5-5`), in the session that ran the searches,
  from `pool/blind_pool.csv` (no run labels, shuffled with seed 20261211). **Blinding is
  partial:** the judge had seen both result lists and Undermind's and Consensus's reports while
  running and parsing the searches.
- Evidence: 38 works on an abstract returned by Undermind; 11 on supplementary evidence
  (`pool/supplementary_evidence.json`): 6 Scite abstracts, 4 OpenAlex abstracts and, for W050,
  the abstract passages quoted in the Consensus report. **One work (W036) was judged on title
  alone**; neither Scite nor OpenAlex returned an abstract for it.
- No grade has been checked by a person. **These are provisional LLM judgements.** Change the
  `grade` column and run `python3 -I tools/compute_metrics.py` to recompute.

## Rules added while judging

None. Every grade was decided by the protocol's definitions and rules S1 to S12. Two
applications are worth stating:

- **Multi-stage pipelines whose search step is not described as Boolean** (W048 TrialMind,
  W049 LEADS) were graded 2 under S1, because they generate database searches for systematic
  reviews and report search results against a baseline. A reader who requires an explicitly
  Boolean strategy should regrade them 1.
- **S10 was applied to W050** (a meta-epidemiological study of LLM evaluations across review
  tasks): the available evidence (passages quoted by Consensus) does not show that it covers
  search-strategy studies, and its scope does not necessarily cover them, so it is grade 1.

## Borderline grades a reader may wish to change

| Work | Grade | Why it is borderline |
|---|---|---|
| W035 | 2 | Compares search strategies from a neurosymbolic system and LLM-based search tools (Scite, Consensus, Perplexity); rule S8 was considered |
| W048, W049 | 2 | Multi-stage pipelines; the abstract does not say the search queries are Boolean |
| W030, W027, W047, W039 | 2 | Reviews with weaker systematic methods (snowballing from one seed; evidence summary of mostly opinion pieces; survey chapter) or a broader scope (medical-library services) |
| W026, W031 | 2 | Tool or template papers with thin evaluations (librarian qualitative rating; syntax check in a pilot) |
| W036 | 2 | Title only; possibly a short letter |
| W029 | 1 | Early, much-cited letter that built and translated a string with ChatGPT-4 but reported only yields |
| W025, W032 | 1 | Search assistance reported only qualitatively or by reflection |
| W050 | 1 | Scope may include search tasks; evidence does not show it |

## Counts

| Grade | Works |
|---|---|
| 2 | 45 |
| 1 | 5 |
| 0 | 0 |

Rule tags on grade-2 works: S1 (multi-stage) 6, S3 (components) 3, S5 or S10 (reviews) 10.
