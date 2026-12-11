# Protocol: two deep research agents on users' willingness to pay for academic library services

Status: **frozen before any search was run** (see the git history of this file).
Date written: 2026-12-10.
Host: Claude Code cloud session. Tools are called directly with the exact parameters below; no
chat model rewrites the brief between this file and the call.

This protocol repeats the design of
`experiments/2026-12-llm-boolean-search-deep-research/PROTOCOL.md` (same session, services and
settings, including the secondary Consensus list D2c) on a new topic, with topic-specific grading
rules. Differences are listed in section 12.

## 1. Purpose

Compare Undermind deep search and Consensus deep research (at the `max` effort level) on one
question, with a defined pool, deduplication, a frozen brief, frozen judging criteria and full logs.

## 2. Topic (one topic only)

> How willing are users to pay for academic library services?

Inclusion criterion set by the user: only papers that report empirical research on this, or that
are meta-analyses, scoping reviews or systematic reviews on this topic.

One topic, one run per service: results are descriptive only.

## 3. Runs

| Run ID | Service | Tool | Setting | Depth scored |
|---|---|---|---|---|
| D1 | Undermind | `launch_deep_search` | default (no effort setting) | full ranked output |
| D2 | Consensus | `create_thread` | `effort="max"` | the report's ranked table (primary) |
| D2c | Consensus | same thread as D2 | | the ranked table, then cited-only papers (secondary) |

Each run is executed once. No filters, no `skill`, no attachments, no basic searches.

## 4. Frozen research brief (D1 and D2, identical text)

```
How willing are users to pay for academic library services? Identify studies that empirically measure the willingness of students, faculty, researchers or other users to pay (or their willingness to accept compensation) for academic library services, resources or the academic library as a whole, for example using contingent valuation, choice experiments, conjoint analysis or survey questions about paying fees, and that report willingness-to-pay amounts, the proportions of users willing to pay, or the factors associated with willingness to pay. Also identify systematic reviews, scoping reviews and meta-analyses of such studies. Only include papers that report empirical research on users' willingness to pay for academic library services, or that are systematic reviews, scoping reviews or meta-analyses on this topic; exclude commentaries, editorials and narrative reviews. Include relevant studies regardless of their findings. Provide a ranked list of relevant papers, most relevant first, with titles and DOIs where available, and summarise the evidence. Aim for at least 20 relevant papers if available, and list every relevant paper you find; do not pad with irrelevant papers.
```

## 5. Fixed call parameters and order

| Step | Call |
|---|---|
| 1 | `Undermind.get_orientation()` |
| 2 | `Undermind.create_workspace(title="Library WTP deep research experiment 2026-12-10")` |
| 3 | `Undermind.inspect_deep_searches(workspace_id=<new>, names=[])`: confirm no searches |
| 4 | D2: `Consensus.create_thread(input_message=<BRIEF>, effort="max")` |
| 5 | D1: `Undermind.launch_deep_search(workspace_id=<new>, name="D1 willingness to pay for academic library services deep search", goal=<BRIEF>)` |
| 6 | Poll both (5.1, 5.2) |
| 7 | Evidence look-ups for works without an abstract (section 8) and OpenAlex checks of doubtful duplicates, one call at a time, at most 25 references per call |

### 5.1 Undermind safeguards U1 to U7

As in the earlier protocols: new workspace confirmed empty (U1); launch once (U2); no workspace
search before D1 (U3); status polls at least 30 s apart, one complete read straight after
completion, `limit=50, offset=0, detail_level="compact"`, paging by 50, never `since` or
`list_deep_search_updates` (U4); D1 = native score order, the written summary's ranked list for
sensitivity S2 only (U5); `get_reference_info(cite_keys=<up to 50>, detail_level="full",
include=["links"])` for every cite key (U6); no display tools, one retry after `rate_limited` (U7).

### 5.2 Consensus safeguards C1 to C6

