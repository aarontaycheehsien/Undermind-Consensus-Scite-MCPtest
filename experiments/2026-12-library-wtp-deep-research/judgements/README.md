# Relevance judgements

`judgements.csv` holds one grade per pooled work (43 works): **28 at grade 2** (meet the
inclusion criterion), **15 at grade 1**, **0 at grade 0**. Grades follow protocol section 8 and
rules S1 to S11, fixed before the searches. They were committed before any metric was computed.

## Who judged, and how

- Judge: Claude (configured model `claude-opus-5-5`), in the session that ran the searches, from
  `pool/blind_pool.csv` (no run labels, shuffled with seed 20261212). **Blinding is partial:** the
  judge had seen both result lists and both services' reports.
- Evidence: 26 works on an abstract returned by Undermind; 14 on supplementary evidence
  (`pool/supplementary_evidence.json`): 9 Scite abstracts, 1 article opening returned by Scite in
  place of an abstract (W027), 2 OpenAlex abstracts, and 2 sets of abstract passages
  quoted in the Consensus report (W029, W032). **3 works were judged without an abstract**:
  W028 and W031 on title alone, and W033 on a description Consensus wrote in place of a title.
- Six works were judged on evidence that is not in English: four Persian abstracts (W003, W006,
  W010, W014) and two Portuguese texts (W021, W029). The judge read them directly.
- No grade has been checked by a person. **These are provisional LLM judgements.** Change the
  `grade` column and run `python3 -I tools/compute_metrics.py` to recompute.

## Rules added while judging

None. Four applications of the fixed rules are worth stating:

- **Graduate-school library framed as "special"** (W015, KDI School Library): treated as an
  academic library under S4, because the KDI School is a degree-granting graduate school.
- **Revealed payment** (W042): continued registration after a library fee was introduced counts as
  revealed willingness to pay under S2.
- **Conjoint studies without evidence of a price attribute** (W027, W031): grade 1, because a
  conjoint design measures willingness to pay only if price is an attribute (S2, S9).
- **A record with no verifiable title** (W033): Consensus listed "Lee (2013), Korean college
  library information-commons study" with no title or DOI. It was judged under S9 as a title that
  states neither the method nor willingness to pay, and its existence could not be checked.

## Overlapping publications

Several grade-2 works report the same data, and both services listed them separately:

- **Iran, one survey of 854 users** (Seifouri, Babalhavaeji, Nooshinfard and Matlabi): W006, W008,
  W010 and W014.
- **Portugal, the b-on survey** (Melo and Pires): W004, W007, W021, W029 and W030 (after merging a
  conference version into W004 and an English–Portuguese pair into W021).
- **Korea, valuation of university library services** (Ko, Pyo, Shim and colleagues): W005, W009
  and W012.

The protocol merges only versions of one study, so these count as separate works. The number of
independent samples among the 28 grade-2 works is therefore much smaller than 28.

## Borderline grades a reader may wish to change

| Work | Grade | Why it is borderline |
|---|---|---|
| W015 | 2 | The paper calls the library "special"; it belongs to a graduate school |
| W042 | 2 | Effect of an introduced fee on registration, not an elicited willingness to pay |
| W017 | 2 | The provider of the full-text service is not stated |
| W019, W032 | 2 | Willingness to pay is an incidental finding (satisfaction-survey comments; one sentence in a perceptions study) |
| W022, W024, W020 | 2 | Very short abstracts |
| W034 | 1 | The only systematic review in the pool; on perceived value of academic libraries, not specifically willingness to pay |
| W027, W031 | 1 | Conjoint studies of academic library services; a price attribute may be present in the full text |
| W025 | 1 | Users of a research institution's document delivery service; may be an academic or research library |
| W033 | 1 | Unverifiable record |

## Counts

| Grade | Works |
|---|---|
| 2 | 28 |
| 1 | 15 |
| 0 | 0 |

Rule tags on grade-2 works: S3 (direct willingness-to-pay questions only) 4, S1 (combined
library types) 1, S6 (thesis) 1. No review is at grade 2, so the review counts in the results are
zero by construction.
