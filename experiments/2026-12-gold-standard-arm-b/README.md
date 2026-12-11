# Arm B: deep research agents against published reviews' included studies (draft)

**Status: protocol frozen for selection (revision 3, 2026-12-11). Selection in progress; no
search has been run.**

This arm replaces the pooled LLM judge of the four December 2026 deep research experiments
with an external reference set: the included studies of 12 published reviews in library and
information science. Each review is turned into a brief built from its own eligibility
criteria and search date. Undermind deep search and Consensus deep research (`max` effort) each
run that brief three times. A fourth Consensus run adds the date filter as a blocking test.

The main question is how much of each reference set each service recovers. Leakage of the
answer key, where a service finds the target review and follows its citations, is handled as
follows:

- the briefs are made public before the gold standards are extracted;
- the answer files are kept in a private repository until all runs finish;
- the date-filter blocking test gives Consensus an experimental check;
- everything else is reported as an audit whose detection is uncertain.

See [PROTOCOL.md](PROTOCOL.md). Section 0 lists the decisions made and those still to confirm.
Section 17 lists the changes made in response to an external review of revision 1.
