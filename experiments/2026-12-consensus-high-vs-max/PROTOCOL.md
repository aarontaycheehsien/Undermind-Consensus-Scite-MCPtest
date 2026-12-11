# Protocol: Consensus deep research at `high` effort against `max` effort, on the four deep research topics

Status: **frozen before any search was run** (see the git history of this file).
Date written: 2026-12-11.
Host: Claude Code cloud session. Tools are called directly with the exact parameters below; no
chat model rewrites the briefs between this file and the call.

## 1. Purpose

Compare Consensus deep research (`create_thread`) at `effort="high"` with the same agent at
`effort="max"` on the four topics already run at `max`, using each topic's frozen brief verbatim.
The question is practical: what does a searcher lose, in relevant papers found and in precision,
by choosing `high` over `max`, and what does it gain in time?

## 2. Topics, briefs and comparators

| Topic | Brief (verbatim, from) | `max` run A: Claude Opus 5.5, 10 Dec | `max` run B: GPT-6.2 Sol, 11 Dec |
|---|---|---|---|
| SCR: LLM title and abstract screening | `../2026-12-llm-screening-deep-research/PROTOCOL.md` section 4 | that folder, `runs/D2.json` (+ cited-only rebuilt as in `../2026-12-cross-experiment-comparison/tools/compare.py`) | `../2026-12-deep-research-sol-xhigh/2026-12-llm-screening-deep-research/runs/D2.json` (+ cited-only parsed from its raw response) |
| BOOL: LLM-generated Boolean search strategies | `../2026-12-llm-boolean-search-deep-research/PROTOCOL.md` section 4 | `runs/D2.json`, `runs/D2c.json` | Sol folder `runs/D2.json`, `runs/D2c.json` |
| WTP: willingness to pay for academic library services | `../2026-12-library-wtp-deep-research/PROTOCOL.md` section 4 | `runs/D2.json`, `runs/D2c.json` | Sol folder `runs/D2.json`, `runs/D2c.json` |
| OA: OpenAlex alone for systematic reviews | `../2026-12-openalex-sr-deep-research/PROTOCOL.md` section 4 | `runs/D2.json`, `runs/D2c.json` | Sol folder `runs/D2.json`, `runs/D2c.json` |

The two `max` runs per topic are the comparators. Their difference from each other is the
**noise baseline**: a difference between `high` and `max` is read as an effect of effort only if
it is larger than the difference between the two `max` runs on that topic (section 9).

No new `max` runs are made. Known confound: the `max` runs were made 1 to 2 days earlier, and
the Consensus index and agent may have changed since.

## 3. New runs

| Run ID | Topic | Tool | Setting | Lists scored |
|---|---|---|---|---|
| H-SCR | SCR | `Consensus.create_thread` | `effort="high"` | Ht (ranked table, primary), Hc (table then cited-only, secondary) |
| H-BOOL | BOOL | same | same | same |
| H-WTP | WTP | same | same | same |
| H-OA | OA | same | same | same |

Each is run once, in a new thread, with `input_message` = the topic's frozen brief, and no
`filters`, `skill` or `attachments`. The four threads are launched one after another in a single
batch, so they run at the same time (the `max` runs were run one topic at a time).

## 4. Safeguards

- **C1.** New thread per topic; no `add_to_thread` or `find_threads` during the experiment.
- **C2.** If `high` is refused, stop and report; no fallback to another effort level.
- **C3.** Poll `get_thread(thread_id, interaction_id)` at least 20 s apart until `idle`; failure at
  30 minutes; relaunch only if no result ever arrives (a relaunch would be reported).
- **C4.** Once idle, two final reads: one without the trace, one with `include_trace=true`.
- **C5.** Ht = the first markdown table in the report with a Rank column; if none, the papers in
  order of first citation. Hc = Ht followed by every paper the report cites that is not in the
  table, in order of first citation. The same parser rule as the `max` runs.
- **C6.** Account history and personalisation are not controlled. Usage before the experiment:
  100% of the seat's included usage used; additional usage enabled (organisation managed), so
  these runs draw on additional usage.
- **C7.** Time = the interaction's `created_at` to the first poll that returns `idle`, so it is an
  upper bound with the resolution of the polling interval.

## 5. Pool (per topic)

Union of: the original experiment's pool (Undermind D1 and Consensus `max` run A, already
graded), the `max` run B table and cited-only papers, and the new Hc list. Sol's Undermind list
is **not** added (it would add grading work without bearing on the effort question), so the
pool for recall is larger than any one Consensus list but not complete.

## 6. Matching and deduplication

A record is matched to an existing work by normalised DOI, then by normalised title against the
original pool's member records, then by the original experiment's recorded merges. Records that
match nothing become new works. Doubtful version pairs (preprint and published, conference and
journal) are merged by hand with the reason in `pool/merges.md`, using the topic's own merge rule;
OpenAlex may be checked. Within one list, later copies of a work score 0.

## 7. Relevance judgements

- **Carried forward:** every work in the original pool keeps its original grade (0, 1, 2) from
  `../<topic>/judgements/judgements.csv`, so the `max` run A numbers are unchanged.
- **New works** (from `max` run B or the `high` runs, not in the original pool) are graded by
  Claude in this session against that topic's frozen grading rules (its `PROTOCOL.md` section 8
  and any rules its `judgements/README.md` added before metrics), from a file with run labels
  removed and works shuffled (seed 20261211).
- **Evidence order for new works:** abstract in the Sol pool's `works.json`, if present; then a
  Scite `search_literature` DOI or title look-up; then OpenAlex `get_work`; then passages quoted in
  the Consensus reports. Works with only a title are judged on title and flagged.
- **Blinding is partial:** the judge launches the runs, knows that every new work came from
  `max` run B or a `high` run, and has read the earlier READMEs. Sol's own grades are not used,
  because they were made by another model to a stricter standard (see the Sol README).
- Grades are committed before any metric is computed.

## 8. Metrics

For each topic and each of the six Consensus lists (run A, run B and `high`; table and table plus
cited-only): list length; grade-2 works; precision over the full list; P@10 and P@20; relative
recall (grade-2 works over all grade-2 works in the topic pool); nDCG@10 and nDCG@20 (gains 3, 1,
0, ideal ranking over the pool). Positions past a list's end count as non-relevant.

Overlap on grade-2 works: Jaccard for `high` against run A, `high` against run B, and run A
against run B (the baseline); grade-2 works found by `high` but by neither `max` run; grade-2
works found by both `max` runs but missed by `high`.

Also reported per run: Consensus's own funnel (`retrieved`, `eligible`, `included`), `step_count`,
number of cited papers and time (C7).

## 9. Reading the results (fixed in advance)

On each topic and list type, `high` is called **within max-to-max variation** if its grade-2 count
lies inside the range of the two `max` runs widened by the gap between them (that is, from
min − gap to max + gap), and **below** or **above** otherwise. Across topics, the summary states
how many of the four topics fall in each class. One `high` run per topic: results are descriptive.

## 10. Records

`LOG.md` and `raw/` (every MCP call in the experiment window, verbatim, with the same redactions
as earlier experiments), `runs/`, `pool/`, `judgements/`, `analysis/`, `tools/`.

## 11. Session

- Session: `session_018kVMo5jouemJY2TNJpSevw`; configured model `claude-opus-5-5`, last served
  model reported by `get_session` as `claude-opus-5-5`.
- Branch: `claude/great-hypatia-1t960x`.
