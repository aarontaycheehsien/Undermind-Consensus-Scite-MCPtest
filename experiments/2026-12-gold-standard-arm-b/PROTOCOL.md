# Protocol (draft): deep research agents against published reviews' included studies, Arm B

Status: **FROZEN FOR SELECTION** (revision 3, 2026-12-11). The investigator confirmed the
defaults Q1, Q2, Q4, Q6, Q8 and Q9 and approved the budget (Q7) on 2026-12-11. No candidate had
been screened and no search run when this revision was pushed. Revisions 1 and 2 (drafts) were
written the same day; changes from revision 1 are in section 17.
Host: Claude Code cloud session. Tools are called directly with the parameters below.

This protocol keeps the services, settings and safeguards of the four December 2026 deep research
experiments (for example `experiments/2026-12-llm-screening-deep-research/PROTOCOL.md`) but
replaces the pooled LLM judge with an external reference set: the included studies of published
reviews. Arm B is retrospective. Its main question is how much of an independently defined
reference set each service recovers. Its leak checks are an audit whose detection is uncertain.
Stronger claims about discovery without access to the completed review belong to Arm A
(prospective: reviews still in progress, scored once their included studies are final), which will
have its own protocol.

## 0. Decisions

### Decided in revision 2

The investigator asked Claude to settle these three. The reasons are given.

| ID | Decision | Choice and reason |
|---|---|---|
| Q3 | Consensus date filter | The three replicate runs stay unfiltered, for symmetry with Undermind, which has no filter. **A fourth Consensus run per review, on all 12 reviews, adds the date filter** as a blocking test (section 5). Twelve paired comparisons rather than six, because Consensus runs vary a lot from run to run. The fresh reviews act as a near-null control: their target reviews are the least likely to be indexed, so the filter should matter least there. |
| Q5 | Human adjudication | **The investigator judges every non-gold item in the top 10 of every run**, blind to service and run (about 200 to 350 items). Ranks 11 to 20 are judged by Claude, with a 50-item random sample also judged by the investigator to report agreement. Reason: precision at 10 then rests on human judgement throughout, at about half the workload of a full top-20 check. |
| Q10 | Storage of answer files | **A private GitHub repository** in the investigator's account, created at the start of gold extraction. It holds the gold standards and every raw response that contains them until all runs finish. Only their SHA-256 hashes go to the public repository before the runs. Reason: durable, versioned and reachable from cloud sessions, unlike this temporary container. The public repository is public (checked 2026-12-11). |

### Confirmed at the first freeze

Confirmed by the investigator on 2026-12-11, with the budget (Q7) approved.

