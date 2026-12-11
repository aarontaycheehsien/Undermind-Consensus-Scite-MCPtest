# Protocol (draft): deep research agents against published reviews' included studies, Arm B

Status: **DRAFT, not frozen.** Written 2026-12-11. Nothing in sections 3 to 13 has been run.
Host: Claude Code cloud session. Tools are called directly with the parameters below.

This protocol keeps the services, settings and safeguards of the four December 2026 deep research
experiments (for example `experiments/2026-12-llm-screening-deep-research/PROTOCOL.md`) but
replaces the pooled LLM judge with an external gold standard: the included studies of published
reviews. Arm B is retrospective. Arm A (prospective: reviews still in progress, scored once their
included studies are final) will have its own protocol.

## 0. Decisions to confirm before the first freeze

Each decision has a default. The investigator confirms or changes them, and the protocol is then
frozen for selection (section 14).

| ID | Decision | Default |
|---|---|---|
| Q1 | Number of reviews and runs | 12 reviews; 3 runs per service per review (72 runs) |
| Q2 | Sampling frame | OpenAlex, Library and Information Sciences subfield, open access (section 3) |
| Q3 | Consensus date filter | Off: the date limit is given in the brief text to both services, for symmetry (section 5) |
| Q4 | Gold-standard check | The investigator checks every gold list against the review before the second freeze |
| Q5 | Human check of adjudication | The investigator grades a blind random sample of 50 non-gold items (section 9) |
| Q6 | Undermind workspaces | A new workspace for every run (36 workspaces in the user's account) |
| Q7 | Consensus budget | Approve about 36 `max` runs from the organisation's additional usage (section 12) |
| Q8 | Conflicts | Exclude reviews the investigator wrote or knows well |
| Q9 | Full texts | Open-access reviews only; paywalled ones only if the investigator supplies the PDF |

## 1. Purpose and questions

1. What share of a published review's included studies does each service find, run with a brief
   built from that review's eligibility criteria and search date?
2. How much do leaks of the target review inflate that share?
3. How much of what each service misses is not in its index at all (coverage failure) rather than
   in the index but not found (retrieval failure)?
4. How much do results vary between repeated runs of the same brief?

## 2. Design overview

| Element | Choice |
|---|---|
| Unit of analysis | Target review (12), with 3 replicate runs per service |
| Services | Undermind `launch_deep_search` (default); Consensus `create_thread` (`effort="max"`) |
| Brief | Built from the review's methods section, written before the gold standard is extracted, identical for both services and all replicates |
| Gold standard | The review's included studies, counted at study level |
| Leak control | Date limit in the brief; anti-leak wording rules; target review and its versions removed before scoring; leak flags and index probes; leak-stratified analyses |
| Primary outcome | Per-review mean recall at full list length, Undermind D1 against Consensus D2c |

### Why the leak matters here

Both services can reach a review's included studies through the review itself. The Consensus tool
description states that its agent crawls citations forward and backward. Undermind's server
instructions state that its tools can follow citations. If a service finds the target review, or
a version of it, recall partly measures whether the service can find the answer key.

Citation chasing from other sources is legitimate search practice (Hirt et al., 2024) and is not
treated as a leak. Only the target review and its versions are controlled.

## 3. Selection of target reviews

### 3.1 Sampling frame

OpenAlex works, open access, of type article or review, whose title contains "systematic review",
"scoping review" or "meta-analysis" (stemmed), and whose primary topic is in the subfield Library
and Information Sciences (OpenAlex subfield 3309). Two recency strata:

- **Fresh**: published from 2026-09-01 to the date of the selection freeze. These reviews are the
  most likely to be absent from the services' indexes and from model training data.
- **Established**: published from 2024-01-01 to 2025-12-31.

Feasibility count on 2026-12-11 (OpenAlex `search_works`, preview only; no candidates screened):
35 records in the fresh stratum (20 from 2026-10-01 onwards) and 210 in the established stratum.
These counts include protocols and other ineligible records. The fresh stratum may not fill
(section 3.4).

### 3.2 Eligibility of a target review

All must hold:

- **E1.** Described as a systematic review, scoping review or meta-analysis (including rapid
  reviews with systematic methods). Not an umbrella review, overview or protocol.
- **E2.** Reports the sources searched, the last search date to at least the month, and a flow of
  records with counts (identified, screened, included).
- **E3.** Lists every included study individually with a reference, and states how many studies
  it included.
- **E4.** Includes 5 to 150 studies, all of them primary studies.
- **E5.** States eligibility criteria clearly enough to write the brief: at least the population
  or concept and the study designs.
- **E6.** Full text in English is available to the investigator (Q9).
- **E7.** Not an update, and no earlier version of the same review is found in OpenAlex by title
  and first author.
- **E8.** The topic does not overlap the four earlier experiments, and the review meets the
  conflict rule (Q8).
- **E9.** Not retracted.
- **E10.** At least 70% of its included studies can be resolved to a DOI, an OpenAlex ID or a
  complete bibliographic record. This is checked during gold extraction (section 4.3). A review
  that fails is replaced by the next eligible candidate. The replacement depends only on the
  review, not on any run.

### 3.3 Strata and sampling

The design has two size strata: small (5 to 25 included studies) and large (26 to 150), crossed
with the two recency strata. Three reviews go in each of the four cells, 12 in all.

1. Retrieve every record in each recency stratum by paging the frame query, sort by OpenAlex ID,
   and shuffle with a fixed seed: 20261211 for fresh, 20261212 for established.
2. Screen in shuffled order against E1 to E9, recording each decision and reason in
   `selection/screening.csv`.
3. Assign each eligible review to its size cell. Stop when every cell holds three reviews.

### 3.4 Fallback

If a fresh cell is unfilled once the stratum is exhausted:

1. Extend the fresh window back to 2026-07-01. The new records are shuffled with the same seed
   and appended after the original order.
2. If the cell is still unfilled, fill it from the other size cell in the fresh stratum.

Every fallback is logged.

## 4. Per-review preparation

The order is fixed so that knowing the gold standard cannot shape the brief.

1. Read the review's title, abstract and methods section only. Extract the objective, the
   eligibility criteria, any date limits and the last search date into
   `reviews/Rxx/criteria.md`.
2. Write the brief (section 4.1) and run `tools/brief_check.py`.
3. **Commit the criteria and brief for all 12 reviews.**
4. Only then read the included studies and build the gold standard (section 4.3) and the target
   set (section 4.4).

Disclosure: Claude writes the briefs and later runs the searches, so blinding is partial. The
commit order shows that every brief predates its gold standard.

### 4.1 Brief template

```
Find primary studies for an evidence synthesis that uses the eligibility criteria below.

Review question: <one or two sentences paraphrasing the review's objective>
Population or participants: <...>
Intervention, exposure or concept: <...>
Comparator: <... or "not required">
Outcomes: <... or "not restricted">
Context or setting: <...>
Eligible study designs: <...>
Other limits: <languages, publication types, geography stated by the review, or "none">
Publication date: only studies made public on or before <D Month YYYY>[, and on or after <D Month YYYY>]. Do not include anything published after <D Month YYYY>.

Include only primary studies that meet these criteria. Do not include systematic reviews, scoping reviews, meta-analyses, narrative reviews, editorials, commentaries or protocols. Include eligible studies regardless of their findings. Provide a ranked list of eligible studies, most relevant first, with titles and DOIs where available. List every eligible study you find; do not pad the list with ineligible studies.
```

The date limit is the review's last search date. If only a month is reported, it is the last day of
that month. Any lower date limit the review applied is added.

### 4.2 Wording rules for the brief

- **W1.** Written from the review's objective and eligibility criteria only.
- **W2.** No run of three consecutive content words (stop words removed, case and punctuation
  ignored) shared with the review's title, and no run of six consecutive words shared with its
  abstract. Checked by `tools/brief_check.py`. A technical term that cannot be reworded is listed
  with a reason in `reviews/Rxx/brief_exceptions.md`.
- **W3.** No author names, journal, publication year, DOI, registration number, list of
  databases, or number of included studies. The earlier briefs' "Aim for at least 20" line is
  dropped because any number would leak the size of the gold standard.
- **W4.** No statement that the criteria come from a published review.
- **W5.** The same text for both services and all three replicates.

### 4.3 Gold standard

- G is the review's included studies, from its included-studies table, appendix or marked
  reference list. Studies listed as ongoing or awaiting classification are excluded.
- Each report is resolved with OpenAlex `resolve_references` (at most 25 references per call).
  Unresolved reports are kept with their full reference and matched by title.
- Where the review links several reports to one study, the study is the unit. Otherwise each
  report is one study.
- If the review lists studies it excluded at full text, these are recorded in
  `reviews/Rxx/review_excluded.json` and used in section 9.
- Output: `reviews/Rxx/gold.json`. Its SHA-256 hash is recorded in `gold/HASHES.txt` at the
  second freeze.
- The investigator checks every gold list against the review (Q4).

### 4.4 Target set

T is the target review plus every known version: preprint, published protocol, registry record,
conference abstract or poster, thesis, and corrections. T is found with OpenAlex searches by
title and by first author, is recorded in `reviews/Rxx/target_versions.json`, and is extended if
a new version surfaces during scoring (logged).

## 5. Runs

Run IDs: `Rxx-U1` to `Rxx-U3` (Undermind) and `Rxx-C1` to `Rxx-C3` (Consensus).

| List | Service | Content | Role |
|---|---|---|---|
| D1 | Undermind | Full ranked output, every score | Primary |
| D1t | Undermind | D1 items with r of at least 1 | Secondary |
| D2 | Consensus | First table with a Rank column | Secondary |
| D2c | Consensus | D2, then cited-only papers in order of first citation | Primary |

D2c is primary here, not D2, because recall against a fixed gold standard should credit every study
a service names. D1 already includes everything Undermind names.

### Safeguards

Safeguards U1 to U7 and C1 to C6 of the earlier protocols apply, with these changes:

- **U1 changed.** A new, empty workspace for each run (Q6), named `ArmB Rxx Uk`.
- **U3 changed.** No `search_papers`, look-up or upload in any run workspace, ever. Probes and
  coverage checks use a separate workspace (sections 6 and 7).
- **C1 changed.** No `filters` (Q3). If Q3 is changed to on, the filter is `year_max` and
  `month_max` equal to the date limit, and nothing else.
- **C2 unchanged.** No silent downgrade from `max`.

### Order and concurrency

- Reviews run in random order (seed 20261213).
- For each review, launch the three Consensus threads, then the three Undermind searches,
  concurrently. If a service refuses concurrent runs, run them in sequence and log it.
- All six runs for a review take place on the same UTC day.
- Consensus `get_usage` is called before the first run of each review and logged.

## 6. Leak probes and flags

### Probes

Probes run straight after the last run of each review. Running them after, not before, means a
probe cannot affect a run. A negative probe after the runs also implies the target was absent
during them, unless records are removed from indexes.

- **P1, Undermind.** In the probe workspace, `lookup_references_by_metadata` with the title and
  DOI of every member of T.
- **P2, Consensus.** `search(query=<exact title>, page_size=10)` for every member of T. The probe is
  positive if that member appears in the results.
- **P3, OpenAlex.** `get_work` for every member of T, to record indexing and dates.

### Flags

- **L1, output leak.** A member of T appears anywhere in a run's output: D1 at any score, the
  Consensus table, cited papers or report text.
- **L2, trace leak (Consensus only).** The agent trace shows a search result, citation crawl or
  look-up that involves a member of T. Undermind returns no comparable trace. If its output
  reports search steps, they are checked the same way.
- **L3, index exposure.** P1 or P2 is positive for that service.

Each run's leak status is one of:

- **observed**: L1 or L2;
- **exposed**: L3 without L1 or L2;
- **unexposed**: none of the three.

Later evidence syntheses on the same topic, published after the date limit, are also flagged when
they appear in an output (exploratory flag L4).

## 7. Coverage checks

These run after all runs of all reviews, in the probe workspace. For each gold study that all
three runs of a service missed:

- Undermind: `lookup_references_by_metadata`.
- Consensus: `search(query=<title>, page_size=10)`.

At most 60 misses are checked per review per service. If there are more, a random sample of 60 is
drawn (seed 20261214) and the result extrapolated. A miss is a **coverage failure** if the study is
not in the index and a **retrieval failure** if it is.

## 8. Scoring

### Pre-processing of each run's list

1. Parse into ranked records (title, DOI, year), using the earlier `parse_runs.py` logic,
   including Unicode-aware title normalisation.
2. Remove members of T and record L1 with their ranks.
3. Remove items dated after the date limit, unless they match a gold study. Dates come from the
   service's year and, for items in the limit's year, from OpenAlex `publication_date` (earliest
   version). Removals are counted as date non-compliance. Sensitivity analysis K1 keeps these
   items in place as non-gold.
4. Later copies of the same work within a run count as non-relevant at their rank.
5. Recompute ranks.

### Matching to the gold standard

Matching uses DOI, then normalised title, then manual version merges (preprint and journal,
conference and journal, thesis and article, translations). Merges are listed with reasons in
`reviews/Rxx/matches.md`, and OpenAlex is used for doubtful cases. A gold study counts as found if
any of its reports is found.

## 9. Adjudication of non-gold items (secondary)

- Every non-gold item in the union of a review's six runs is judged at title and abstract level
  against that review's criteria, as E (eligible), N (not eligible) or U (unclear).
- Items matching `review_excluded.json` are N, with the reason "excluded by the review at full
  text".
- The judge is Claude, from a shuffled file without run or service labels (seed 20261215).
  **Blinding is partial**, and these results are labelled LLM adjudication.
- The investigator grades a random sample of 50 items blind to Claude's grades (Q5). Cohen's kappa
  is reported.
- Gold-based results are primary. Adjudicated results only qualify precision.

## 10. Metrics

### Per run

- **Recall@k**: gold studies found in the top k, divided by |G|, at k = 10, 20, 50, 100, full
  length and k_m. k_m, the matched depth for a review, is the smaller of the two services' median
  list lengths across that review's runs.
- **Coverage-adjusted recall** at full length: found divided by (|G| minus the gold studies
  confirmed absent from that service's index).
- **Gold precision@k**: gold-matching items in the top k, divided by k. Positions beyond the end of
  the list count as non-relevant, as in the earlier protocols. This is a lower bound.
- **Adjudicated precision@k**: gold plus E items, divided by k. Sensitivity analysis K2 also
  counts U items.
- **nDCG@k**: gain 1 for gold, 0 otherwise. The ideal ranking places min(k, |G|) gold studies first.
- List length, date non-compliance, and time from launch to completion.

### Per review and service

- Mean, minimum and maximum of each metric across the three runs.
- Recall of the union of the three runs.
- Mean pairwise Jaccard similarity between runs.

## 11. Analyses

- **A1, primary.** Per-review mean recall at full length, D1 against D2c, reported:
  - in a per-review table;
  - as the median of per-review differences (Undermind minus Consensus), with a bootstrap 95%
    interval across reviews (10,000 resamples, seed 20261216);
  - by recency and size stratum.

  A service is described as finding more of the gold standard only if its mean recall is higher
  in at least 9 of the 12 reviews and the interval excludes zero. Otherwise the result is
  described as no clear difference. A Wilcoxon signed-rank test is exploratory only.
- **A2.** Matched-depth recall@k_m, and gold precision and nDCG at 10 and 20.
- **A3.** The secondary lists D1t and D2.
- **A4.** Coverage-adjusted recall, and coverage failures against retrieval failures.
- **A5, leak.**
  - (a) Rates of L1, L2 and L3 by service and stratum.
  - (b) Recall of runs with and without L1, within the same review and service.
  - (c) Recall by leak status (observed, exposed, unexposed).
  - (d) Comparisons between services use only L1 and L3, which are measured the same way for
    both. L2 can be seen only for Consensus, so excluding runs on L2 would penalise the more
    transparent service; L2 is reported descriptively.
- **A6.** Variation between runs.
- **A7.** Brief compliance: the share of reviews and of out-of-window items in each output.
- **A8, exploratory.** Recall on the chase-resistant subset: gold studies cited by no evidence
  synthesis (other than T) that was published before the date limit, according to OpenAlex. High
  recall there cannot come from chasing earlier reviews. It can still come from search or from T,
  so it is read together with the leak status.

The primary analysis uses all runs. Leak strata are pre-specified secondary analyses, not
exclusions, because excluding runs would select on behaviour linked to the outcome.

## 12. Budget and time

- **Consensus.** In the first December experiment, one `max` run took the included allowance from
  0% to 98% (`get_usage`). Every later run drew on the organisation's additional usage. This arm
  needs 36 `max` runs, about 25 probe searches (one per member of T) and at most 720 coverage
  searches (60 per review). Q7 must be approved before freezing.
- **Undermind.** 36 deep searches. Plan limits are checked with `get_orientation` at the start and
  logged.
- **Time.** Earlier runs took about 5 minutes for Undermind and 14 to 25 minutes for Consensus. With
  three concurrent runs per service, a review takes about 30 to 45 minutes. All 12 reviews need two
  to three working sessions.
- **Fallback.** If the budget is short, Q1 drops to 2 runs per service. This decision is made
  before the first run and never after seeing results.

## 13. Records and tools

### Folder layout

| Path | Contents |
|---|---|
| `selection/` | Frame queries and responses, shuffled orders, `screening.csv`, fallback log |
| `reviews/Rxx/` | `criteria.md`, `brief.txt`, `brief_exceptions.md`, `gold.json`, `target_versions.json`, `review_excluded.json`, `matches.md`, `runs/`, `raw/` |
| `probes/`, `coverage/` | Probe and coverage-check calls and responses |
| `adjudication/` | Shuffled file, grades, the investigator's sample and kappa |
| `analysis/` | Metrics CSV and RESULTS.md |
| `LOG.md` | Every MCP call, in order, generated by the earlier `extract_mcp_log.py` with the same redactions |

### Tools

`tools/brief_check.py`, `tools/build_gold.py` and `tools/score_gold.py` are written, tested on a
synthetic example, and committed before the first run. Metrics are computed only by these scripts.

## 14. Freezes and deviations

1. **Draft.** This commit.
2. **Frozen for selection.** The investigator confirms Q1 to Q9. The protocol is updated and
   committed before any candidate is screened.
3. **Frozen before any search.** Selection log, criteria and briefs (committed before gold
   extraction), gold standards, target sets, hashes, and the scoring scripts are committed.
4. **Deviations.** Any later change is a dated entry in `DEVIATIONS.md`, giving the reason and
   whether it was made before or after seeing any run.

## 15. Limitations stated in advance

- **The gold standard is incomplete.** A review's included set reflects its own sources,
  languages and screening errors. Recall here means recall of that set. Gold precision understates
  precision, so adjudication qualifies it.
- **Some gold studies cannot be found by any search of these indexes.** Some came from grey
  literature, hand searching or contact with authors. Coverage-adjusted recall addresses this only
  in part.
- **Probes are proxies.** A positive probe does not show that a service used the target. A
  look-up may resolve a record that its search cannot reach.
- **Leak detection is uneven.** Undermind gives no trace.
- **The date limit is enforced by instruction only** (unless Q3 is changed).
- **Claude is not a blind investigator.** Claude reads the methods sections before writing the
  briefs, then knows the gold standards while adjudicating.
- **Training data.** Established reviews may be in the services' model training data.
- **Scope.** One field (library and information science), open access, English, 12 reviews.
  Results are descriptive.
- **The services change over time**, and the runs span several days.

## 16. Differences from the earlier protocols

- An external gold standard replaces pooled LLM judging for the primary outcome.
- Primary studies only: reviews are no longer counted as relevant.
- The brief is built from a review's criteria with wording rules, has a date limit and no target
  number.
- Three replicates per service, each Undermind run in a new workspace.
- New elements: leak flags, index probes and coverage checks.
- D2c is the primary Consensus list.

## References

- Bramer, W. M., Giustini, D., & Kramer, B. M. R. (2016). Comparing the coverage, recall, and
  precision of searches for 120 systematic reviews in Embase, MEDLINE, and Google Scholar: A
  prospective study. *Systematic Reviews*. https://doi.org/10.1186/s13643-016-0215-7 (the model
  for Arm A)
- Gusenbauer, M., & Haddaway, N. (2020). Which academic search systems are suitable for systematic
  reviews or meta-analyses? Evaluating retrieval qualities of Google Scholar, PubMed, and 26 other
  resources. *Research Synthesis Methods*. https://doi.org/10.1002/jrsm.1378 (coverage against
  retrieval)
- Hirt, J., Nordhausen, T., Fürst, T., Ewald, H., & Appenzeller-Herzog, C. (2024). Guidance on
  terminology, application, and reporting of citation searching: The TARCiS statement. *BMJ*.
  https://doi.org/10.1136/bmj-2023-078384 (citation searching as legitimate practice)
