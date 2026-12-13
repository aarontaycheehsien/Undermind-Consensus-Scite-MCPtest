# Two deep research agents on using OpenAlex alone for systematic reviews

Undermind deep search and Consensus deep research (`max` effort) were given one identical brief
on 10 December 2026, in the same Claude Code session and with the same protocol as the
[library WTP experiment](../2026-12-library-wtp-deep-research/README.md) (secondary Consensus list
D2c, Unicode-aware parsing). Every call is in [LOG.md](LOG.md) and `raw/` (18 calls, window
2026-12-10T19:01:04Z to 19:17:11Z). **Provisional:** LLM-judged, one topic, one run each.

The user's request named only the topic; the inclusion criterion of their three previous requests
(empirical research, or systematic/scoping reviews and meta-analyses) was carried over and stated
in [PROTOCOL.md](PROTOCOL.md) before the searches.

## Commit order

`0700a8d` protocol → `4527565` raw responses, runs and pool → `25cb4c3` judgements (before
metrics) → metrics and this README.

## Headline results (provisional)

Pool: 59 records, **30 works**; **9 meet the criterion** (grade 2), 21 are near misses (general
OpenAlex coverage or metadata studies without an evidence-synthesis aim), none off topic.

| Run | List length | P@10 | Precision, full list | Grade-2 works | Relative recall |
|---|---|---|---|---|---|
| D1 Undermind | 10 | 0.70 | 0.70 | 7 | 0.78 |
| D2 Consensus table | 20 | 0.90 | 0.45 | 9 | 1.00 |
| D2c table + cited-only | 29 | 0.90 | 0.31 | 9 | 1.00 |

- **The evidence base is tiny.** Nine studies test OpenAlex for evidence-synthesis searching; most
  are 2025 to 2026 and three come from one Monash team (Rajit et al.). Neither service found a
  systematic review of them.
- **Consensus found all nine and ranked them first**: its top 10 holds all nine. It found two that
  Undermind missed: a 2026 single-database living-guideline simulation including OpenAlex
  (https://doi.org/10.1016/j.jclinepi.2026.112349) and the CESAR citation-expansion workflow
  (https://doi.org/10.26434/chemrxiv.15011880/v1). Undermind found none that Consensus missed.
- **Consensus then padded.** Rows 11 to 20 of its table and all 9 cited-only papers are general
  coverage and metadata studies (languages, regions, document types, abstracts, references), which
  the report itself labels as indirect evidence. Undermind returned a short, cleaner list (10
  papers, 7 relevant) and said explicitly that no review exists.
- **This reverses the screening result.** On the large screening literature Consensus's capped
  table lost badly on recall; here, with a small literature, Consensus's breadth found everything.
- **The verdict is sensitive to one rule.** Counting general coverage studies as relevant (rule S2)
  would raise Consensus's precision sharply; they were excluded because they do not test searching
  for evidence synthesis.
- **Time.** Undermind about 5 minutes (complete by 19:06:20); Consensus about 15 minutes (created
  19:01:32, idle at 19:16:36). Consensus funnel: 67,014,614 retrieved, 861 eligible, 52 included.

## Across the four experiments

| Topic | Relevant works | Undermind | Consensus table | Jaccard of relevant works |
|---|---|---|---|---|
| LLM title and abstract screening | 154 | 151 of 173 | 30 of 30 | 0.18 |
| LLM Boolean search strategies | 45 | 35 of 40 | 32 of 35 | 0.60 |
| WTP for academic library services | 28 | 24 of 29 | 23 of 34 | 0.74 |
| OpenAlex alone for systematic reviews | 9 | 7 of 10 | 9 of 20 | 0.78 |

## Safeguards and disclosures

All Undermind (U1 to U7) and Consensus (C1 to C6) safeguards held: one launch each; the 10-paper
D1 list read once, 3 s after completion (raw/006, raw/007); two final Consensus reads (raw/011,
raw/012) after the first idle poll (raw/010, identical). Undermind's summary has no numbered ranked
list, so sensitivity analysis S2 was not computed. Evidence: 19 supplementary abstracts (15 Scite,
4 OpenAlex), 1 work on title alone. OpenAlex was used only for metadata look-ups of individual
works, never to search. Redactions: account email (raw/001), 2 link-resolver and 36 LibKey URLs in
each of raw/010 to 012, 18 proxy prefixes in raw/013. Vendor display instructions not followed, as
before. Limitations: relative recall from two runs; LLM judgements by the session that ran the
searches; a fast-moving literature (many 2026 preprints).

Files: `runs/` (D1, D2, D2c, report, trace), `pool/`, `judgements/`, `analysis/`, `tools/`.
Recompute with `python3 -I tools/compute_metrics.py`.
