# Protocol: two deep research agents on using OpenAlex alone for systematic reviews

Status: **frozen before any search was run** (see the git history of this file).
Date written: 2026-12-10.
Host: Claude Code cloud session. Tools are called directly with the exact parameters below.

This protocol repeats `experiments/2026-12-library-wtp-deep-research/PROTOCOL.md` (same session,
services, settings, secondary Consensus list D2c, Unicode-aware parsing) on a new topic, with
topic-specific grading rules.

## 1. Purpose

Compare Undermind deep search and Consensus deep research (`max` effort) on one question, with a
defined pool, deduplication, a frozen brief, frozen judging criteria and full logs.

## 2. Topic

> Can OpenAlex be used alone as the source for systematic review searching?

Inclusion criterion: the user's request named the topic only. The criterion of the user's three
previous requests in this session is carried over: papers that report empirical research on the
topic, or that are meta-analyses, scoping reviews or systematic reviews on it.

One topic, one run per service: results are descriptive only.

## 3. Runs

| Run ID | Service | Tool | Setting | Depth scored |
|---|---|---|---|---|
| D1 | Undermind | `launch_deep_search` | default | full ranked output |
| D2 | Consensus | `create_thread` | `effort="max"` | the report's ranked table (primary) |
| D2c | Consensus | same thread as D2 | | the table, then cited-only papers (secondary) |

## 4. Frozen research brief (D1 and D2, identical text)

```
Can OpenAlex be used alone as the bibliographic source for systematic reviews? Identify studies that empirically evaluate OpenAlex for searching or study identification in systematic reviews, scoping reviews, rapid reviews, meta-analyses or other evidence syntheses, for example by measuring how many of the included studies of published reviews OpenAlex covers or retrieves, by comparing OpenAlex with bibliographic databases such as MEDLINE/PubMed, Embase, Scopus or Web of Science, or by evaluating the completeness of its records (abstracts, references, indexing, metadata) for evidence-synthesis searching. Also identify systematic reviews, scoping reviews and meta-analyses of such evaluations. Only include papers that report empirical research on OpenAlex as a source for evidence-synthesis searching, or that are systematic reviews, scoping reviews or meta-analyses on this topic; exclude commentaries, editorials and narrative reviews. Include relevant studies regardless of their findings. Provide a ranked list of relevant papers, most relevant first, with titles and DOIs where available, and summarise the evidence. Aim for at least 20 relevant papers if available, and list every relevant paper you find; do not pad with irrelevant papers.
```

## 5. Calls, order and safeguards

| Step | Call |
|---|---|
| 1 | `Undermind.get_orientation()` |
| 2 | `Undermind.create_workspace(title="OpenAlex SR deep research experiment 2026-12-10")` |
| 3 | `Undermind.inspect_deep_searches(workspace_id=<new>, names=[])`: confirm no searches |
| 4 | D2: `Consensus.create_thread(input_message=<BRIEF>, effort="max")` |
| 5 | D1: `Undermind.launch_deep_search(workspace_id=<new>, name="D1 OpenAlex alone for systematic reviews deep search", goal=<BRIEF>)` |
| 6 | Poll both |
| 7 | Evidence look-ups for works without an abstract (section 8) and OpenAlex checks of doubtful duplicates, one call at a time, at most 25 references per call |

Undermind safeguards U1 to U7 and Consensus safeguards C1 to C6 exactly as in the earlier
protocols (one launch each; one complete list read straight after completion; two final
Consensus reads; D2 = first table with a Rank column; D2c = table then cited-only papers in order
of first citation; 40-minute failure limit for Consensus). This run draws on additional Consensus
usage. No other calls to Undermind, Consensus, Scite or OpenAlex during the window apart from
step 7. (Step 7 OpenAlex calls are metadata look-ups of individual works, not searches.)

## 6 and 7. Pool and deduplication

Pool = full D1 list plus full D2c list. Relative recall only. Deduplication as before: DOI, then
Unicode-aware normalised title, then manual version merges with reasons.

## 8. Relevance judgements

Evidence in this order: Undermind abstract; Scite DOI or title look-up; OpenAlex `get_work`;
passages quoted in the Consensus report; otherwise title only, flagged.

- **Grade 2.** (a) An empirical study that evaluates OpenAlex as a source for searching or study
  identification in systematic reviews or other evidence syntheses (coverage or retrieval of
  reviews' included studies, recall or precision of searches, comparison with other databases for
  this purpose, or completeness of records judged for evidence-synthesis searching); or (b) a
  systematic review, scoping review or meta-analysis whose scope includes this and which reports
  findings on it.
- **Grade 1.** Related but excluded (rules below).
- **Grade 0.** Not relevant.

Rules, fixed in advance:

- **S1. Multi-source comparisons.** A study comparing several sources is grade 2 if it reports
  OpenAlex results separately; tagged S1. Sensitivity analysis S1 regrades these to 1.
- **S2. General coverage and metadata studies.** Studies of OpenAlex coverage or metadata quality
  for bibliometrics, research assessment or general discovery, without an evidence-synthesis aim,
  are grade 1.
- **S3. Tools built on OpenAlex.** Evaluations of tools that search or chase citations using
  OpenAlex data, for evidence-synthesis searching, are grade 2, tagged S3. Sensitivity analysis S3
  regrades these to 1.
- **S4. Predecessors and other sources.** Studies of Microsoft Academic Graph, or of other free
  sources (Google Scholar, Lens, Semantic Scholar, Dimensions, Crossref) without OpenAlex results,
  are grade 1 if aimed at evidence-synthesis searching, otherwise 0.
- **S5. Reviews.** Narrative reviews, commentaries, guidance and tutorials are grade 1 if their
  main subject is OpenAlex or open sources for evidence-synthesis searching, otherwise 0. A
  systematic or scoping review or meta-analysis is grade 2 if it includes and reports on
  evaluations of OpenAlex for evidence-synthesis searching.
- **S6. Protocols, theses and conference abstracts.** A protocol without results is grade 1;
  theses, reports and conference abstracts with results are judged like papers.
- **S7. Reviews that merely used OpenAlex.** A review that searched OpenAlex without evaluating it
  is grade 1.
- **S9. Works judged on title alone.** Grade 2 if the title states an evaluation of OpenAlex for
  systematic-review or evidence-synthesis searching; otherwise grade 1.
- **S10. Reviews that do not say what they include.** Graded by scope.
- **S11. Tool, dataset and methods papers without an evaluation** are grade 1.

Judge: Claude, in this session, from a shuffled pool without run labels (seed 20261213).
Blinding is partial. Judgements are committed before any metric; rules added while judging are
recorded before metrics.

## 9. Metrics

As before: precision@k, relative recall@k and nDCG@k at k = 10, 20, 30, 40, 50 and full length
for D1, D2 and D2c; overlap; reviews and primary studies separately; sensitivity S1, S2
(Undermind's summary list, if any) and S3.

## 10 and 11. Records and session

`LOG.md`, `raw/`, `runs/`, `pool/`, `judgements/`, `analysis/`. Session
`session_018kVMo7wrkfrYhYCE9TKZEE`, configured model `claude-opus-5-5`.

## 12. Note on the subject

The topic concerns OpenAlex, and OpenAlex is also one of this protocol's evidence sources (step 7)
and a connector available in this session. It is used only for metadata look-ups of individual
works, never to search for studies, so it cannot add works to the pool.
