# Optimising the Scite Boolean query (post hoc, 6 December 2026)

A follow-up to [`2026-12-mcp-query-formulation`](../2026-12-mcp-query-formulation/). There,
Scite's Boolean run (B1) was its weakest formulation in all three runs: P@20 0.20, with 4 directly
relevant works in its top 20. This folder asks why, and whether a better-built Boolean does better
in the same Scite `search_literature` tool.

**Status: exploratory and post hoc.** Not pre-registered. The relevance judgements are by an LLM
(Claude), the same model that designed the queries and could see which works were relevant in the
original pool. The winning query is therefore tuned to this topic and this pool: treat the gain as
an upper bound until it is tested on a fresh topic.

## Why the original Boolean did badly

1. **It searched full text.** Scite's `term` "searches across title, abstract, and full-text" (tool
   description). The original Boolean matched 6,591 papers (6,637 on the 6 December rerun). Almost
   any systematic review that mentions ChatGPT anywhere, and has a "search strategy" in its methods,
   satisfies all three concept blocks. The top 20 filled with systematic reviews *about* LLMs
   (empathy, ophthalmology, licensing examinations) rather than studies of LLMs *writing* searches.
2. **Its three concepts co-occur in every systematic review.** "Search strategy" and "systematic
   review" appear together in the abstract of nearly any review. Restricting the original query to
   title or abstract (V1) cut hits to 108 but still let LLM-topic reviews through: P@20 rose only to
   0.30.
3. **Vocabulary gaps.** `"systematic review"` does not match "systematic literature review", used by
   two relevant titles. "Search string", "query formulation/refinement", "systematic searching" and
   "generative AI" were missing.

## What Scite's query parser accepts (tested 6 December 2026)

| Syntax | Works? | Note |
|---|---|---|
| `title:(a OR "b c")`, `abstract:(...)` inside `term` | Yes | The key to precision |
| Separate `abstract` or `title` parameter with Boolean | No | Returned 0 hits and an empty parsed query |
| Single-word truncation, `strateg*` | Yes | |
| Truncation inside a phrase, `"search strateg*"` | No | 0 hits |
| Nested `(... AND ...) OR (... AND ...)` | Yes | Used in V5 |

## Variants

All run on 6 December 2026 with `limit` 20, `offset` 0, no filters. Full query strings are in `runs/`.

| Run | Design | Hits |
|---|---|---|
| B1 | Original frozen Boolean, run 4 December (from the original experiment) | 6,591 |
| B1r | B1 rerun on 6 December, the same-day control | 6,637 |
| V1 | B1's terms, each concept restricted to title or abstract | 108 |
| V3 | Expanded vocabulary, all three concepts in title or abstract | 649 |
| V4 | Expanded vocabulary, LLM in title or abstract, search concept in title, **no** systematic-review concept | 294 |
| **V2** | Expanded vocabulary, LLM and systematic-review concepts in title or abstract, **search concept in title only** | **48** |
| V5 | V2 plus "AI"/"artificial intelligence", OR a title-only branch (LLM/AI term AND Boolean/search-strategy term) | 207 |

## Results at rank 20

Primary reading: the original grades, plus grades for works not in the original pool
([extra_judgements.csv](extra_judgements.csv)). It follows the original judge's precedent (W037)
that a study using an LLM to *find* studies for a systematic review is grade 2. The strict reading
puts those studies, W037 included, at grade 1. Recall uses every grade-2 work now known (39 primary,
33 strict), so it is not comparable with the original experiment's recall; P@20 is.

| Run | P@20 primary | P@20 strict | nDCG@20 primary | nDCG@20 strict | Original 28 grade-2 works in top 20 |
|---|---|---|---|---|---|
| B1 | 0.20 | 0.20 | 0.448 | 0.448 | 4 |
| B1r | 0.20 | 0.20 | 0.449 | 0.449 | 4 |
| V1 | 0.30 | 0.30 | 0.537 | 0.537 | 5 |
| V3 | 0.40 | 0.35 | 0.437 | 0.414 | not computed |
| V4 | 0.35 | 0.25 | 0.441 | 0.323 | not computed |
| **V2** | **0.85** | **0.70** | **0.889** | **0.737** | **10** |
| V5 | 0.80 | 0.65 | 0.889 | 0.721 | 10 |

