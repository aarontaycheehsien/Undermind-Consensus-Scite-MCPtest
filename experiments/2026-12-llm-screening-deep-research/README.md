# Two deep research agents on LLM title and abstract screening

Undermind deep search and Consensus deep research (at `max` effort) were given one identical
brief on 10 December 2026, in a Claude Code cloud session, with every step recorded. The design
follows the earlier experiment in `experiments/2026-12-mcp-query-formulation/` and its deep
search safeguards, with a new topic and no basic searches.

**Status: provisional.** Relevance was judged by an LLM (Claude), and no person has checked the
grades. One topic, one run per service: results are descriptive only.

- Session: `session_018kVMo7wrkfrYhYCE9TKZEE`; configured model `claude-opus-5-5`, last served
  model reported by `get_session` as `claude-opus-5-5`.
- Experiment window (UTC): `SINCE` 2026-12-10T17:09:46Z to `UNTIL` 2026-12-10T17:37:23Z; 32 MCP
  calls, all in [LOG.md](LOG.md) and `raw/`.
- Branch: `claude/elegant-meitner-ycltid`.

## What was run

Topic: *How well do large language models work as title and abstract screeners for evidence
synthesis?* Inclusion criterion: papers that report empirical research on this, or that are
meta-analyses, scoping reviews or systematic reviews on it.

