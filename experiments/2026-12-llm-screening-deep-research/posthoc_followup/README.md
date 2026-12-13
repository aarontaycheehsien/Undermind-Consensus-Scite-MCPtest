# POST HOC: asking Consensus for its 100 "included" papers

**Not part of the pre-registered experiment.** Protocol rule C1 forbade `add_to_thread` during the
experiment. This follow-up was made afterwards, at the user's request, to see whether the 100
papers in D2's search funnel ("796 eligible, 100 included") could be retrieved.

## What was done

- 2026-12-10T17:46:56Z `get_usage`: 98% of the seat's included Consensus usage for the billing
  period had been used (0% before the experiment's single `max` run).
- 17:46:59Z `add_to_thread` on the D2 thread, `effort` left at the default (`standard`), asking for
  all 100 included papers as one table, without new searches.
- 17:48:01Z `get_thread`: the follow-up was idle. Its report is in
  [consensus_followup_report.md](consensus_followup_report.md); calls are in [LOG.md](LOG.md) and
  `raw/` (no redactions were needed).

## Result

Consensus listed **20 papers, not 100**, and stated that "the prior turn's result set contains
20 unique papers". All 20 were already among the 31 papers cited in the D2 report (11 of them
in its ranked table), so the follow-up added no new papers.

Its explanation is not reliable:

- It says the 30-row ranked table held only 20 distinct papers. That is false: the table has 30
  distinct works with 30 different DOIs (`runs/D2.json`).
- It suggests the "100 included" figure came from study counts inside the reviews. That is a
  guess. D2's own agent trace ends with "Read 100 papers (abstracts)" and the funnel line
  "100 included in the analysis" (`runs/D2_agent_trace.txt`).

The likelier reading is that the follow-up agent sees only a small set of papers carried over
from the first turn, not the 100 the first turn screened. Either way, **the 100 papers are not
retrievable through the MCP tools**: `get_thread` returns only the cited papers (31) and the IDs
of the papers read in full text (34), and the follow-up could not reconstruct the rest.

The primary results and the post hoc scoring in `analysis/` are unchanged.