| ID | Decision | Default |
|---|---|---|
| Q1 | Number of reviews and runs | 12 reviews; 3 replicate runs per service per review, plus the filtered Consensus run (84 runs) |
| Q2 | Sampling frame | OpenAlex, Library and Information Sciences subfield, open access (section 3) |
| Q4 | Checks by the investigator | Every brief against its review's criteria, before any gold list is read; then every gold list against its review |
| Q6 | Undermind workspaces | A new workspace for every run (36 workspaces in the investigator's account) |
| Q7 | Consensus budget | Approved: about 48 `max` runs from the organisation's additional usage (section 12) |
| Q8 | Conflicts | Exclude reviews the investigator wrote or knows well |
| Q9 | Full texts | Open-access reviews only; paywalled ones only if the investigator supplies the PDF |

## 1. Purpose and questions

1. What share of a published review's included studies does each service find, run with a brief
   built from that review's eligibility criteria and search date?
2. How often is exposure to the target review detected, and how is detected exposure associated
   with recall? These are associations, not effects. Searches that are more thorough may both find
   more studies and meet the review. A service may also use the review without naming it.
3. For Consensus only: how does blocking literature published after the search date, using the
   date filter, change recall? This is the one experimental test of leakage in this arm.
4. How many missed studies can each service's look-up route find? This is exploratory and depends
   on the route.
5. How much do results vary between repeated runs of the same brief?

## 2. Design overview

| Element | Choice |
|---|---|
| Unit of analysis | Target review (12), with 3 replicate runs per service, plus 1 date-filtered Consensus run |
| Services | Undermind `launch_deep_search` (default); Consensus `create_thread` (`effort="max"`) |
| Brief | Built from the review's methods section, checked for fidelity, and made public before any gold standard is extracted; identical for both services and all runs |
| Reference set | The review's included studies, credited once per study |
| Leak handling | Date limit in the brief; no identifying details in the brief; answer files kept private until all runs finish; leak flags and probes reported as an audit; a date-filter blocking test for Consensus |
| Primary outcome | Per-review mean recall at full list length, Undermind D1c against Consensus D2c, at returned positions |

### Why the leak matters here

Both services can reach a review's included studies through the review itself:

- The Consensus tool description states that its agent crawls citations forward and backward.
- Undermind's server instructions state that its tools can follow citations.

If a service finds the completed review, recall partly measures whether it can find the answer key.
The same problem, search-time contamination, has been shown for search-based LLM agents.
Blocking the source that held the answers lowered accuracy on the affected questions (Han et al.,
2025).

Not every encounter with the target is a leak:

- Citation chasing from other sources is legitimate search practice (Hirt et al., 2024).
- A protocol or registry record identifies the topic but does not list the included studies. If it
  was published before the search date, a searcher at that date could have found it.

The audit therefore separates versions that carry the answer key from versions that only
identify the topic (section 4.4).

## 3. Selection of target reviews

### 3.1 Sampling frame

OpenAlex works, open access, of type article or review, whose title contains "systematic review",
"scoping review" or "meta-analysis" (stemmed), and whose primary topic is in the subfield Library
and Information Sciences (OpenAlex subfield 3309). Two recency strata:

- **Fresh**: published from 2026-09-01 to the date of the selection freeze. These reviews are the
  most likely to be missing from the services' indexes and from model training data.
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

### 3.4 Fallback and incomplete sampling

If a fresh cell is unfilled once the stratum is exhausted:

1. Extend the fresh window back to 2026-07-01. The new records are shuffled with the same seed
   and appended after the original order.
2. If the cell is still unfilled, fill it from the other size cell in the fresh stratum.
3. If the fresh stratum still holds fewer than 6 reviews, fill the total up to 12 with further
   established reviews in their shuffled order, keeping the size cells as balanced as possible.
4. If fewer than 3 fresh reviews qualify, results for the fresh stratum are reported
   descriptively only, with no comparison between strata.

Every fallback is logged.

## 4. Per-review preparation

The order is fixed so that knowing the gold standard cannot shape the brief.

1. Read the review's title, abstract and methods section only. Extract the objective, the
   eligibility criteria, any date limits and the last search date into
   `reviews/Rxx/criteria.md`.
2. Write the brief (section 4.1) and run `tools/brief_check.py` (section 4.2).
3. The investigator checks every brief for fidelity to the review's criteria (Q4), before reading
   any gold list. Edits are confined to fidelity.
4. **Commit and push the criteria and briefs for all 12 reviews to the public repository.**
5. Only then read the included studies and build the gold standards (section 4.3), in the private
   repository (Q10), and the target sets (section 4.4).

Disclosure: Claude writes the briefs and later runs the searches and knows the gold standards, so
blinding is partial. The push dates show that every brief predates its gold standard.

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

- **W1.** Written from the review's objective and eligibility criteria only, keeping their exact
  meaning.
- **W2.** Keep the review's own technical terms. Do not reproduce the review's title or any full
  sentence of its abstract. `tools/brief_check.py` lists every run of six or more consecutive
  words shared with the title or abstract, for the fidelity check (step 3) to decide on. Rewording
  cannot stop semantic retrieval of the review, so no rule forces unnatural synonyms.
- **W3.** No author names, journal, publication year, DOI, registration number, list of
  databases, or number of included studies. The earlier briefs' "Aim for at least 20" line is
  dropped because any number would leak the size of the gold standard.
- **W4.** No statement that the criteria come from a published review.
- **W5.** The same text for both services and all runs, including the filtered run.

### 4.3 Gold standard

- G is the review's included studies, from its included-studies table, appendix or marked
  reference list. Studies listed as ongoing or awaiting classification are excluded.
- Each report is resolved with OpenAlex `resolve_references` (at most 25 references per call).
  Unresolved reports are kept with their full reference and matched by title.
- **Study linkage.** Where the review links several reports to one study, the study is the unit,
  labelled `linkage: review`. Otherwise each report is treated as one study, labelled
  `linkage: assumed`. Counts at study level are approximate wherever linkage is assumed, and
  results give the share of studies with each label.
- If the review lists studies it excluded at full text, these are recorded in
  `review_excluded.json` and used in section 9.
- `gold.json`, `review_excluded.json` and the raw responses of the resolution calls are committed
  only to the private repository until all runs finish (Q10). Their SHA-256 hashes are pushed to
  `gold/HASHES.txt` in the public repository at the second freeze. After the last run the files
  are copied to the public repository and the hashes verified.
- The investigator checks every gold list against the review (Q4).

### 4.4 Target set

Every known version of the target review is found with OpenAlex searches by title and by first
author, and recorded in `reviews/Rxx/target_versions.json`. Each version goes in one of two parts:

- **TA, answer-key versions**: any version that lists the included studies. This covers the
  published review, its preprint or accepted manuscript, a thesis, report or conference paper with
  results, and corrections that list studies.
- **TP, topic-only versions**: protocol, registry record, and a conference abstract without a study
  list.

The set is extended, with a log entry, if a new version surfaces during scoring. `TA` and `TP` hold
no included studies and are public.

## 5. Runs

Run IDs:

- `Rxx-U1` to `Rxx-U3`: Undermind.
- `Rxx-C1` to `Rxx-C3`: Consensus, unfiltered.
- `Rxx-C4F`: Consensus with the date filter.

| List | Service | Content | Role |
|---|---|---|---|
| D1 | Undermind | Full ranked output, every score | Secondary |
| D1c | Undermind | D1, then papers named only in Undermind's written report, in order of first mention | Primary |
| D1t | Undermind | D1 items with r of at least 1 | Secondary |
| D2 | Consensus | First table with a Rank column | Secondary |
| D2c | Consensus | D2, then cited-only papers in order of first citation | Primary |

The primary lists credit every study a service names, for both services alike. Recall against a
fixed reference set should not depend on where in its output a service names a study.

### Safeguards

Safeguards U1 to U7 and C1 to C6 of the earlier protocols apply, with these changes:

- **U1 changed.** A new, empty workspace for each run (Q6), named `ArmB Rxx Uk`.
- **U3 changed.** No `search_papers`, look-up or upload in any run workspace, ever. Probes and
  look-up checks use a separate workspace (sections 6 and 7).
- **U8 new.** After the D1 read, the deep search's written report is read once, by the route that
  `get_orientation` names. If no report is available, D1c equals D1, and this is logged.
- **C1 changed.** C1 to C3 have no `filters`. C4F has `filters={"year_max": <year>, "month_max":
  <month>}` set to the date limit, and nothing else. A review whose earliest TA version was
  published in or before the limit's month cannot be blocked by the filter, and is excluded from
  the blocking test. Which reviews this applies to is recorded before any run.
- **C2 unchanged.** No silent downgrade from `max`.

### Order and concurrency

- Reviews run in random order (seed 20261213).
- For each review, launch the four Consensus threads in random order (seed 20261217), then the
  three Undermind searches, concurrently. If a service refuses concurrent runs, run them in
  sequence and log it.
- All seven runs for a review take place on the same UTC day.
- Consensus `get_usage` is called before the first run of each review and logged.

## 6. Leak audit

The audit records what was detected. A failure to detect is not evidence of absence.

### Probes

Probes run straight after the last run of each review, so they cannot affect a run.

- **P1, Undermind.** In the probe workspace, `lookup_references_by_metadata` with the title and
  DOI of every TA and TP version.
- **P2, Consensus.** `search(query=<exact title>, page_size=10)` for every TA and TP version.
- **P3, OpenAlex.** `get_work` for every version, to record indexing and dates.

A positive probe means that the record was reachable through that route at probe time. A negative
probe means only that this probe did not find it. Ranking, variant titles, metadata errors, and the
gap between a look-up route and a deep search route can all explain a negative probe.

### Flags

- **L1, answer-key output.** A TA version appears anywhere in a run's output: D1 at any score, the
  Undermind report, the Consensus table, cited papers or report text.
- **L1p, topic-only output.** The same for a TP version. Recorded separately; not counted as an
  answer-key leak.
- **L2, answer-key trace (Consensus only).** The agent trace shows a search result, citation crawl
  or look-up involving a TA version. Undermind returns no comparable trace. If its report describes
  search steps, they are checked the same way.
- **L3, reachable in index.** P1 or P2 is positive for a TA version.
- **L4, exploratory.** Later evidence syntheses on the same topic, published after the date limit,
  appear in an output.

Each run's audit status is one of:

- **answer-key exposure detected**: L1 or L2;
- **reachable, no exposure detected**: L3 only;
- **no exposure detected**: none of these.

None of these statuses establishes that a service did not use the review.

## 7. Look-up checks on missed studies (exploratory)

These run after all runs of all reviews, in the probe workspace. For each gold study that all
three replicate runs of a service missed:

- Undermind: `lookup_references_by_metadata`.
- Consensus: `search(query=<title>, page_size=10)`.

At most 60 misses are checked per review per service. If there are more, a random sample of 60 is
drawn (seed 20261214) and the result extrapolated.

Outcomes:

- **found by look-up**: the record was reachable through this route at check time, though not
  necessarily at run time;
- **availability unresolved**: the look-up did not find it.

A failed look-up is never described as absence from the index.

## 8. Scoring

### Parsing

Each run's output is parsed into ranked records (title, DOI, year), using the earlier
`parse_runs.py` logic, including Unicode-aware title normalisation.

### Primary scoring at returned positions

Nothing is removed and ranks are not recomputed. Each record keeps its returned position, and
these records receive zero gain where they stand:

- TA and TP versions;
- items dated after the date limit (except in the rule below);
- reviews and other ineligible publication types;
- repeat reports.

Dates come from the service's year and, for items in the limit's year, from OpenAlex
`publication_date` (earliest version).

**Study-level credit.** Each gold study receives credit only at the first position where any of
its reports appears. Further reports of the same study receive zero gain in study-level metrics.

**Late reports of gold studies.** A report dated after the limit that belongs to a gold study
earns study-level credit, flagged as a late report, because the aim is to identify the study. It
still counts as date non-compliance. Sensitivity analysis K3 removes this credit.

### Secondary scoring after filtering (K1)

TA and TP versions and items dated after the limit (other than late reports of gold studies) are
removed and ranks are recomputed. This version is reported only alongside the primary.

### Matching to the gold standard

Matching uses DOI, then normalised title, then manual version merges (preprint and journal,
conference and journal, thesis and article, translations). Merges are listed with reasons in
`reviews/Rxx/matches.md`, and OpenAlex is used for doubtful cases.

## 9. Adjudication of non-gold items (secondary)

- Non-gold items are judged at title and abstract level against the review's criteria, as E
  (eligible), N (not eligible) or U (unclear). Items matching `review_excluded.json` are N, with
  the reason "excluded by the review at full text".
- **Human, ranks 1 to 10 (Q5).** The investigator judges every non-gold item that appears in the
  top 10 of any run of a review, from a shuffled file without service or run labels (seed
  20261215).
- **Claude, all ranks.** Claude judges every non-gold item from the same kind of file. Blinding is
  partial.
- **Agreement.** The investigator also judges a random sample of 50 items from ranks 11 to 20
  (seed 20261218). Agreement with Claude (Cohen's kappa) is reported on the top-10 items and on
  this sample. Agreement describes the LLM judgements; it does not turn them into human ones.
- Adjudicated precision at 10 uses human judgements only. Precision at 20 and deeper is labelled
  as mixed human and LLM adjudication.
- Gold-based results are primary. Adjudication only qualifies precision.

## 10. Metrics

All metrics use returned positions (section 8) unless labelled K1.

### Per run

- **Recall@k**: gold studies credited in the top k, divided by |G|, at k = 10, 20, 50, 100, full
  length and k_m. k_m, the matched depth for a review, is the smaller of the two services' median
  list lengths across that review's replicate runs.
- **Gold precision@k**: credited gold studies in the top k, divided by k. Positions beyond the end
  of the list count as non-relevant, as in the earlier protocols. This is a lower bound.
- **Adjudicated precision@k**: credited gold studies plus E items, divided by k. Sensitivity
  analysis K2 also counts U items.
- **nDCG@k**: gain 1 at each gold study's credited position, 0 elsewhere. The ideal ranking places
  min(k, |G|) gold studies first.
- **Recall excluding unresolved studies** (exploratory): found divided by (|G| minus the studies
  whose availability stayed unresolved). A weaker look-up route would raise it, so it is never
  primary.
- List length, date non-compliance, and time from launch to completion.

### Per review and service

- Mean, minimum and maximum of each metric across the three replicate runs.
- Recall of the union of the three replicate runs.
- Mean pairwise Jaccard similarity between replicate runs.

## 11. Analyses

- **A1, primary.** Per-review mean recall at full length, D1c against D2c, reported:
  - in a per-review table;
  - as the median of per-review differences (Undermind minus Consensus), with a bootstrap 95%
    interval across reviews (10,000 resamples, seed 20261216);
  - by recency and size stratum.

  A service is described as finding more of the reference set only if its mean recall is higher
  in at least 9 of the 12 reviews and the interval excludes zero. Otherwise the result is
  described as no clear difference. A Wilcoxon signed-rank test is exploratory only.
- **A2.** Matched-depth recall@k_m, and gold precision, adjudicated precision and nDCG at 10 and
  20.
- **A3.** The secondary lists D1, D1t and D2; scoring K1; sensitivity analyses K2 and K3.
- **A4, exploratory.** Look-up checks: the share of misses found by look-up and the share
  unresolved, and recall excluding unresolved studies.
- **A5, leak audit (associations).**
  - (a) Rates of L1, L1p, L2 and L3 by service and stratum.
  - (b) Recall of runs with and without detected answer-key exposure, within the same review and
    service.
  - (c) Comparisons between services use only L1 and L3, which are measured the same way for
    both. L2 can be seen only for Consensus, so it is reported descriptively. Excluding runs on L2
    would penalise the more transparent service.
- **A6, blocking test (Consensus only).** For each eligible review, recall of C4F minus the mean
  recall of C1 to C3. Reported per review and as a median with a bootstrap 95% interval (seed
  20261219), by recency stratum, with the share of C4F traces that still show TA versions.
  - Interpretation: the filter blocks searches for the completed review and for later
    literature. It is not known whether it also limits citation crawling; the traces show this.
  - Confound: the filter also replaces the agent's own filter choices. The estimate is therefore
    the effect of the date filter, of which blocking the target is one part.
  - The comparison sets one filtered run against three unfiltered ones, so run-to-run variation is
    unmeasured in the filtered condition.
- **A7.** Variation between replicate runs.
- **A8.** Brief compliance: the share of reviews, out-of-window items and late reports in each
  output.

The primary analysis uses all replicate runs. The audit strata are pre-specified secondary
analyses, not exclusions, because excluding runs would select on behaviour linked to the outcome.

## 12. Budget and time

- **Consensus.** In the first December experiment, one `max` run took the included allowance from
  0% to 98% (`get_usage`). Every later run drew on the organisation's additional usage. This arm
  needs:
  - 48 `max` runs (36 replicate runs and 12 filtered runs);
  - about 25 to 40 probe searches;
  - at most 720 look-up searches.

  Q7 must be approved before freezing.
- **Undermind.** 36 deep searches. Plan limits are checked with `get_orientation` at the start and
  logged.
- **Investigator.** 12 brief checks, 12 gold-list checks, about 200 to 350 top-10 items, and the
  50-item sample.
- **Time.** Earlier runs took about 5 minutes for Undermind and 14 to 25 minutes for Consensus.
  With concurrent runs, a review takes about 30 to 45 minutes. All 12 reviews need two to three
  working sessions.
- **Fallback.** Cuts are decided before the first run, never after seeing results, in this order:
  1. Run the blocking test on the 6 established reviews only.
  2. Reduce to 2 replicate runs per service.

## 13. Records and tools

### Folder layout

| Path | Public before runs | Contents |
|---|---|---|
| `selection/` | Yes | Frame queries and responses, shuffled orders, `screening.csv`, fallback log |
| `reviews/Rxx/` | Yes | `criteria.md`, `brief.txt`, `target_versions.json`, `runs/`, `raw/` for runs and probes |
| private repository | No | `gold.json`, `review_excluded.json`, raw responses of gold-resolution calls |
| `gold/HASHES.txt` | Yes | SHA-256 of every private file |
| `reviews/Rxx/matches.md`, `lookups/`, `adjudication/`, `analysis/` | After runs | Matches, look-up checks, judgements and agreement, metrics and RESULTS.md |
| `LOG.md` | Yes, without gold-resolution calls | Every MCP call, in order, generated by the earlier `extract_mcp_log.py` with the same redactions. Gold-resolution calls are logged in the private repository and merged after the runs. |

### Tools

`tools/brief_check.py`, `tools/build_gold.py` and `tools/score_gold.py` are written, tested on a
synthetic example, and committed before the first run. Metrics are computed only by these scripts.

## 14. Freezes and deviations

1. **Draft.** Revisions 1 and 2.
2. **Frozen for selection.** The investigator confirms Q1, Q2, Q4 and Q6 to Q9. The protocol is
   updated and pushed before any candidate is screened.
3. **Briefs public.** The selection log, criteria and fidelity-checked briefs are pushed before
   any gold list is read.
4. **Frozen before any search.** Gold standards are committed privately. Hashes, target sets,
   reviews the filter cannot block, and the scoring scripts are pushed publicly.
5. **Answer files released.** After the last run, the private files are copied to the public
   repository and the hashes verified.
6. **Deviations.** Any later change is a dated entry in `DEVIATIONS.md`, giving the reason and
   whether it was made before or after seeing any run.

## 15. Limitations stated in advance

- **The reference set is incomplete.** A review's included set reflects its own sources,
  languages and screening errors. Recall here means recall of that set. Gold precision understates
  precision, so adjudication qualifies it.
- **Some gold studies may not be findable** in these services at all: some came from grey
  literature, hand searching or contact with authors. Look-up checks cannot settle availability.
- **The leak audit can miss exposure.** Negative probes and an absence of flags do not show that a
  service did not use the review. Undermind gives no trace.
- **The leak associations are not effects.** Only the Consensus blocking test is experimental. It
  is confounded with the filter's other effects and may not cover citation crawling.
- **The date limit binds Undermind by instruction only.**
- **Claude is not a blind investigator.** Claude reads the methods sections before writing the
  briefs, and knows the gold standards while judging beyond rank 10.
- **Training data.** Established reviews may be in the services' model training data.
- **Scope.** One field (library and information science), open access, English, 12 reviews.
  Results are descriptive.
- **The services change over time**, and the runs span several days.

## 16. Differences from the earlier protocols

- An external reference set replaces pooled LLM judging for the primary outcome.
- Primary studies only: reviews are no longer counted as relevant.
- The brief is built from a review's criteria, checked for fidelity, has a date limit and no
  target number.
- Three replicate runs per service, each Undermind run in a new workspace, and a date-filtered
  Consensus run.
- Answer files are kept private until all runs finish.
- New elements: a leak audit, look-up checks on missed studies, and study-level credit.
- Lists that credit every study a service names (D1c and D2c) are primary.

## 17. Changes in revision 2

Revision 2 responds to an external review of revision 1, pasted by the investigator.

| Change | Sections |
|---|---|
| Negative probes and failed look-ups no longer read as absence. Statuses renamed ("no exposure detected", "availability unresolved"). Coverage-adjusted recall replaced by an exploratory measure that is never primary. | 6, 7, 10 |
| Question 2 reworded as an association. Answer-key versions (TA) separated from topic-only versions (TP). A date-filter blocking test added for Consensus. | 1, 4.4, 5, 11 |
| Primary metrics keep returned positions. Filtering with reranking becomes secondary analysis K1. | 8, 10 |
| Study-level credit given once, at the first report. Linkage labelled as from the review or assumed. | 4.3, 8 |
| The three-word overlap rule dropped. Technical terms kept. Investigator fidelity check added. | 4, 4.2 |
| The "chase-resistant" subset analysis dropped. | 11 |
| Answer files kept in a private repository until all runs finish; hashes public. | 0, 4.3, 13, 14 |
| Every top-10 non-gold item judged by a person. Agreement reported as agreement only. | 0, 9 |
| Undermind report-only papers collected (D1c). | 5 |
| Rule for late reports of gold studies. | 8 |
| Rule for too few fresh reviews. | 3.4 |

## References

- Bramer, W. M., Giustini, D., & Kramer, B. M. R. (2016). Comparing the coverage, recall, and
  precision of searches for 120 systematic reviews in Embase, MEDLINE, and Google Scholar: A
  prospective study. *Systematic Reviews*. https://doi.org/10.1186/s13643-016-0215-7 (the model
  for Arm A)
- Gusenbauer, M., & Haddaway, N. (2020). Which academic search systems are suitable for systematic
  reviews or meta-analyses? Evaluating retrieval qualities of Google Scholar, PubMed, and 26 other
  resources. *Research Synthesis Methods*. https://doi.org/10.1002/jrsm.1378 (coverage and
  retrieval)
- Han, Z., Mankikar, M., Michael, J., & Wang, Z. (2025). *Search-time data contamination*
  [Preprint]. arXiv. https://doi.org/10.48550/arXiv.2508.13180 (contamination of search-based
  agent evaluations; source blocking)
- Hirt, J., Nordhausen, T., Fürst, T., Ewald, H., & Appenzeller-Herzog, C. (2024). Guidance on
  terminology, application, and reporting of citation searching: The TARCiS statement. *BMJ*.
  https://doi.org/10.1136/bmj-2023-078384 (citation searching as legitimate practice)
