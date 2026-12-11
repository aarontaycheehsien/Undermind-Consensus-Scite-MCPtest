# Merged records

Works with more than one distinct record (different DOI or title), and the rule that merged them.

- **W007** (AutoBool: arXiv preprint and EACL 2026 paper, same authors (Wang, Scells, Koopman, Zuccon) and same study; the Consensus table itself labels the preprint as the same core study)
  - `10.18653/v1/2026.eacl-long.68`: AutoBool: Reinforcement-Learned LLM for Effective Automatic Systematic Reviews Boolean Query Generation
  - `10.48550/arxiv.2602.00005`: AutoBool: An Reinforcement-Learning trained LLM for Effective Automated Boolean Query Generation for Systematic Reviews
- **W043** (identical normalised title)
  - `10.48550/arxiv.2604.16330`: A Collection of Systematic Reviews in Computer Science
  - `title:acollectionofsystematicreviewsincomputerscience`: A Collection of Systematic Reviews in Computer Science

## Runs that returned more than one version of the same work

- D1: W007 at ranks [7, 25] (later ranks score 0, protocol section 7)
- D2: W007 at ranks [15, 16] (later ranks score 0, protocol section 7)
- D2c: W007 at ranks [15, 16] (later ranks score 0, protocol section 7)
- D2: W043 at ranks [27, 28] (later ranks score 0, protocol section 7)
- D2c: W043 at ranks [27, 28] (later ranks score 0, protocol section 7)
