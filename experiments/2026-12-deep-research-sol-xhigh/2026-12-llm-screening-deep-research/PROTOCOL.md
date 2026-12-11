# Protocol: two deep research agents on LLM title and abstract screening

Status: **frozen before any search was run** (see the git history of this file).
Date written: 2026-12-10.
Host: Claude Code cloud session (not ChatGPT). Tools are called directly with the exact
parameters below; no chat model rewrites the brief between this file and the call.

This protocol follows the design of `experiments/2026-12-mcp-query-formulation/PROTOCOL.md`
and the deep search safeguards in that folder's `OPUS_REPLICATION.md`, with a new topic and
only the two deep research agents. Differences from the earlier design are listed in
section 12.

## 1. Purpose

Compare Undermind deep search and Consensus deep research (at the `max` effort level) on one
evidence-synthesis question, with a defined pool, deduplication, a frozen brief, frozen
judging criteria and full logs.

## 2. Topic (one topic only)

> How well do large language models work as title and abstract screeners for evidence
> synthesis?

Inclusion criterion set by the user: only papers that report empirical research on this, or
that are meta-analyses, scoping reviews or systematic reviews on this topic.

With one topic and one run per service, results are descriptive. No claims of statistical
significance or of generality beyond this topic will be made.

## 3. Runs

| Run ID | Service | Tool | Setting | Depth scored |
|---|---|---|---|---|
| D1 | Undermind | `launch_deep_search` | default (the tool has no effort setting) | full ranked output |
| D2 | Consensus | `create_thread` | `effort="max"` | full ranked output |

Each run is executed once. No filters, no `skill`, no attachments. No basic (single-query)
searches are run.

## 4. Frozen research brief (D1 and D2, identical text)

```
How well do large language models (LLMs) work as title and abstract screeners for evidence synthesis? Identify studies that empirically evaluate LLMs screening titles and abstracts for systematic reviews, scoping reviews, rapid reviews, meta-analyses or other evidence syntheses, for example by comparing LLM screening decisions with those of human reviewers or with published inclusion decisions and measuring sensitivity (recall), specificity, precision, workload or time saved, or agreement. Also identify systematic reviews, scoping reviews and meta-analyses of such evaluations. Only include papers that report empirical research on LLM title and abstract screening, or that are systematic reviews, scoping reviews or meta-analyses on this topic; exclude commentaries, editorials and narrative reviews. Include relevant studies regardless of whether results favour LLMs or human reviewers. Provide a ranked list of relevant papers, most relevant first, with titles and DOIs where available, and summarise the evidence. Aim for at least 20 relevant papers if available, and list every relevant paper you find; do not pad with irrelevant papers.
```

## 5. Fixed call parameters and order

| Step | Call |
|---|---|
| 1 | `Undermind.get_orientation()` |
| 2 | `Undermind.create_workspace(title="LLM screening deep research experiment 2026-12-10")` |
| 3 | `Undermind.inspect_deep_searches(workspace_id=<new>, names=[])`: confirm the workspace has no searches |
| 4 | D2: `Consensus.create_thread(input_message=<BRIEF>, effort="max")` |
| 5 | D1: `Undermind.launch_deep_search(workspace_id=<new>, name="D1 LLM title and abstract screening deep search", goal=<BRIEF>)` |
| 6 | Poll both (section 5.1 and 5.2) |
| 7 | Optional evidence look-ups for works without an abstract (section 8) and OpenAlex checks of duplicates, one call at a time, at most 25 references per call |

D2 is launched first because `max` effort can take about 20 minutes.

### 5.1 Undermind safeguards (from the earlier experiment, U1 to U7)

- **U1.** New workspace; confirm it lists no searches before launching.
- **U2.** Launch D1 exactly once, ignoring the tool's advice to check for existing searches.
  Relaunch only after a failed launch, and log it.
- **U3.** No `search_papers` or reference look-up in the workspace before D1 is launched.
- **U4.** Poll with `inspect_deep_searches(..., names=[<D1>], status_only=true)`, at least
  30 seconds apart. At completion, read the list once, straight away:
  `limit=50, offset=0, detail_level="compact"`, paging with `offset=50` and so on if longer.
  Never use `since` or `list_deep_search_updates`. The first complete read is the D1 list;
  any later read is logged and not scored.
