# Protocol: two deep research agents on LLM-generated Boolean search strategies

Status: **frozen before any search was run** (see the git history of this file).
Date written: 2026-12-10.
Host: Claude Code cloud session. Tools are called directly with the exact parameters below; no
chat model rewrites the brief between this file and the call.

This protocol repeats the design of `experiments/2026-12-llm-screening-deep-research/PROTOCOL.md`
(same session, same services, same settings) on a new topic. It builds in two lessons from that
run: the papers Consensus cites outside its ranked table are pooled and scored as a secondary list,
and the decision rules added while judging there are fixed here in advance. Differences are listed
in section 12.

## 1. Purpose

Compare Undermind deep search and Consensus deep research (at the `max` effort level) on one
evidence-synthesis question, with a defined pool, deduplication, a frozen brief, frozen judging
criteria and full logs.

## 2. Topic (one topic only)

> How well do large language models work to generate Boolean search strategies for evidence
> synthesis?

Inclusion criterion set by the user: only papers that report empirical research on this, or that
are meta-analyses, scoping reviews or systematic reviews on this topic.

One topic, one run per service: results are descriptive only.

## 3. Runs

| Run ID | Service | Tool | Setting | Depth scored |
|---|---|---|---|---|
| D1 | Undermind | `launch_deep_search` | default (no effort setting) | full ranked output |
| D2 | Consensus | `create_thread` | `effort="max"` | the report's ranked table (primary) |
| D2c | Consensus | same thread as D2 | | the ranked table, then cited-only papers (secondary) |

Each run is executed once. No filters, no `skill`, no attachments. No basic searches. D2c is not a
separate call: it is parsed from the same report as D2.

## 4. Frozen research brief (D1 and D2, identical text)

```
How well do large language models (LLMs) work to generate Boolean search strategies for evidence synthesis? Identify studies that empirically evaluate LLMs generating or refining Boolean database search strategies for systematic reviews, scoping reviews, rapid reviews, meta-analyses or other evidence syntheses, for example by comparing LLM-generated strategies with those of expert searchers or information specialists or with published strategies, and measuring recall (sensitivity), precision, number of records retrieved, retrieval of known included studies, errors in syntax or controlled vocabulary, or quality ratings such as PRESS. Also identify systematic reviews, scoping reviews and meta-analyses of such evaluations. Only include papers that report empirical research on LLM-generated Boolean search strategies for evidence synthesis, or that are systematic reviews, scoping reviews or meta-analyses on this topic; exclude commentaries, editorials and narrative reviews. Include relevant studies regardless of whether results favour LLMs or human searchers. Provide a ranked list of relevant papers, most relevant first, with titles and DOIs where available, and summarise the evidence. Aim for at least 20 relevant papers if available, and list every relevant paper you find; do not pad with irrelevant papers.
```

## 5. Fixed call parameters and order

| Step | Call |
|---|---|
| 1 | `Undermind.get_orientation()` |
| 2 | `Undermind.create_workspace(title="LLM Boolean search deep research experiment 2026-12-10")` |
| 3 | `Undermind.inspect_deep_searches(workspace_id=<new>, names=[])`: confirm the workspace has no searches |
| 4 | D2: `Consensus.create_thread(input_message=<BRIEF>, effort="max")` |
| 5 | D1: `Undermind.launch_deep_search(workspace_id=<new>, name="D1 LLM Boolean search strategies deep search", goal=<BRIEF>)` |
| 6 | Poll both (5.1, 5.2) |
| 7 | Evidence look-ups for works without an abstract (section 8) and OpenAlex checks of doubtful duplicates, one call at a time, at most 25 references per call |

### 5.1 Undermind safeguards U1 to U7

As in the earlier protocol: new workspace confirmed empty (U1); launch once (U2); no workspace
search before D1 (U3); status polls at least 30 s apart and one complete read of the list straight
after completion, `limit=50, offset=0, detail_level="compact"`, paging by 50, never `since` or
`list_deep_search_updates` (U4); D1 ranking = native score order, the written summary's ranked list
for sensitivity S2 only (U5); `get_reference_info(cite_keys=<up to 50>, detail_level="full",
include=["links"])` for every cite key (U6); no display tools, one retry after `rate_limited` (U7).