V2's complete result set is only 48 records (40 distinct works). It contains 25 grade-2 works
(primary) or 21 (strict), and 15 of the original 28.

For scale, from the original experiment (same P@20 definition): Scite keywords 0.35, Consensus
question 0.55, Undermind semantic search 0.65, both deep research agents 0.80.

## Against the best Undermind and Consensus basic searches

Undermind's hypothetical abstract and Consensus's natural-language question were the best basic
runs of those services in the original experiment; their figures are copied from its
[metrics.csv](../2026-12-mcp-query-formulation/analysis/metrics.csv). R@20 here counts only the
original 28 grade-2 works, so it matches the original figures. Rebuild with
`python tools/compare.py`, which also writes `analysis/comparison.csv`.

**Primary reading**

| Run | P@10 | P@20 | R@20 | nDCG@10 | nDCG@20 |
|---|---|---|---|---|---|
| Undermind, hypothetical abstract | 1.00 | 0.65 | 0.46 | 1.000 | 0.822 |
| Consensus, natural-language question | 0.70 | 0.55 | 0.39 | 0.827 | 0.749 |
| Scite, original Boolean (4 Dec) | 0.40 | 0.20 | 0.14 | 0.642 | 0.448 |
| Scite, original Boolean rerun (6 Dec) | 0.40 | 0.20 | 0.14 | 0.642 | 0.449 |
| Scite V1: original terms, title or abstract only | 0.50 | 0.30 | 0.18 | 0.696 | 0.537 |
| Scite V3: wider vocabulary, title or abstract | 0.40 | 0.40 | 0.21 | 0.419 | 0.437 |
| Scite V4: search concept in title, no systematic-review concept | 0.60 | 0.35 | 0.18 | 0.629 | 0.441 |
| **Scite V2: search concept in title (recommended)** | **0.90** | **0.85** | **0.36** | **0.907** | **0.889** |
| Scite V5: V2 plus AI terms and a title-only branch | 0.90 | 0.80 | 0.36 | 0.956 | 0.889 |

**Strict reading.** The Undermind and Consensus rows do not change, because neither returned an
"LLM as literature finder" study in its top 20. Of the Scite rows, only these change:

| Run | P@10 | P@20 | R@20 | nDCG@10 | nDCG@20 |
|---|---|---|---|---|---|
| Scite V3 | 0.40 | 0.35 | 0.21 | 0.419 | 0.414 |
| Scite V4 | 0.50 | 0.25 | 0.18 | 0.482 | 0.323 |
| Scite V2 | 0.60 | 0.70 | 0.36 | 0.672 | 0.737 |
| Scite V5 | 0.70 | 0.65 | 0.36 | 0.736 | 0.721 |

How to read it:

- **V2 leads Undermind on precision at rank 20 but not at rank 10, and finds fewer of the original
  relevant works** (R@20 0.36 against 0.46). Undermind's whole top 10 is relevant.
- **Under the strict reading, V2's lead over Consensus narrows to precision only** (P@20 0.70
  against 0.55; nDCG@20 0.737 against 0.749).
- **V2 also returns relevant works outside the original pool,** which the R@20 column does not
  credit. Against all 39 grade-2 works now known, V2's R@20 is 0.44. Undermind and Consensus were
  not rescored against that larger set, because their lists were judged only within the original pool.
- **Not like for like.** Undermind and Consensus ran once on 4 December with queries fixed in advance.
  The Scite variants were built on 6 December after seeing which works were relevant.
- **Either way, Scite's weak Boolean result came mainly from how the query was built,** not from
  Boolean searching as such.

## Interpretation

- **Field restriction plus putting the most discriminating concept in the title is what worked.**
  V2's only structural difference from V3 is that the search concept must be in the title. That
  moved P@20 from 0.40 to 0.85 (primary). The concept that defines the topic (LLMs *writing
  searches*) has to be the one you constrain hardest, because the other two concepts co-occur in
  thousands of irrelevant reviews.
