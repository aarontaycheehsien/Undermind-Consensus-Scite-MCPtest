# Consensus deep research at `high` effort against `max`, on the four deep research topics

Consensus `create_thread` was run at `effort="high"` on 11 December 2026 with the frozen brief of
each of the four deep research experiments, and compared with the two `max` runs already recorded
for each topic: run A (Claude Opus 5.5 session, 10 December) and run B (GPT-6.2 Sol session,
11 December). The difference between the two `max` runs is the noise baseline.

**Status: provisional.** Relevance was judged by an LLM (Claude) and no person has checked the
grades. One `high` run per topic: results are descriptive.

- Protocol: [PROTOCOL.md](PROTOCOL.md), committed (`6a77d1a`) before any search.
- Session `session_018kVMo5jouemJY2TNJpSevw`; configured model `claude-opus-5-5`, last served
  model reported by `get_session` as `claude-opus-5-5`. Branch `claude/great-hypatia-1t960x`.
- Window (UTC): 2026-12-11T12:29:33Z onward; 46 MCP calls, all in [LOG.md](LOG.md) and `raw/`.

## Headline results (provisional)

Grade-2 works (those meeting the topic's inclusion criterion) in each Consensus ranked table, with
the list length after the slash:

| Topic | Grade-2 works in pool | `max` A | `max` B | `high` | `high` against the max-to-max band | Time, `max` A / B / `high` |
|---|---|---|---|---|---|---|
| LLM title and abstract screening | 166 | 30/30 | 40/40 | 30/30 | within (band 20 to 50) | 22–25 / 20 / 4–8.5 min |
| LLM-generated Boolean search | 47 | 32/35 | 29/30 | 24/25 | **below** (band 26 to 35) | 18–21 / 12 / 4–8.5 min |
| Willingness to pay, academic libraries | 30 | 23/34 | 20/29 | 11/18 | **below** (band 17 to 26) | 14–18 / 11 / 4–8.5 min |
| OpenAlex alone for systematic reviews | 12 | 9/20 | 10/11 | 5/20 | **below** (band 8 to 11) | 15 / 10 / 4–8.5 min |

Adding the papers each report cites outside its table gives the same classes: screening 42, 68 and
43 (within); Boolean 37, 36 and 25; willingness to pay 24, 22 and 13; OpenAlex 9, 12 and 5 (all
below). Full tables: [analysis/RESULTS.md](analysis/RESULTS.md).

- **`high` found fewer relevant papers on three of the four topics, by more than the two `max`
  runs differ from each other.** On the three smaller literatures it found 75–83% (Boolean),
  48–55% (willingness to pay) and 50–56% (OpenAlex) of the relevant works in one `max` table.
- **On screening, the table size decides, not the effort level.** Both settings produced a table of
  30 to 40 rows, all relevant, from a pool of 166 relevant works; `high` listed or cited 7 relevant
  works that neither `max` run listed or cited (11 against the `max` tables alone). With a literature this large, every short list is a different sample.
- **`high` adds almost nothing the `max` runs miss on the small topics:** 1 relevant work on Boolean
  search and none on willingness to pay or OpenAlex. In the other direction, `high` missed 10, 6 and 4
  relevant works that **both** `max` runs found, among them both Persian-language willingness-to-pay
  studies and Gusenbauer's 59-database citation-coverage study.
- **Precision held on Boolean search (0.96) but fell elsewhere.** Willingness to pay 0.61 against
  0.68–0.69; OpenAlex 0.25 against 0.45 and 0.91. On OpenAlex, `high` filled ranks 6 to 20 with
  general metadata and coverage studies (grade 1 under rule S2), the padding that run A also showed.
- **`high` does far less work.** Consensus's own funnel: 261 to 466 eligible papers and 47 to 65
  agent steps, against 796 to 2,167 eligible papers and 92 to 155 steps at `max`. All four `high`
  runs finished between 3.8 and 8.5 minutes after launch, running at the same time; `max` took 10 to
  25 minutes per topic.

**Practical reading:** for a quick orientation, `high` finished in under 8.5 minutes against 10 to
25 at `max`, and its top 10 were as precise as `max` on three topics (all 10 relevant). For anything recall-oriented, such as scoping a review
or checking coverage of a small literature, `high` misses a third to a half of what `max` finds.
The cap on Consensus's ranked table (about 30 to 40 rows), not the effort setting, limits it on
large topics.

## What was run

| Run | Topic | Thread | `high` accepted | Table rows | Cited papers | Eligible / included (Consensus funnel) | Steps |
|---|---|---|---|---|---|---|---|
| H-SCR | Screening | `r1NH3NoUShmNV8hAMAue-w` | yes | 30 | 44 | 362 / 100 | 50 |
| H-BOOL | Boolean search | `JAc0bjJqSVSIySisJg3ELg` | yes | 25 | 26 | 261 / 100 | 49 |
| H-WTP | Willingness to pay | `vNAo0RiXTaydxa5qFm_U3w` | yes | 18 | 25 | 466 / 100 | 65 |
| H-OA | OpenAlex | `Rf1U13XSQe6-7bs9Miuw6Q` | yes | 20 | 21 | 311 / 24 | 47 |

Each brief was copied verbatim from the topic's protocol; no filters, skill or attachments.

## Pools and grades

Pool per topic = the original experiment's pool (Undermind and `max` run A, already graded) plus
`max` run B's table and cited-only papers plus the `high` lists. Original grades were carried
forward unchanged, so run A's numbers match the earlier experiments. The 49 works new to the pools
(after four version merges, [pool/merges.md](pool/merges.md)) were graded against each topic's
frozen rules: [judgements/](judgements/README.md).

Run B is regraded here by the original judge's standard, not taken from the Sol replication, whose
grades were stricter. Run B's table counts here (40, 29, 20, 10) are therefore higher than in the Sol
README (35, 24, 16, 11).

## Deviations and disclosures

1. **Parser rule extended after the reports were read, before grading.** Two `high` reports
   formatted their ranked lists in ways the frozen rule ("the first table with a Rank column") does
   not read: screening heads its rank column "Ranked Paper" with cells such as "1. Title", and
   OpenAlex splits ranks 1 to 20 across two consecutive tables. The rule now also reads both. Read
   literally, the rule gives screening its citation order (44 papers, 43 relevant) and OpenAlex a
   5-row table (5 relevant); both are scored as `Hlit` in `analysis/metrics.csv`, and neither changes
   a classification.
2. **Truncated abstracts.** Nine Sol-pool abstracts that ended in "..." were replaced by full OpenAlex
   abstracts (from raw/035 to raw/046; three of those twelve look-ups returned no abstract or were for a
   record later merged). One truncated abstract (OA-N004) had no replacement.
3. **Merges made while grading:** the AHRQ report of the Adam et al. living review joined the journal
   article (as the screening experiment did), and a medRxiv preprint joined its Trials article.
4. **Timing.** Polls were about four minutes apart around completion, so completion is known only to
   lie between the last "running" poll (12:33:26 to 12:33:39) and the first "idle" poll (12:37:48 to
   12:38:11); launches were at 12:29:37 to 12:29:46 (session clock). Consensus's `created_at` reads
   about 47 seconds later than the session clock. The four `high` runs ran at the same time; the
   `max` runs did not.
5. **One rate-limited poll** (raw/008), retried a minute later.
6. **Partial blinding.** The judge launched the runs and knew that every new work came from run B or
   a `high` run; new-work IDs follow first appearance, so high numbers hint at `high`-only works.
7. **Redactions:** institutional LibKey links (34 to 74 per report read) and proxy prefixes, as in
   earlier experiments. Ranked lists and metrics are unaffected.
8. **Usage.** The seat had used 100% of its included Consensus usage before the runs; they drew on
   organisation-managed additional usage.

## Limitations

- One `high` run per topic against two `max` runs; the max-to-max band is a rough noise estimate
  from two points.
- The `max` runs are one and two days older; the Consensus index or agent may have changed.
- Relative recall: works no run found are invisible. Grades are LLM judgements with no human audit.

## Files

[PROTOCOL.md](PROTOCOL.md), [LOG.md](LOG.md), `raw/`, `runs/` (all lists, `high` reports and
traces), `pool/`, `judgements/`, `analysis/` ([RESULTS.md](analysis/RESULTS.md), `metrics.csv`,
`overlap.csv`), `tools/`. Rebuild: `python3 -I tools/parse_runs.py && python3 -I tools/build_pool.py
&& python3 -I tools/add_evidence.py && python3 -I tools/compute_metrics.py`.
