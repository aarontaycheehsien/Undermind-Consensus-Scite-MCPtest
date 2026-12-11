# Arm B: deep research agents against published reviews' included studies (draft)

**Status: protocol draft only. No candidate has been screened and no search has been run.**

This arm replaces the pooled LLM judge of the four December 2026 deep research experiments
with an external gold standard: the included studies of 12 published reviews in library and
information science. Each review is turned into a brief built from its own eligibility
criteria and search date. Undermind deep search and Consensus deep research (`max` effort) each
run that brief three times.

The design controls leakage of the answer key: a service that finds the target review, or a
version of it, can recover its included studies through citations. The controls are:

- briefs written before the gold standard is extracted, with wording rules;
- date limits in the brief;
- removal of the target review and its versions before scoring;
- leak flags and index probes;
- leak-stratified analyses.

See [PROTOCOL.md](PROTOCOL.md). Section 0 lists the decisions the investigator must confirm
before the protocol is frozen.
