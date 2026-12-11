# Two deep research agents on users' willingness to pay for academic library services

Undermind deep search and Consensus deep research (at `max` effort) were given one identical brief
on 10 December 2026, in the Claude Code cloud session that ran the
[screening](../2026-12-llm-screening-deep-research/README.md) and
[Boolean-search](../2026-12-llm-boolean-search-deep-research/README.md) experiments, with every step
recorded. The design repeats the Boolean-search protocol, including the secondary Consensus list
(D2c), on a library-science topic outside AI.

**Status: provisional.** Relevance was judged by an LLM (Claude), and no person has checked the
grades. One topic, one run per service: results are descriptive only.

- Session: `session_018kVMo7wrkfrYhYCE9TKZEE`; configured model `claude-opus-5-5`, last served
  model reported by `get_session` as `claude-opus-5-5`.
- Experiment window (UTC): `SINCE` 2026-12-10T18:32:51Z to `UNTIL` 2026-12-10T18:52:59Z; 20 MCP
  calls, all in [LOG.md](LOG.md) and `raw/`.
- Branch: `claude/elegant-meitner-ycltid`.

## What was run

Topic: *How willing are users to pay for academic library services?* Inclusion criterion: papers
that report empirical research on this, or that are meta-analyses, scoping reviews or systematic
reviews on it.

