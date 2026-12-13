# Undermind deep search and Consensus deep research compared on four topics

**Status: provisional.** Four topics, one run per service, relevance judged by an LLM (Claude) and
not checked by a person. Recall is relative to what the two services found between them. Read the
findings as indicative, not as a ranking of the services.

## Summary

The four topics fall into two groups. Two have large literatures (154 and 45 qualifying papers in
the pool); two have small ones (28 and 9).

- **At the top of the list the two services are equivalent.** Precision at 10 was 1.00 for both on
  three topics, and the curves overlap for the first 10 to 20 papers on every topic.
- **On the large topics, Undermind's advantage is list length.** It returned as many papers as the
  literature supported (173 on screening), while Consensus's ranked table stopped at 30 and 35. At
  equal depth the two were indistinguishable; Undermind won only by continuing past where Consensus
  stopped.
- **On the small topics the two converge, and Consensus pads.** Both found most of the same studies
  (overlap of qualifying papers 0.74 and 0.78). Consensus found everything on the smallest topic but
  filled the rest of its table with near misses; Undermind returned shorter, cleaner lists.
- **Undermind was three to five times faster** (about 5 minutes against 14 to 25 minutes), and a
  single Consensus max-effort run used about 98% of the seat's monthly allowance.
- **Each service found qualifying papers the other missed on every topic.** Neither is sufficient
  alone for systematic searching.

## What was compared

| | Undermind | Consensus |
|---|---|---|
| Tool | `launch_deep_search` (no effort setting) | `create_thread`, `effort="max"` |
| List scored | its full relevant-paper list, in score order | the ranked table in its report; also the table followed by papers its report cites outside the table |
| Brief | identical text for both, stating the user's inclusion criterion (empirical studies, or systematic reviews, scoping reviews and meta-analyses) | |

Each experiment followed a protocol committed before any search: frozen brief, every MCP call logged
with its verbatim response, one pooled and deduplicated set of papers, and blind grading committed
before any metric. Grade 2 means the paper meets the inclusion criterion; grade 1 is a near miss. See
the four experiment folders:

- [LLM title and abstract screening](../2026-12-llm-screening-deep-research/README.md)
- [LLM-generated Boolean search strategies](../2026-12-llm-boolean-search-deep-research/README.md)
- [Willingness to pay for academic library services](../2026-12-library-wtp-deep-research/README.md)
- [OpenAlex alone for systematic reviews](../2026-12-openalex-sr-deep-research/README.md)

## Results by group

### Group 1: topics with many relevant papers

| | LLM title and abstract screening | LLM Boolean search strategies |
|---|---|---|
| Qualifying papers in pool | 154 | 45 |
| Undermind: returned (qualifying) | 173 (151) | 40 (35) |
| Consensus table: returned (qualifying) | 30 (30) | 35 (32) |
| Consensus with cited-only papers | 45 (42) | 41 (37) |
| Precision@10, Undermind / Consensus | 1.00 / 1.00 | 1.00 / 1.00 |
| Precision@20, Undermind / Consensus | 1.00 / 1.00 | 1.00 / 0.95 |
| At equal depth (30; 35): P / R, Undermind | 1.00 / 0.19 | 0.89 / 0.69 |
| At equal depth (30; 35): P / R, Consensus | 1.00 / 0.19 | 0.91 / 0.71 |
| Full-list relative recall, Undermind / Consensus | 0.98 / 0.19 | 0.78 / 0.71 |
| Overlap of qualifying papers (Jaccard) | 0.18 | 0.60 |
| Time, Undermind / Consensus | under 6 min / 22 to 25 min | about 5 min / 18 to 21 min |

**Screening.** Both services' first 30 papers were all relevant and identical in score. The
difference is that Undermind kept going: its 173 papers held 151 qualifying ones, against 30 in
Consensus's table. Consensus's funnel reported 100 papers "included" and its report cited 31, but the
ranked table stopped at 30, although the brief asked it to list every relevant paper. Adding the 15
papers it cited outside the table raised it only to 42.

**Boolean search.** With a smaller literature the gap almost closed: Undermind 35 qualifying papers
from 40, Consensus 32 from 35 (37 with cited-only papers). Each missed papers the other found.
Undermind missed an 85-review anaesthesiology study of LLM-generated search strings and three
reviews; Consensus missed mostly small single-topic studies and two scoping reviews.

**Group verdict.** When the literature is large, Undermind's list grows with it and Consensus's does
not. Ranking quality is not the difference; list length is.

### Group 2: topics with few relevant papers