- **U5.** D1 ranking = the native score-ordered list (`r=` scores). The ranked list in
  Undermind's written summary is kept for sensitivity analysis S2 only.
- **U6.** Metadata and abstracts for every D1 cite key: `get_reference_info(cite_keys=<up to
  50>, detail_level="full", include=["links"])`. (The earlier experiment's `get_paper_info`
  tool has been replaced by this tool.)
- **U7.** No display tools. On `rate_limited`, wait at least a minute, retry once, log both.

### 5.2 Consensus safeguards (C1 to C6)

- **C1.** New thread: `create_thread(input_message=<BRIEF>, effort="max")`, no `filters`,
  `skill` or `attachments`. Never call `add_to_thread` or `find_threads`. Record
  `thread_id` and `interaction_id`.
- **C2.** No silent downgrade. If `max` is refused, stop and report; do not fall back to
  `high` or `standard`.
- **C3.** Poll `get_thread(thread_id, interaction_id)` at least 20 seconds apart until the
  status is `idle`. If not idle after 40 minutes, record a failure. Relaunch only if no
  result ever arrives; log the relaunch and score the first completed run.
- **C4.** Once idle, exactly two final reads: one `get_thread` without the trace (the
  report), one with `include_trace=true`.
- **C5.** D2 ranking = the explicitly ranked list in the report. If there is none, the
  papers in order of first citation in the report. Rows without a DOI are kept and matched by
  title. Save the report to `runs/D2_consensus_report.md` and the trace to
  `runs/D2_agent_trace.txt`.
- **C6.** Consensus account history and personalisation outside the new thread are not
  controlled.

No other calls to the Undermind, Consensus, Scite or OpenAlex servers are made between the
start and end of the experiment window, apart from the evidence look-ups in step 7.

## 6. Pool

Pool = union of the complete ranked outputs of D1 and D2.

Known limitation, stated in advance: the pool contains only what these two agents returned.
Recall is therefore **relative recall** against the union, not recall against all relevant
literature. A relevant paper neither agent found is invisible to every metric.

## 7. Deduplication

1. Normalise DOIs (lower case, strip `https://doi.org/`).
2. Group records by identical DOI, then identical normalised title.
3. Merge versions of the same study (preprint and published version, conference and journal
   version with the same authors and results) into one **work**, by manual merges listed with
   reasons in `pool/merges.md`. OpenAlex may be used to check doubtful cases.
4. If a run returns two records of the same work, the first occurrence is scored and later
   occurrences receive gain 0 and count as non-relevant.

## 8. Relevance judgements

Unit: the deduplicated work. Evidence: title and abstract. Abstracts come from Undermind
`get_reference_info`; for works with no abstract (or one under 150 characters), from a Scite
`search_literature` DOI or title look-up, then from passages quoted in the Consensus report.
Works with no evidence beyond the title are judged on title alone and flagged.

### Grades

- **Grade 2, meets the inclusion criterion.** Either
  (a) an empirical study reporting original results of one or more LLMs (rule S2) performing
  title and/or abstract screening (including ranking or prioritising records for screening)
  for a systematic review, scoping review, rapid review, meta-analysis or other evidence
  synthesis, with performance measured against human decisions or a reference standard; or
  (b) a systematic review, scoping review or meta-analysis (including rapid or umbrella
  reviews that use systematic methods) whose scope includes LLM title and abstract screening
  and which reports findings on it.
- **Grade 1, related but excluded by the criterion.** See rules S1 to S7: for example LLM
  full-text screening only, LLMs for other review stages, non-LLM screening automation,
  narrative reviews and commentaries on LLM screening, protocols without results.
- **Grade 0, not relevant.** Everything else.

The user's inclusion set is grade 2. Grade 1 exists so that nDCG and lenient measures can
credit near misses, as in the earlier experiment.

### Decision rules, fixed in advance