- **Dropping the systematic-review concept (V4) let in SQL, Cypher and knowledge-graph query
  generation.** It is needed, but in title or abstract, not title only.
- **Broadening the LLM concept to "AI" (V5) added nothing at rank 20** and quadrupled the hit count.
  It did not recover the missed works it was designed for within the top 20.
- **V2 trades recall for precision.** It misses 13 of the original 28 grade-2 works. Some lack a
  search-concept phrase in the title (for example "AI-Augmented Search", "structured search",
  "PICO-based queries"); others meet every concept on the pooled abstract but appear to have no
  abstract in Scite, so only a title match can reach them. For a high-recall search, run V2 for the
  top of the list and page through a broader variant such as V5, or union with the keyword run.
- **Duplicate records cost slots.** arXiv and publisher versions, figshare deposits and
  search-strategy deposits on searchRxiv and Zenodo each take a rank. No query syntax removes them
  cleanly.

## Recommended query for this topic (V2)

```
(title:("large language model" OR "large language models" OR "language model" OR "language models" OR LLM OR LLMs OR ChatGPT OR GPT OR "GPT-4" OR "generative AI" OR "generative artificial intelligence" OR chatbot OR chatbots) OR abstract:("large language model" OR "large language models" OR "language model" OR "language models" OR LLM OR LLMs OR ChatGPT OR GPT OR "GPT-4" OR "generative AI" OR "generative artificial intelligence" OR chatbot OR chatbots))
AND title:(Boolean OR "search strategy" OR "search strategies" OR "search string" OR "search strings" OR "search query" OR "search queries" OR "query generation" OR "query formulation" OR "query refinement" OR "literature search" OR "literature searches" OR "literature searching" OR "database search" OR "database searching" OR "systematic searching" OR "scholarly search")
AND (title:("systematic review" OR "systematic reviews" OR "systematic literature review" OR "systematic literature reviews" OR "evidence synthesis" OR "scoping review" OR "scoping reviews") OR abstract:("systematic review" OR "systematic reviews" OR "systematic literature review" OR "systematic literature reviews" OR "evidence synthesis" OR "scoping review" OR "scoping reviews"))
```

Send it as one line in `term`.

## Limitations

- **Post hoc and tuned on the answer key.** The vocabulary was chosen after reading the titles of
  the 28 grade-2 works. A fair test needs a new topic, with queries written before searching.
- **Judge and designer are the same model.** 56 records outside the original pool were graded here
  (and 6 more mapped to pooled works as versions): 17 on abstracts, 39 on title alone, mostly
  clearly off-topic ones such as SQL query generation. No person has checked any grade.
- **The primary reading is generous** to "LLM as literature finder" studies, following the original
  W037 grade. The strict reading is shown beside it.
- **One topic, one run per variant.** Scite's index changed between 4 and 6 December (6,591 to 6,637
  hits), though B1's top 20 scored the same.
- **Response bodies were not archived** in `raw/` as in the original experiment; `runs/` keeps the
  query, hit count and ranked DOIs read from each response.

## Files

- `runs/`: one JSON per variant (label, query, hit count, ranked DOIs).
- `extra_judgements.csv`: grades for records outside the original pool, with rule, evidence and the
  strict-reading grade. The `work` column merges versions with pooled works (W046, W006, W079) or
  with each other (X01).
- `tools/score.py`: recomputes everything from the files above and the original experiment's
  `pool/works.json` and `judgements/judgements.csv`. Run `python tools/score.py`; it writes
  `analysis/metrics.csv`.
- `tools/compare.py`: the comparison with Undermind and Consensus above. Run
  `python tools/compare.py`; it writes `analysis/comparison.csv`.
- `tools/strict_all.py`: every run of the original experiment (basic and deep) and every Scite
  variant, scored under the strict reading only, with recall out of all 33 works graded 2 under
  that reading. Run `python tools/strict_all.py`; it writes `analysis/strict_all.csv`. These are the
  figures in Appendix D of the draft post.