| | Willingness to pay for academic library services | OpenAlex alone for systematic reviews |
|---|---|---|
| Qualifying papers in pool | 28 | 9 |
| Undermind: returned (qualifying) | 29 (24) | 10 (7) |
| Consensus table: returned (qualifying) | 34 (23) | 20 (9) |
| Consensus with cited-only papers | 40 (24) | 29 (9) |
| Precision@10, Undermind / Consensus | 1.00 / 1.00 | 0.70 / 0.90 |
| At equal depth (29; 10): P / R, Undermind | 0.83 / 0.86 | 0.70 / 0.78 |
| At equal depth (29; 10): P / R, Consensus | 0.76 / 0.79 | 0.90 / 1.00 |
| Full-list precision, Undermind / Consensus | 0.83 / 0.68 | 0.70 / 0.45 |
| Overlap of qualifying papers (Jaccard) | 0.74 | 0.78 |
| Qualifying review found by either | none | none |
| Time, Undermind / Consensus | about 5 min / 14 to 18 min | about 5 min / about 15 min |

**Willingness to pay.** The two found almost the same studies (20 of 28 by both). Undermind was
slightly better at equal depth. Consensus ended its table with four broad library-valuation reviews
that it labelled as of uncertain relevance itself, and its cited-only papers were mostly
public-library studies, so its whole-list precision fell to 0.68. Much of this literature is in
Persian, Korean, Portuguese, German or Chinese, and it includes theses and proceedings; both services
found non-English work, but their coverage of it is the main unknown.

**OpenAlex for systematic reviews.** The one topic where Consensus was clearly better: its first 10
papers held all 9 qualifying studies, against 7 in Undermind's list of 10. Consensus then filled rows
11 to 20 and its cited-only papers with general studies of OpenAlex coverage and metadata, which its
own report called indirect evidence. Undermind returned a short list and said explicitly that no
review of the topic exists. This result depends on one grading rule: general coverage studies were
graded as near misses because they do not test searching for evidence synthesis.

**Group verdict.** When the literature is small, the two services find largely the same studies.
Consensus's fixed-size table becomes an advantage for recall and a cost for precision; Undermind's
shorter list is cleaner but can stop too early.

## Strengths and weaknesses

### Undermind

| Strengths | Weaknesses |
|---|---|
| Fast and consistent: about 5 minutes on every topic | Missed qualifying papers Consensus found on every topic (3, 7, 3 and 2) |
| List length follows the literature (10 to 173 papers) | Its "precisely relevant" threshold (r = 1) would have dropped 26, 12, 7 and 3 qualifying papers |
| Higher whole-list precision on three topics (Boolean search a near tie) | Lists preprint and published versions separately (12 of 173 positions on screening) |
| Clean, scored, machine-readable output with abstracts and DOIs | Report summarises; no verbatim quotations |
| States plainly when no review exists | |

### Consensus (max effort)

| Strengths | Weaknesses |
|---|---|
| Top-ranked papers as good as Undermind's; best of the two on the smallest topic | Ranked table capped at about 20 to 35 rows whatever the topic size |
| Found qualifying papers Undermind missed on every topic | The papers behind its "included" count (52 to 100) cannot be retrieved; a follow-up returned only 20 already-cited papers |
| Report with verbatim quotations, search funnel and agent trace | Cites papers outside its own table (6 to 15 per topic) |
| Often flags duplicates and labels weaker entries | Pads small literatures with near misses |
| | Messier output: author-year rows, descriptions instead of titles, missing DOIs, one unverifiable entry |
| | Slow (14 to 25 minutes) and costly: one run used about 98% of a monthly seat allowance |

## Recommendations

1. **Large or unfamiliar literatures: start with Undermind.** It is faster and its list does not cap
   out. Read below its relevance threshold and remove duplicate versions.
2. **Small, focused questions where the best few papers and quotations matter: Consensus is
   competitive**, if the time and cost are acceptable. Read the whole report, not only the table, and
   expect near misses at the bottom of the list.
3. **Anything approaching systematic searching: use both, then database searching.** The services'
   unique finds were not trivial (they included large primary studies and reviews), and relative
   recall says nothing about papers that neither found.

## Limitations

- One run per service per topic; earlier replications in this repository showed deep research lists
  vary between runs, Consensus's more than Undermind's.
- Relative recall only; the true size of each literature is unknown.
- One judge (Claude), who also ran the searches; grades are unchecked by a person. Borderline grades
  are listed in each experiment's `judgements/README.md`.
- Inclusion criteria and grading rules were adapted per topic, so absolute values are not comparable
  across topics; comparisons within a topic are.
- Consensus's cost was observed from its usage counter; Undermind's cost was not measured.

## Sources

Metrics: [analysis/metrics.csv](analysis/metrics.csv), recomputed by `tools/compare.py` from each
experiment's committed pool, judgements and ranked lists. Chart:
[analysis/comparison_chart.png](analysis/comparison_chart.png). Times: each experiment's `LOG.md`.
Consensus usage: `experiments/2026-12-llm-screening-deep-research/posthoc_followup/raw/001_Consensus_get_usage.json`.