- **S1. Multi-stage studies.** A study that evaluates LLMs across several review stages is
  grade 2 if it reports title and abstract screening results separately. (This reverses the
  earlier experiment's rule R1, because the inclusion criterion here is "reports empirical
  research on it", not "primary focus".) Sensitivity analysis S1 regrades these works to 1.
- **S2. What counts as an LLM.** Generative large language models (GPT-class, Claude,
  Gemini, LLaMA-, Mistral- or Qwen-class, Flan-T5 and other generative models, including
  fine-tuned ones) and tools stated to be built on them. Encoder-only models (the BERT
  family), embedding-only methods, classical machine learning and active learning are
  non-LLM methods: grade 1 if they screen titles and abstracts for evidence synthesis.
- **S3. Screening stage.** Screening of titles only, abstracts only, or titles and
  abstracts counts. LLM screening of full texts only is grade 1.
- **S4. Not evidence synthesis.** LLM classification of scholarly records for purposes other
  than evidence synthesis (for example biocuration triage or general topic classification)
  is grade 1. Screening of non-literature items (for example patients for trials) is grade 0.
- **S5. Reviews.** Narrative reviews, commentaries, editorials, tutorials, guidance and
  position papers without original empirical data are grade 1 if their main subject is LLMs
  in evidence synthesis, otherwise 0. A systematic or scoping review or meta-analysis of AI
  or automation in evidence synthesis is grade 2 if it includes and reports on LLM screening
  studies, and grade 1 if it includes none.
- **S6. Protocols, registrations and conference abstracts.** A protocol or registration
  without results is grade 1. A conference abstract that reports results is judged like a
  full paper.
- **S7. Reviews that used an LLM screener.** A review on another subject that used an LLM to
  screen is grade 2 only if it reports the LLM's screening performance against human
  decisions; otherwise grade 1.

Judge: Claude, in this session. Judgements are made from a pool file with run labels removed
and works in shuffled order (fixed random seed 20261210). **Disclosure: the judge also ran
the searches, so blinding is partial.** The human author is invited to audit and override any
grade in `judgements/judgements.csv`; the metric script recomputes from that file.

Judgements are committed before any metric is computed. Any later change to a grade is a new
commit, and all metrics are recomputed. Any decision rule added while judging is written
down with its reason before metrics are computed.

## 9. Metrics

Relevant set for strict measures: grade-2 works in the pool (R). Lenient measures use grade
1 or 2.

- Precision@k: grade-2 works in the top k divided by k. Positions beyond the end of a shorter
  list count as non-relevant.
- Relative recall@k: grade-2 works in the top k divided by R.
- nDCG@k: gain 3 for grade 2, 1 for grade 1, 0 for grade 0; discount 1/log2(rank + 1);
  normalised by the ideal ranking of all judged pool works, truncated at k.
- Cut-offs: k = 10, 20, 30, 40, 50, and the full length of each list (list precision and
  list recall). Positions beyond a list's end contribute zero gain; this penalises shorter
  lists and is reported as such.
- Unique contribution: grade-2 works that only one run found.
- Overlap: Jaccard similarity of the two runs' full work sets and of their grade-2 sets.

Sensitivity analyses: S1 (multi-stage studies regraded 1) and S2 (D1 scored on its summary
list).

## 10. Records

- `LOG.md`: every MCP call in the experiment window, in order, with time, tool, arguments and
  a link to the verbatim response, generated by `tools/extract_mcp_log.py`.
- `raw/`: verbatim responses, with redactions (email addresses, institutional proxy
  prefixes, link resolver and LibKey URLs).
- `runs/`: one JSON file per run with the ranked list as returned.
- `pool/`, `judgements/`, `analysis/`: pool, merges, grades, metrics and results.

## 11. Session

- Model: configured `claude-opus-5-5`; last served model reported by `get_session` as
  `claude-opus-5-5`.
- Session: `session_018kVMo7wrkfrYhYCE9TKZEE`.
- Consensus plan before the run: Team plan, 0% of included usage used (`get_usage`, called
  before this protocol was committed and outside the experiment window).

## 12. Differences from the earlier experiment

- New topic; no basic searches (B1 to B7).
- Consensus: `effort="max"` replaces the earlier `mode="deep"` (the tool no longer has a
  `mode` parameter). The C3 failure threshold is 40 minutes instead of 20 because `max` can
  take about 20 minutes.
- Undermind: `get_reference_info` replaces `get_paper_info` (renamed tool).
- The brief ends "Aim for at least 20 relevant papers if available, and list every relevant
  paper you find", adding the last clause, because this literature is expected to be larger
  than 20 papers. It also states the user's inclusion criterion.
- Grade definitions and decision rules are new (section 8). Rule S1 deliberately reverses the
  earlier rule R1.
- Recall is relative to a two-run pool.