| Run | Service and tool | Setting | Items scored |
|---|---|---|---|
| D1 | Undermind `launch_deep_search` | default (no effort setting) | 173 (full relevant-paper list, score order) |
| D2 | Consensus `create_thread` | `effort="max"` | 30 (the report's ranked table) |

The brief, parameters, pool rule, grading scale, decision rules S1 to S7 and metrics were fixed
in [PROTOCOL.md](PROTOCOL.md) before the first search.

## Commit order

1. `4930579` Protocol, frozen brief and judging rules (before any search; `SINCE` recorded straight after).
2. `9d2ff94` Metric script adapted to two runs (during the window, no results read).
3. `b202060` Run parser adapted to the new tool outputs (during the window; tested on D1's output).
4. `4dee8a1` Raw responses, call log, parsed runs and deduplicated pool.
5. `7fadc87` Relevance judgements, before any metric was computed.
6. Metrics, post hoc analysis and this README.

## Headline results (provisional)

Pool: 203 records, 177 distinct records, **164 works** after merging versions;
**154 meet the inclusion criterion** (grade 2), 10 are near misses (grade 1), none are off topic.
Recall is **relative recall** against the 154 grade-2 works the two runs found between them.
Full tables are in [analysis/RESULTS.md](analysis/RESULTS.md).

| Run | List length | P@10 | P@30 | P@50 | Grade-2 works found | Relative recall | Reviews found |
|---|---|---|---|---|---|---|---|
| D1 Undermind | 173 | 1.00 | 1.00 | 1.00 | 151 | 0.98 | 15 of 15 |
| D2 Consensus (max) | 30 | 1.00 | 1.00 | 0.60 | 30 | 0.19 | 3 of 15 |

- **Both agents were precise.** All 30 papers in Consensus's ranked table, and Undermind's first
  50, meet the inclusion criterion. Over its full list, 151 of Undermind's 161 distinct works
  do; the other 10 are near misses (for example a dataset paper, a guidance paper, LLM summaries
  shown to human screeners).
- **Recall differed by a factor of five.** Undermind found 151 of the 154 grade-2 works;
  Consensus's table had 30. Consensus found 3 works Undermind did not (a 2026 audited-triage
  preprint, a 2024 software-engineering conference paper and a 2024 journal paper by Syriani
  et al.); Undermind found 124 that Consensus did not.
- **Consensus's output format, not its search, capped its list.** Its search funnel reports
  796 eligible and 100 included papers, and its trace says it found "substantially more than
  20 candidates", yet the ranked table stops at 30 although the brief asked it to "list every
  relevant paper you find". The report also cites 15 papers that are not in its own table.
  Counting those (post hoc, [analysis/POSTHOC_D2_CITED.md](analysis/POSTHOC_D2_CITED.md))
  raises Consensus to 42 grade-2 works (relative recall 0.27) and 6 of 15 reviews.
  Asked afterwards for the 100 "included" papers, the same thread listed only 20, all
  already cited; the 100 are not retrievable through the MCP tools
  ([posthoc_followup/](posthoc_followup/README.md)).
- **Reviews.** The brief asked for systematic reviews, scoping reviews and meta-analyses.
  Undermind returned all 15 review-type works in the pool; Consensus's table returned 3.
- **At equal depth the two cannot be separated.** Both have P@30 = 1.00 and nDCG@30 = 1.000.
  With the stricter "primary focus" reading of multi-stage studies (sensitivity analysis S1),
  P@20 is 0.95 for Undermind and 0.90 for Consensus.
- **Undermind's own threshold.** Its 129 papers at or above its "precisely relevant" score
  (r = 1) hold 125 grade-2 works; the 44 below it hold 26 more grade-2 works, 7 grade-1 works
  and 11 duplicate versions. Stopping at r = 1 would have missed 26 relevant works, many of
  them conference abstracts.
- **Duplicates.** Undermind listed preprint and published versions separately: 12 of its 173
  positions are second versions of a work already listed (protocol section 7 scores them 0).
  Consensus's table had none, though its cited-only papers included two versions of table entries.
- **Time.** Undermind finished in under 6 minutes (in progress at 17:13:37, complete at
  17:15:45). Consensus took about 22 to 25 minutes (created 17:10:52; running at 17:32:34,
  idle at 17:35:39).

## Safeguards (protocol 5.1 and 5.2)

| Safeguard | Held? |
|---|---|
| U1 new workspace, confirmed empty | Yes (raw/003) |
| U2 launch once | Yes |
| U3 no workspace search before D1 | Yes |
| U4 polls at least 30 s apart; one complete read of the list, straight after completion; no `since` | Yes: polls about 2 minutes apart; pages at offsets 0, 50, 100 and 150 read within 7 s of each other (raw/012 to 015) |
| U5 native score order; summary list for S2 | Score order used. **The written summary has no numbered ranked list, so S2 could not be computed.** |
| U6 metadata with `get_reference_info` | Yes (raw/016 to 019) |
| U7 no display tools, rate limits | Yes; no rate limits |
| C1 new thread, `effort="max"`, no filters, skill or attachments | Yes |
| C2 no downgrade | `max` was accepted |
| C3 polls at least 20 s apart; 40-minute limit | Yes: polls about 3 minutes apart; finished in about 25 minutes |
| C4 two final reads | Yes (raw/028 report, raw/029 trace), after the poll that first returned `idle` (raw/027). All three idle responses have the same report; the parser uses raw/027, `runs/D2_consensus_report.md` is taken from raw/028 |
| C5 ranked table as D2 | Yes: the table under "Systematic Reviews and Ranked Paper List" |
| C6 account history not controlled | Recorded |

## Deviations and other disclosures

- **Planned changes from the earlier design** are listed in protocol section 12: Consensus's
  `effort` parameter replaces `mode`; `get_reference_info` replaces `get_paper_info`; the brief
  adds "list every relevant paper you find" and the inclusion criterion; new grading rules.
- **Decision rules added while judging.** Interpretations of S1 and S2, and rules S8 to S11,
  were written before any metric was computed ([judgements/README.md](judgements/README.md)).
- **Evidence.** 14 works were judged on title alone, most of them conference abstracts. One work
  (W164) was judged on an OpenAlex abstract retrieved for a duplicate check; the protocol listed
  only Undermind, Scite and Consensus quotations as evidence sources.
- **Deduplication.** Ten manual version merges and one considered-and-rejected merge, each with
  its reason, in [pool/merges.md](pool/merges.md) and `tools/build_pool.py`. One OpenAlex call
  checked the doubtful Syriani et al. pair.
- **Metric script changed after the first computation**: values in `metrics.csv` are now
  rounded to four decimals instead of three (the earlier rounding displayed 50/154 as 0.33 in
  one table and 0.32 in another), and an exploratory section was added. No value changed beyond
  rounding.
- **Post hoc analyses**, labelled as such: the reviews/primary studies split in RESULTS.md, and
  [analysis/POSTHOC_D2_CITED.md](analysis/POSTHOC_D2_CITED.md), which grades one new work and
  merges one preprint after the main judgements were committed.
- **Partial blinding.** The judge ran the searches, read Undermind's report and parsed both
  lists before judging.
- **Usage check.** `Consensus.get_usage` was called once before the protocol commit, outside
  the window; it is not in the log.
- **Redactions.** The connected account's email address (raw/001); 10 link-resolver URLs and 28
  LibKey URLs in each of raw/027 to 029; 16 institutional proxy prefixes in raw/030. Each raw
  file's `redactions` field counts what was changed. Ranked lists, the pool and every metric are
  unaffected.
- **Vendor instructions not followed.** Consensus asked the calling agent to show its link first
  with fixed anchor text, to write its document out byte for byte and to limit chat output to
  two or three sentences. Undermind asked for an interactive progress card, DOI-linked cite keys
  and a check for existing searches before launching. None was followed beyond saving the
  Consensus report to [runs/D2_consensus_report.md](runs/D2_consensus_report.md) and its trace to
  [runs/D2_agent_trace.txt](runs/D2_agent_trace.txt); the raw responses keep the instructions.

## Limitations

- One topic, one run per service. The earlier replications in this repository found that deep
  research lists change between runs, Consensus's more than Undermind's.
- Relative recall: a relevant paper that neither agent returned is invisible. The pool is
  dominated by Undermind's list, so the recall comparison favours the longer list by design; a
  known-item check against an independent review's included studies would test this.
- The literature is large and fast-moving, and many of the works are 2026 preprints and
  conference abstracts. Precision here means "meets the inclusion criterion on its abstract", not
  "is a sound study".
- LLM judgements, made by the session that ran the searches, with no human audit.
- The two services' output contracts differ: Undermind returns a scored list, Consensus a report
  with a table it caps. The comparison measures what each returns to a calling agent, which is
  what an agent user receives.

## Files

- [PROTOCOL.md](PROTOCOL.md): the frozen design.
- [LOG.md](LOG.md) and `raw/`: every MCP call in the window, with verbatim (redacted) responses.
- `runs/`: parsed D1 and D2 lists, the Consensus report and its agent trace.
- `pool/`: deduplicated works, merges, the blind judging file and supplementary evidence.
- `judgements/`: grades and decision rules.
- `analysis/`: `metrics.csv`, `RESULTS.md`, `POSTHOC_D2_CITED.md`.
- `posthoc_followup/`: the post hoc request for Consensus's 100 included papers.
- `tools/`: the scripts (Python 3 standard library only). To recompute after changing grades:
  `python3 -I tools/compute_metrics.py && python3 -I tools/posthoc_d2_cited.py`. To rebuild from
  the raw responses: `python3 -I tools/parse_runs.py && python3 -I tools/build_pool.py`, then the
  two metric scripts. `tools/extract_mcp_log.py` rebuilt `raw/` and `LOG.md` from the session
  transcript, which exists only in the original container.
