# POST HOC: Consensus cited papers outside its ranked table

**Not in the protocol.** The pre-registered D2 list is the report's 30-row ranked table. The report also cites 31 papers inline; 15 of them are not in the table. This analysis appends those papers to the table in order of first citation and rescores. The primary results in RESULTS.md are unchanged.

Relevant set: the pool's grade-2 works plus one new grade-2 work found only among the cited papers, 155 in all.

| List | Positions | Distinct works | Grade-2 works | Precision (whole list) | Relative recall | Reviews found |
|---|---|---|---|---|---|---|
| D1 | 173 | 161 | 151 | 0.87 | 0.97 | 15 of 15 |
| D2 table (primary) | 30 | 30 | 30 | 1.00 | 0.19 | 3 of 15 |
| D2 table + cited-only | 45 | 43 | 42 | 0.93 | 0.27 | 6 of 15 |

## The cited-only papers

| Citation n | Work | Grade | In D1 | Title |
|---|---|---|---|---|
| 3 | W017 | 2 | yes | The Use of Generative Artificial Intelligence in Systematic Literature Reviews: A Rapid Review of the Literature |
| 4 | W053 | 2 | yes | Artificial intelligence tools for evidence synthesis in the biomedical field: A living rapid review and evidence map |
| 5 | W005 | 2 | yes | Evaluating Large Language Models for Literature Screening: A Systematic Review of Sensitivity and Workload Reduction |
| 8 | W042 | 2 | yes | Evaluating human and LLM screening workflows in a conceptually complex scoping review: Recall--workload trade-offs and run-to-run consistency |
| 9 | W007 (version of a ranked-table entry) | 2 | yes | Sensitivity, specificity and avoidable workload of using a large language models for title and abstract screening in systematic reviews and meta-analyses |
| 12 | W006 (version of a ranked-table entry) | 2 | yes | Prompting is all you need: LLMs for systematic review screening |
| 15 | W117 | 2 | yes | GPT-3.5 Turbo and GPT-4 Turbo in Title and Abstract Screening for Systematic Reviews |
| 17 | W058 | 2 | yes | Is Large Language Model-Assisted Citation Screening Feasible in a Scoping Review on Nonpharmacological Interventions for Delirium in Patients With Cancer? |
| 20 | P001 | 2 | no | Beyond Accuracy: LLM Variability in Evidence Screening for Software Engineering SLRs |
| 21 | W061 | 2 | yes | Large language models for literature screening in conceptually complex and interdisciplinary reviews |
| 24 | W065 | 2 | yes | Dual-Model LLM Ensemble via Web Chat Interfaces Reaches Near-Perfect Sensitivity for Systematic-Review Screening: A Multi-Domain Validation with Equivalence to API Access |
| 27 | W101 | 1 | yes | Do it faster with PICOS: Generative AI-Assisted systematic review screening |
| 28 | W123 | 2 | yes | A Hybrid Delphi-Inspired Expert–LLM Workflow for Efficient Evidence Screening in Systematic Reviews |
| 29 | W111 | 2 | yes | AI-Assisted Systematic Review: Humans Still Need to Review All Abstracts for Inclusion |
| 31 | W083 | 2 | yes | Validating Large Language Models for Title-Abstract Screening in Low-Prevalence Systematic Reviews: An Environmental Science Case Study |
