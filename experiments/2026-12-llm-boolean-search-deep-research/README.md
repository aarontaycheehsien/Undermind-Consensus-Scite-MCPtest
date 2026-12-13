# Two deep research agents on LLM-generated Boolean search strategies

Undermind deep search and Consensus deep research (at `max` effort) were given one identical
brief on 10 December 2026, in the Claude Code cloud session that ran the
[screening experiment](../2026-12-llm-screening-deep-research/README.md), with every step recorded.
The design repeats that experiment on a new topic, with two lessons built in from the start: the
papers Consensus cites outside its ranked table are pooled and scored as a secondary list (D2c),
and the judging rules added there are fixed in advance.

**Status: provisional.** Relevance was judged by an LLM (Claude), and no person has checked the
grades. One topic, one run per service: results are descriptive only.

- Session: `session_018kVMo7wrkfrYhYCE9TKZEE`; configured model `claude-opus-5-5`, last served
  model reported by `get_session` as `claude-opus-5-5`.
- Experiment window (UTC): `SINCE` 2026-12-10T17:56:28Z to `UNTIL` 2026-12-10T18:18:24Z; 24 MCP
  calls, all in [LOG.md](LOG.md) and `raw/`.
- Branch: `claude/elegant-meitner-ycltid`.

## What was run

Topic: *How well do large language models work to generate Boolean search strategies for evidence
synthesis?* Inclusion criterion: papers that report empirical research on this, or that are
meta-analyses, scoping reviews or systematic reviews on it.

