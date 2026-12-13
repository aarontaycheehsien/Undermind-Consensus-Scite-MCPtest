# Relevance judgements

`judgements.csv` holds one grade per pooled work (164 works): **154 at grade 2** (meet the
inclusion criterion), **10 at grade 1**, **0 at grade 0**. Grades follow protocol section 8.
They were committed before any metric was computed.

## Who judged, and how

- Judge: Claude (configured model `claude-opus-5-5`), in the session that ran the searches.
  Works were read from `pool/blind_pool.csv`, which has no run labels and is shuffled with
  seed 20261210. **Blinding is partial:** the judge had seen both result lists while running
  and parsing the searches, and had read Undermind's written report, so it could recognise
  which service returned many papers.
- Evidence: title and abstract. 147 works were judged on an abstract returned by Undermind.
  Three works were judged on supplementary evidence (`pool/supplementary_evidence.json`): one
  Scite abstract, one set of abstract passages quoted in the Consensus report, and one
  OpenAlex abstract (see deviations in the experiment README). **14 works were judged on
  title alone** (`title only` in the `evidence` column); most are conference abstracts.
  Several abstracts were short (for example a significance statement only, W013; a
  one-sentence summary, W002 and W102).
- No grade has been checked by a person. **These are provisional LLM judgements.** To audit
  them, change the `grade` column and run `python3 -I tools/compute_metrics.py`; every metric
  is recomputed from this file.

## Decision rules

Rules S1 to S7 were fixed in the protocol before the searches. While judging, two
interpretations and four further rules were needed. They were written down here before any
metric was computed and applied to every work they cover. The `rule` column names the rule
that decided or qualified a grade.

### Interpretation of protocol rules

- **S1 (multi-stage studies)** is applied only to studies that evaluate stages other than
  screening (search, extraction, risk of bias, synthesis). A study of title/abstract plus
  full-text screening is a screening study and is not tagged S1. 16 works carry S1: 15 at
  grade 2 because they report screening results, and W113 at grade 1 because its abstract
  reports accuracy only for full-text screening and extraction. Sensitivity analysis S1
  regrades the 15 to grade 1.
- **S2 (what counts as an LLM)** is applied to the screening method whose results are reported.
  A study whose main tool is not an LLM but which reports LLM comparators (W019 BERT ensemble
  against LLM chatbots; W105 Jev against GPT-5 mini and GPT-6 Astra) is grade 2.

### Rules added while judging

- **S8. LLM assistance without LLM decisions.** If the LLM supports human screeners (for
  example by generating PICOS summaries) but makes no screening decisions, the work is grade 1
  (W101).
- **S9. Works judged on title alone.** Grade 2 if the title states an evaluation of LLM
  title/abstract, abstract or study-selection screening; grade 1 if the title describes a
  multi-stage workflow or tool and screening results cannot be confirmed (W150, W151, W152).
- **S10. Reviews that do not say whether LLM studies were included.** Graded by scope: grade 2
  if the review's scope necessarily covers LLM title/abstract screening and it was published
  after 2023 (W075, a scoping review of AI for title/abstract screening; W120, a review of LLMs
  across review stages).
- **S11. Benchmark, dataset, tool and recommendation papers.** Grade 2 if they report LLM
  screening performance against labels (W144, which reanalyses benchmark results); grade 1 if
  the abstract reports none (W143).

## Borderline grades a reader may wish to change

| Work | Grade | Why it is borderline |
|---|---|---|
| W115 | 2 | Meta-epidemiological study of how LLM evaluations are reported, not of screening accuracy |
| W075, W120 | 2 | Reviews graded by scope (S10) |
| W144 | 2 | Recommendations paper with empirical reanalysis |
| W132, W135 | 2 | Thin empirical results (small qualitative trial; "initial results") |
| W043 | 2 | Screening results not split by stage in the abstract |
| 11 title-only works | 2 | S9; most are conference abstracts |
| W087 | 1 | AI tool type not stated in the abstract; may be LLM-based |
| W142 | 1 | Guidance paper with an illustrative case study |
| W150, W151, W152 | 1 | Title only; screening results cannot be confirmed |

## Counts

| Grade | Works |
|---|---|
| 2 | 154 |
| 1 | 10 |
| 0 | 0 |