| Run | Service and tool | Setting | Items scored |
|---|---|---|---|
| D1 | Undermind `launch_deep_search` | default | 29 (full relevant-paper list, score order) |
| D2 | Consensus `create_thread` | `effort="max"` | 34 (the report's ranked table; primary) |
| D2c | same Consensus report | | 40 (the table, then 6 papers cited only in the text; secondary) |

## Commit order

1. `c6e866a` Protocol, frozen brief and judging rules (before any search; `SINCE` recorded straight after).
2. `815ab65` Raw responses, call log, parsed runs and pool, with two parser fixes (see deviations).
3. `6afc22f` Relevance judgements, before any metric was computed.
4. Metrics and this README.

## Headline results (provisional)

Pool: 103 records, 47 distinct records, **43 works** after four version merges; **28 meet the
inclusion criterion** (grade 2), 15 are near misses (grade 1), none are off topic. Recall is
relative recall against the 28. Full tables in [analysis/RESULTS.md](analysis/RESULTS.md).

| Run | List length | P@10 | P@20 | Precision, full list | Grade-2 works | Relative recall | Near misses in list |
|---|---|---|---|---|---|---|---|
| D1 Undermind | 29 | 1.00 | 0.95 | 0.83 | 24 | 0.86 | 2 |
| D2 Consensus table | 34 | 1.00 | 0.85 | 0.68 | 23 | 0.82 | 8 |
| D2c table + cited-only | 40 | 1.00 | 0.85 | 0.60 | 24 | 0.86 | 13 |

- **The two services found almost the same studies.** 20 of the 28 grade-2 works were found by
  both (Jaccard 0.74 on grade-2 works, the highest of the three experiments). Undermind found 4
  that Consensus's table missed: two Persian papers from the Iranian survey, a 1997 ILL study and a
  2014 Chinese CVM paper. Consensus found 3 that Undermind missed: two Portuguese reports from the
  b-on project, and a 2007 study with a one-line willingness-to-pay finding.
- **Consensus padded its table more.** Its last four rows are broad reviews and meta-analyses of
  library valuation or ROI, which it labelled as of "uncertain" or "limited" relevance itself;
  with three other near misses and an unverifiable entry, 8 of its 31 distinct works miss the
  criterion. Its cited-only papers add four public-library valuation studies and one
  library-policy survey, plus one qualifying study.
- **There is no qualifying review.** Neither service found a systematic review, scoping review
  or meta-analysis specifically on willingness to pay for academic library services. Undermind's
  report says so explicitly. Consensus listed four broader reviews; the closest, a systematic
  review of the perceived value of academic libraries, does not specifically cover willingness
  to pay.
- **The literature is small and heavily overlapping.** The 28 grade-2 works include three
  clusters of publications from single surveys (Iran: 4 papers from one survey of 854 users;
  Portugal: 5 works from the b-on project; Korea: 3 works by one team). Both services listed
  them as separate papers; Undermind's report flags the overlap, Consensus's table flags some of
  it. The number of independent studies is much smaller than 28.
- **Duplicates.** Each list has 3 positions that are second versions of a work already listed
  (conference and journal versions; English and Portuguese versions).
- **Undermind's own threshold.** All 17 papers at or above r = 1 are grade 2; the 12 below hold 7
  more grade-2 works, 2 near misses and 3 duplicates.
- **Sensitivity.** Counting only formal valuation designs (S3: four direct-question studies
  regraded 1) lowers precision at 20 to 0.80 for both services; the ordering does not change.
- **Time.** Undermind finished in about 5 minutes (in progress at 18:36:36, complete at 18:38:31).
  Consensus took about 14 to 18 minutes (created 18:33:09; running at 18:46:50, idle at 18:50:55).
  Its funnel reports 48,188,105 retrieved, 1,562 eligible and 94 included; its trace says
  "screening was incomplete".

## Across the three experiments

| Topic | Relevant works in pool | Undermind | Consensus table | Consensus with cited-only | Jaccard of relevant works |
|---|---|---|---|---|---|
| LLM title and abstract screening | 154 | 151 of 173 | 30 of 30 | 42 of 45 (post hoc) | 0.18 |
| LLM Boolean search strategies | 45 | 35 of 40 | 32 of 35 | 37 of 41 | 0.60 |
| Willingness to pay for academic library services | 28 | 24 of 29 | 23 of 34 | 24 of 40 | 0.74 |

Consensus's ranked table ran to 30, 35 and 34 rows. On small literatures that is enough, and the
two services converge; on a large literature it caps Consensus's recall.

## Safeguards (protocol 5.1 and 5.2)

| Safeguard | Held? |
|---|---|
| U1 new workspace, confirmed empty; U2 launch once; U3 no workspace search first | Yes (raw/003, raw/005) |
| U4 one complete read straight after completion; no `since` | Yes: 29 papers in one page (raw/009), 4 s after the completed status (raw/008) |
| U5 native score order; summary list for S2 | Score order used. **The written summary has no numbered ranked list, so S2 could not be computed.** |
| U6 `get_reference_info` for all cite keys; U7 no display tools | Yes (raw/010); no rate limits |
| C1 new thread, `effort="max"`, no filters, skill or attachments; no `add_to_thread` | Yes |
| C2 no downgrade | `max` accepted |
| C3 polls at least 20 s apart; 40-minute limit | Yes: polls about 4 minutes apart; finished within about 18 minutes |
| C4 two final reads | Yes (raw/014 report, raw/015 trace), after the poll that first returned `idle` (raw/013, identical to raw/014) |
| C5 ranked table as D2; cited-only papers as D2c | Yes: the table under "Ranked Relevant Papers" (34 rows); 6 cited-only papers |
| C6 account history not controlled | Recorded; this run drew on additional Consensus usage |

## Deviations and other disclosures

- **Two parser fixes after the Consensus result arrived**, both committed with the pool:
  1. Consensus's table gave papers as "Author (Year), *Title*", and some rows only described the
     paper. The parser now takes the italic title and matches rows to the report's citations by
     DOI, exact title or title prefix, using the cited title when matched. This implements the
     protocol's "matched by title" rule for this format.
  2. **The title normaliser removed every non-Latin character**, so Persian titles became empty
     strings: the pool builder would have merged all Persian-titled papers into one work, and
     prefix matching failed. Normalisation is now Unicode-aware in all three scripts. A check of the five
     earlier pools found no title that the old normaliser reduced to fewer than 15 characters, so
     they are unaffected; their scripts are unchanged.
- **Unverifiable record.** Consensus's row 28, "Lee (2013), Korean college library
  information-commons study", has no title or DOI and could not be looked up; it is graded 1.
- **Evidence.** 14 works were judged on supplementary evidence (9 Scite abstracts, 1 article
  opening from Scite, 2 OpenAlex abstracts, 2 sets of Consensus quotations) and 3 without an
  abstract. One Scite "abstract" was a repository's terms-of-use notice and was not used.
- **Deduplication.** Four manual merges with reasons in [pool/merges.md](pool/merges.md); the
  overlapping Iranian, Portuguese and Korean papers were not merged, because they are separate
  articles rather than versions.
- **Partial blinding.** The judge ran the searches and read both reports before judging.
- **Redactions.** The connected account's email address (raw/001); 10 link-resolver URLs and 32
  LibKey URLs in each of raw/013 to 015; 14 institutional proxy prefixes in raw/016. Ranked lists,
  the pool and the metrics are unaffected.
- **Vendor instructions not followed**, as in the earlier experiments; the Consensus report is in
  [runs/D2_consensus_report.md](runs/D2_consensus_report.md) and its trace in
  [runs/D2_agent_trace.txt](runs/D2_agent_trace.txt).

## Limitations

- One topic, one run per service.
- Relative recall only. This literature is scattered across library-science journals, conference
  proceedings, theses and non-English journals (Persian, Korean, Chinese, Portuguese, German), much
  of it without DOIs or abstracts in the big indexes. Both services' coverage of that grey and
  non-English literature is the main unknown; a hand search of LISTA, LISA and the Korean and
  Iranian LIS journals would test it.
- LLM judgements by the session that ran the searches, with no human audit; borderline grades are
  listed in [judgements/README.md](judgements/README.md).

## Files

[PROTOCOL.md](PROTOCOL.md), [LOG.md](LOG.md), `raw/`, `runs/` (D1, D2, D2c, report, trace),
`pool/`, `judgements/`, `analysis/`, `tools/`. To recompute after changing grades:
`python3 -I tools/compute_metrics.py`. To rebuild from the raw responses:
`python3 -I tools/parse_runs.py && python3 -I tools/build_pool.py && python3 -I tools/compute_metrics.py`.
