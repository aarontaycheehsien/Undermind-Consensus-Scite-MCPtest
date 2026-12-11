# Relevance judgements

`judgements.csv` grades the 49 works that were not in the original experiments' pools (after the four
manual merges in `../pool/merges.md`). Every other work keeps its original grade, read by
`tools/compute_metrics.py` from `../../<topic>/judgements/judgements.csv`, so the `max` run A numbers
are unchanged.

- Judge: Claude (configured model `claude-opus-5-5`), in the session that launched the `high` runs,
  from `../pool/blind_grading.md` (shuffled, seed 20261211, run labels removed).
- **Blinding is partial.** The judge knew that every new work came from `max` run B or a `high` run,
  and work IDs are numbered in order of first appearance (run B lists before `high` lists), so a high
  number hints at a `high`-only work.
- Rules: each topic's frozen rules (its `PROTOCOL.md` section 8 and the rules its own judging added).
  No rules were added here. Borderline grades say "borderline" in the note.
- Evidence: 20 works graded on a Sol-pool abstract (one, OA-N004, truncated); 27 on a Scite or OpenAlex abstract (9 of them
  because the Sol-pool abstract was truncated; deviation 2); 1 (WTP-N011) on passages quoted by
  Consensus; 1 (OA-N007) on title alone.
- Committed before any metric was computed.

| Topic | New works | Grade 2 | Grade 1 | Grade 0 |
|---|---|---|---|---|
| SCR | 12 | 11 | 1 | 0 |
| BOOL | 10 | 2 | 8 | 0 |
| WTP | 14 | 2 | 10 | 2 |
| OA | 13 | 3 | 10 | 0 |