| Run | Service and tool | Setting | Items scored |
|---|---|---|---|
| D1 | Undermind `launch_deep_search` | default | 40 (full relevant-paper list, score order) |
| D2 | Consensus `create_thread` | `effort="max"` | 35 (the report's ranked table; primary) |
| D2c | same Consensus report | | 41 (the table, then 6 papers cited only in the text; secondary) |

## Commit order

1. `d6cad91` Protocol, frozen brief, judging rules (before any search; `SINCE` recorded straight after).
2. `fabd343` Parser change to read titles that wrap over lines (during the window, tested on D1's output).
3. `8cb809a` Raw responses, call log, parsed runs and deduplicated pool.
4. `b5fb597` Relevance judgements, before any metric was computed.
5. Metrics and this README.

## Headline results (provisional)

Pool: 116 records, 52 distinct records, **50 works**; **45 meet the inclusion criterion**
(grade 2), 5 are near misses (grade 1), none are off topic. Recall is relative recall against the
45. Full tables in [analysis/RESULTS.md](analysis/RESULTS.md).

| Run | List length | P@10 | P@20 | P@30 | Precision, full list | Grade-2 works | Relative recall | Reviews found |
|---|---|---|---|---|---|---|---|---|
| D1 Undermind | 40 | 1.00 | 1.00 | 0.90 | 0.88 | 35 | 0.78 | 6 of 10 |
| D2 Consensus table | 35 | 1.00 | 0.95 | 0.90 | 0.91 | 32 | 0.71 | 7 of 10 |
| D2c table + cited-only | 41 | 1.00 | 0.95 | 0.90 | 0.90 | 37 | 0.82 | 8 of 10 |

- **On this topic the two services are close.** Precision is similar at every depth, and the
  number of relevant works differs by 3 (35 against 32), or 2 the other way if Consensus's
  cited-only papers are counted (35 against 37).
- **Neither found everything; together they found much more.** 25 grade-2 works were found by
  both; Undermind found 10 that Consensus's table missed, and Consensus found 7 that Undermind
  missed (Jaccard 0.60). Undermind's misses include an 85-review anaesthesiology study of
  LLM-generated search strings, an orthopaedic study, a computer-science benchmark with LLM
  baselines, and three reviews: the Lieberum et al. scoping review, the Rashid et al. systematic
  review and the Adam et al. living review. Consensus's misses are mostly small single-topic
  studies, two scoping reviews and a 2023 system paper.
- **Contrast with the screening topic.** There, Undermind returned 173 papers and Consensus 30
  (151 against 30 relevant works). Here the literature is smaller (45 relevant works in the
  pool), Undermind returned 40 and Consensus 35. Consensus's table appears to run to about 30 to
  35 rows whatever the size of the literature, so it loses most on large topics.
- **Duplicates.** Consensus's table lists two pairs of versions (the AutoBool preprint and paper;
  the SR4CS preprint and proceedings version) and labels them as the same work itself; Undermind
  lists the AutoBool pair as two papers. Second copies score 0.
- **Undermind's own threshold.** All 23 papers at or above its "precisely relevant" score (r = 1)
  are grade 2; the 17 below it hold 12 more grade-2 works, 4 grade-1 works and 1 duplicate.
  Stopping at r = 1 would have missed 12 of its 35 relevant works.
- **Sensitivity.** Regrading multi-stage studies (S1) or component-only studies (S3) to grade 1
  moves precision by 0.05 to 0.10 and does not change the ordering of the runs.
- **Time.** Undermind finished in about 5 minutes (in progress at 17:59:53, complete at 18:01:49).
  Consensus took about 18 to 21 minutes (created 17:56:49; running at 18:14:31, idle at 18:17:35).
  Its funnel reports 70,802,814 retrieved, 1,087 eligible and 100 included; it cited 33 papers.

## Safeguards (protocol 5.1 and 5.2)

| Safeguard | Held? |
|---|---|
| U1 new workspace, confirmed empty | Yes (raw/003) |
| U2 launch once; U3 no workspace search first | Yes |
| U4 one complete read straight after completion; no `since` | Yes: the 40-paper list in one page (raw/009), 3 s after the completed status (raw/008) |
| U5 native score order; summary list for S2 | Score order used. **The written summary has no numbered ranked list, so S2 could not be computed.** |
| U6 `get_reference_info` for all cite keys; U7 no display tools | Yes (raw/010); no rate limits |
| C1 new thread, `effort="max"`, no filters, skill or attachments; no `add_to_thread` | Yes |
| C2 no downgrade | `max` accepted |
| C3 polls at least 20 s apart; 40-minute limit | Yes: polls 3 to 4 minutes apart; finished within about 21 minutes |
| C4 two final reads | Yes (raw/016 report, raw/017 trace), after the poll that first returned `idle` (raw/015, identical to raw/016) |
| C5 ranked table as D2; cited-only papers as D2c | Yes: the table under "Ranked List of Relevant Papers" (35 rows); 6 cited-only papers |
| C6 account history not controlled | Recorded; this run drew on additional usage, because 98% of the seat's included usage had been used before it |

## Deviations and other disclosures

- **Parser change during the window**: Undermind wrapped two long titles over several lines; the
  parser was changed to read them (commit `fabd343`) after D1's list had been read and before any
  Consensus result was available.
- **Evidence.** 11 works were judged on supplementary evidence (6 Scite abstracts, 4 OpenAlex
  abstracts, 1 set of Consensus quotations) and one (W036) on title alone.
- **Deduplication.** One manual merge (AutoBool) with its reason in [pool/merges.md](pool/merges.md);
  the SR4CS pair merged on identical titles.
- **Partial blinding.** The judge ran the searches and had read both services' reports. Before
  this experiment the judge had also read the README of the earlier experiment on a related
  topic, which names a few papers.
- **Redactions.** The connected account's email address (raw/001); 10 link-resolver URLs and 38
  LibKey URLs in each of raw/015 to 017; 12 institutional proxy prefixes in raw/018. Ranked lists,
  the pool and the metrics are unaffected.
- **Vendor instructions not followed.** As in the screening experiment: Consensus's link-first
  display, verbatim document and short-reply instructions; Undermind's progress cards,
  DOI-linked cite keys and check for existing searches. The Consensus report is saved in
  [runs/D2_consensus_report.md](runs/D2_consensus_report.md) and its trace in
  [runs/D2_agent_trace.txt](runs/D2_agent_trace.txt).

## Limitations

- One topic and one run per service; deep research lists vary between runs.
- Relative recall: works neither service returned are invisible. With a Jaccard overlap of 0.60
  between the two runs, the pool itself is probably incomplete. A known-item check against the
  included studies of a recent review of this topic would test that.
- LLM judgements by the session that ran the searches, with no human audit. The borderline grades
  are listed in [judgements/README.md](judgements/README.md).
- The earlier experiment on a related topic (`../2026-12-mcp-query-formulation/`) used a
  different brief, `mode="deep"` and a different grading scale; its results are not compared here.

## Files

[PROTOCOL.md](PROTOCOL.md), [LOG.md](LOG.md), `raw/`, `runs/` (D1, D2, D2c, report, trace),
`pool/`, `judgements/`, `analysis/`, `tools/`. To recompute after changing grades:
`python3 -I tools/compute_metrics.py`. To rebuild from the raw responses:
`python3 -I tools/parse_runs.py && python3 -I tools/build_pool.py && python3 -I tools/compute_metrics.py`.