As in the Boolean-search protocol: new thread with `effort="max"` and no filters, skill or
attachments, no `add_to_thread` or `find_threads` (C1); no downgrade (C2); polls at least 20 s
apart, failure at 40 minutes (C3); exactly two final reads once idle, without and with the trace
(C4); D2 = the first markdown table with a Rank column, otherwise papers in order of first
citation; D2c = the D2 table followed by papers cited inline but not in the table, in order of
first citation (C5); account history not controlled (C6). This run draws on additional Consensus
usage (98% of the seat's included usage was used before the previous experiment).

No other calls to the Undermind, Consensus, Scite or OpenAlex servers are made during the window
apart from step 7.

## 6. Pool

Pool = union of the full D1 list and the full D2c list. Recall is **relative recall** against
this pool.

## 7. Deduplication

As in the earlier protocols: normalised DOIs; identical DOI, then identical normalised title;
manual version merges with reasons in `pool/merges.md`; OpenAlex for doubtful cases; within a run,
later copies of a work score 0.

## 8. Relevance judgements

Unit: the deduplicated work. Evidence, in this order: abstract from Undermind
`get_reference_info`; for works with no abstract (or one under 150 characters), a Scite
`search_literature` DOI or title look-up, then an OpenAlex `get_work` look-up, then passages
quoted in the Consensus report. Works with only a title are judged on it and flagged.

### Grades

- **Grade 2, meets the inclusion criterion.** Either
  (a) an empirical study that measures users' willingness to pay (or willingness to accept) for
  academic library services, resources or the academic library as a whole (rule S2), and reports
  amounts, proportions willing to pay or associated factors; or
  (b) a systematic review, scoping review or meta-analysis (including rapid, umbrella or
  meta-epidemiological reviews with systematic methods) whose scope includes willingness to pay
  for academic library services and which reports findings on it.
- **Grade 1, related but excluded by the criterion** (rules S1 to S11).
- **Grade 0, not relevant.**

### Decision rules, fixed in advance

- **S1. Several library types.** A study covering academic and other libraries is grade 2 if it
  reports academic-library results separately or academic libraries are a main subject; tagged
  S1. Sensitivity analysis S1 regrades these works to 1.
- **S2. Method.** Formal stated-preference methods (contingent valuation, choice experiments,
  conjoint analysis), revealed willingness to pay (actual payment behaviour for optional paid
  services) and direct survey questions about paying fees or amounts all count. Other valuation
  methods without a willingness-to-pay or willingness-to-accept measure (return on investment,
  time-saved or cost-avoided valuation, cost-benefit analysis based on costs alone, perceived
  value, satisfaction or LibQUAL+ scores) are grade 1.
- **S3. Direct questions only.** Studies whose only measure is a direct survey question about
  willingness to pay a fee or amount, without a formal stated-preference design, are grade 2,
  tagged S3. Sensitivity analysis S3 regrades these works to 1.
- **S4. Not academic libraries, or not library services.** Willingness to pay for public,
  national, school, special or hospital (non-university) libraries is grade 1. Willingness to pay
  for scholarly information not provided by a library (individual journal subscriptions, article
  processing charges, textbooks, commercial databases bought by individuals) is grade 1.
  Willingness to pay for other services is grade 0.
- **S5. Reviews.** Narrative reviews, commentaries, editorials, guidance and methods papers without
  original data are grade 1 if their main subject is library valuation or willingness to pay for
  library services, otherwise 0. A systematic or scoping review or meta-analysis of library
  valuation is grade 2 if it includes and reports on willingness-to-pay studies of academic
  libraries, grade 1 if it includes none.
- **S6. Protocols, registrations, theses and conference abstracts.** A protocol without results is
  grade 1; a thesis, report or conference abstract with results is judged like a paper.
- **S7. Institutions as payers.** Willingness to pay of institutions, consortia or library
  managers (for example for subscriptions or open-access agreements), not of users, is grade 1.
- **S8. Users' attitudes to fees without a willingness measure.** Opinions about whether
  libraries should charge, without asking whether the respondent would pay or how much, are
  grade 1.
- **S9. Works judged on title alone.** Grade 2 if the title states a willingness-to-pay or
  contingent-valuation study of an academic library or academic library service; grade 1 if it
  states library valuation without the method or library type.
- **S10. Reviews that do not say what they include.** Graded by scope: grade 2 if the scope
  necessarily covers willingness to pay for academic library services.
- **S11. Mixed users.** Studies of users of a university library who are not students or staff
  (community or alumni users) count as academic-library users.

Judge: Claude, in this session, from a pool file with run labels removed and works shuffled (seed
20261212). **Blinding is partial:** the judge also runs the searches. Judgements are committed
before any metric is computed; rules added while judging are written down with reasons before
metrics.

## 9. Metrics

As in the Boolean-search protocol: precision@k, relative recall@k and nDCG@k (gains 3/1/0) at
k = 10, 20, 30, 40, 50 and full length for D1, D2 and D2c; overlap and works found by one run
only, for D1 against D2 and D1 against D2c; reviews (rules S5, S10) and primary studies counted
separately; sensitivity analyses S1, S2 and S3.

## 10. Records

`LOG.md` and `raw/` (every MCP call in the window, verbatim, with redactions), `runs/`, `pool/`,
`judgements/`, `analysis/`.

## 11. Session

- Model: configured `claude-opus-5-5`; last served model reported by `get_session` as
  `claude-opus-5-5`.
- Session: `session_018kVMo7wrkfrYhYCE9TKZEE`, the session that ran the two earlier deep research
  experiments.

## 12. Differences from the Boolean-search experiment

- New topic and brief, in the same structure.
- Rules S1 to S11 are topic-specific; S1 and S3 keep their role as the two pre-registered
  sensitivity analyses (several library types; direct questions only).
- This topic is outside the earlier experiments' subject (AI in evidence synthesis), so the
  judge has no prior exposure to its literature from this repository.