### 5.2 Consensus safeguards C1 to C6

- **C1.** New thread: `create_thread(input_message=<BRIEF>, effort="max")`, no `filters`, `skill`
  or `attachments`. No `add_to_thread` or `find_threads` during the experiment.
- **C2.** If `max` is refused, stop and report; no fallback.
- **C3.** Poll `get_thread(thread_id, interaction_id)` at least 20 s apart until `idle`; failure at
  40 minutes; relaunch only if no result ever arrives.
- **C4.** Once idle, exactly two final reads: one without the trace, one with `include_trace=true`.
- **C5.** D2 = the explicitly ranked table in the report (the first markdown table with a Rank
  column). If there is none, the papers in order of first citation. **D2c** (secondary) = the D2
  table followed by every paper the report cites inline that is not in the table, in order of first
  citation. Rows without a DOI are kept and matched by title. The report and trace are saved to
  `runs/`.
- **C6.** Consensus account history and personalisation outside the thread are not controlled.
  Usage note: before this protocol was written, 98% of the seat's included Consensus usage for the
  billing period had been used, so this run draws on additional usage.

No other calls to the Undermind, Consensus, Scite or OpenAlex servers are made during the
experiment window apart from step 7.

## 6. Pool

Pool = union of the full D1 list and the full D2c list (which contains D2).

Known limitation: recall is **relative recall** against this pool, not against all relevant
literature.

## 7. Deduplication

As in the earlier protocol: normalised DOIs; identical DOI, then identical normalised title; manual
version merges (preprint and published version, conference and journal version with the same
authors and results), each listed with its reason in `pool/merges.md`; OpenAlex for doubtful
cases. Within a run, the first occurrence of a work is scored and later occurrences score 0.

## 8. Relevance judgements

Unit: the deduplicated work. Evidence, in this order: abstract from Undermind
`get_reference_info`; for works with no abstract (or one under 150 characters), a Scite
`search_literature` DOI or title look-up, then an OpenAlex `get_work` look-up, then passages quoted
in the Consensus report. Works with no evidence beyond the title are judged on title alone and
flagged.

### Grades

- **Grade 2, meets the inclusion criterion.** Either
  (a) an empirical study reporting original results of one or more LLMs (rule S2) generating,
  refining, correcting or translating Boolean database search strategies, or their components
  (rule S3), for a systematic review, scoping review, rapid review, meta-analysis or other evidence
  synthesis, evaluated against a reference (expert or published strategies, known included studies,
  retrieval metrics, error counts or expert quality ratings); or
  (b) a systematic review, scoping review or meta-analysis (including rapid, umbrella or
  meta-epidemiological reviews with systematic methods) whose scope includes LLM search-strategy
  generation for evidence synthesis and which reports findings on it.
- **Grade 1, related but excluded by the criterion** (rules S1 to S12).
- **Grade 0, not relevant.**

The user's inclusion set is grade 2.

### Decision rules, fixed in advance

- **S1. Multi-stage studies.** A study evaluating LLMs across several review stages is grade 2 if it
  reports search-strategy results separately. The rule tag is applied only when the study covers
  stages other than searching (screening, extraction, risk of bias, synthesis). Sensitivity
  analysis S1 regrades these works to 1.
- **S2. What counts as an LLM.** Generative LLMs (GPT-class, Claude, Gemini, LLaMA-, Mistral-,
  Qwen- or DeepSeek-class, Flan-T5, fine-tuned generative models) and tools stated to be built on
  them, applied to the method whose results are reported. Encoder-only models (the BERT family),
  embeddings, classical machine learning, objective (text-mining) query formulation and other
  non-LLM automatic query formulation are grade 1 if aimed at evidence-synthesis searching.
