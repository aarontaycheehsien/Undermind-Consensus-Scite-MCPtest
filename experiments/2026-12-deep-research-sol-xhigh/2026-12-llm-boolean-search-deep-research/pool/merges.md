# Merged records

Works with more than one distinct record (different DOI or title), and the rule that merged them.

- **W008** (AutoBool preprint and conference version share the same training corpus of 65,588 topics, benchmarks and results.)
  - `10.18653/v1/2026.eacl-long.68`: AutoBool: Reinforcement-Learned LLM for Effective Automatic Systematic Reviews Boolean Query Generation
  - `10.48550/arxiv.2602.00005`: AutoBool: An Reinforcement-Learning trained LLM for Effective Automated Boolean Query Generation for Systematic Reviews
- **W014** (Two preprint records of the identically titled MedRAGent study.)
  - `10.1101/2025.09.18.25335860`: MedRAGent: An Automatic Literature Retrieval and Screening System Utilizing Large Language Models with Retrieval-Augmented Generation
  - `10.2196/preprints.85051`: MedRAGent: An Automatic Literature Retrieval and Screening System Utilizing Large Language Models with Retrieval-Augmented Generation (Preprint)
- **W026** (identical normalised title)
  - `10.1101/2024.12.19.24319326`: Large language models for conducting systematic reviews: on the rise, but not yet ready for use - a scoping review
  - `10.1016/j.jclinepi.2025.111746`: Large language models for conducting systematic reviews: on the rise, but not yet ready for use—a scoping review
- **W048** (Badami, Benatallah and Báez report variants of the same 10-dataset refinement pipeline with near-verbatim results.)
  - `10.1007/978-3-031-07472-1_8`: Systematic Literature Review Search Query Refinement Pipeline: Incremental Enrichment and Adaptation
  - `10.1016/j.is.2023.102231`: Adaptive search query generation and refinement in systematic literature review

## Runs that returned more than one version of the same work

- D1: W008 at ranks [8, 34] (later ranks score 0, protocol section 7)
- D2c: W008 at ranks [5, 31] (later ranks score 0, protocol section 7)
- D2c: W014 at ranks [8, 41] (later ranks score 0, protocol section 7)
- D2c: W048 at ranks [37, 39] (later ranks score 0, protocol section 7)