- **S3. Components.** LLM generation of search-strategy components (search terms, synonyms, MeSH or
  other controlled-vocabulary terms, search blocks) evaluated for building evidence-synthesis
  search strategies is grade 2, tagged S3. Sensitivity analysis S3 regrades these works to 1.
- **S4. Not evidence synthesis.** LLM query generation for web search, retrieval-augmented
  generation or general IR benchmarks is grade 0 unless it concerns searching the scholarly
  literature. LLM-generated database queries for literature searching without an evidence-synthesis
  aim are grade 1.
- **S5. Reviews.** Narrative reviews, commentaries, editorials, tutorials, guidance and position
  papers without original empirical data are grade 1 if their main subject is LLMs in
  evidence-synthesis searching or LLMs in evidence synthesis, otherwise 0. A systematic or scoping
  review or meta-analysis of AI or automation in evidence synthesis is grade 2 if it includes and
  reports on LLM search-strategy studies, grade 1 if it includes none.
- **S6. Protocols, registrations and conference abstracts.** A protocol without results is grade 1;
  a conference abstract with results is judged like a full paper.
- **S7. Reviews that used an LLM to build their search.** Grade 2 only if they report an evaluation
  of the LLM's search strategy against a reference; otherwise grade 1.
- **S8. LLM searching without a database search strategy.** Chatbots asked directly for references,
  AI or semantic search engines, natural-language queries to such engines and deep research agents
  are grade 1, unless the LLM also generates a Boolean database strategy that is evaluated.
- **S9. Works judged on title alone.** Grade 2 if the title states an evaluation of LLM-generated
  search strategies or search queries for evidence synthesis; grade 1 if the title describes a
  multi-stage workflow or tool and search-strategy results cannot be confirmed.
- **S10. Reviews that do not say whether LLM studies were included.** Graded by scope: grade 2 if the
  scope necessarily covers LLM search-strategy generation and the review was published after 2023.
- **S11. Benchmark, dataset, tool and recommendation papers.** Grade 2 if they report LLM
  search-strategy performance against a reference; grade 1 otherwise.
- **S12. Evaluation without generation.** An LLM that only assesses or peer-reviews human search
  strategies, without producing or changing a strategy, is grade 1.

Judge: Claude, in this session, from a pool file with run labels removed and works shuffled (seed
20261211). **Blinding is partial:** the judge also runs the searches. It has also read the README
of
the earlier experiment on a related topic (`experiments/2026-12-mcp-query-formulation/`), which
names a few papers, though not its pool, runs or judgements. Judgements are committed before any
metric is computed; rules added while judging are written down with reasons before metrics.

## 9. Metrics

Strict measures use grade-2 works (R); lenient measures grade 1 or 2. Precision@k, relative
recall@k and nDCG@k (gains 3/1/0, ideal ranking over the pool) at k = 10, 20, 30, 40, 50 and full
length, for D1, D2 and D2c; positions past a list's end count as non-relevant. Overlap (Jaccard) and
works found by one run only, for D1 against D2 and D1 against D2c. Reviews (rules S5, S10) and
primary studies counted separately for each run. Sensitivity analyses S1, S2 and S3.

## 10. Records

`LOG.md` and `raw/` (every MCP call in the window, verbatim, with redactions), `runs/`, `pool/`,
`judgements/`, `analysis/`.

## 11. Session

- Model: configured `claude-opus-5-5`; last served model reported by `get_session` as
  `claude-opus-5-5`.
- Session: `session_018kVMo7wrkfrYhYCE9TKZEE`, the same session that ran the screening experiment.

## 12. Differences from the screening experiment

- New topic and brief; the brief keeps the same structure.
- D2c and the review/primary split are pre-registered here; they were post hoc there.
- Rules S8 to S11 from that run's judging are fixed in advance and adapted to this topic; S3, S8
  and S12 are new, topic-specific rules.
- OpenAlex `get_work` is a listed evidence source.
- The relevant earlier experiment on this topic used `mode="deep"`, a different brief and basic
  searches; its results are not compared here.
