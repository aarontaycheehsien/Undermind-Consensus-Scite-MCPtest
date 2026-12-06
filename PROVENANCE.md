# Provenance

The four folders in `experiments/` were first committed on 4 and 6 December 2026 to the public
repository
[aarontaycheehsien/Information-retrieval-crashcourse](https://github.com/aarontaycheehsien/Information-retrieval-crashcourse),
on these branches:

| Folder | Source branch | Source tip |
|---|---|---|
| `2026-12-mcp-query-formulation/` | `ccr-049bc709-cmntmo` and `codex-mcp-replication` | `330641c` |
| `2026-12-mcp-query-formulation-codex/` | `codex-mcp-replication` | `cab6f76` |
| `2026-12-mcp-query-formulation-opus/` | `ccr-049bc709-cmntmo` | `9f9ec97` |
| `2026-12-mcp-query-formulation-three-way/` | `claude/magical-gates-fjz9es` | `1bab8f4` |

## How the history was moved

The history was rebuilt rather than copied. For each source commit, a new commit was made
with only the experiment folders, and with the source commit's author, author date,
committer, committer date and message. Each new message ends with an `Original-commit:`
line giving the full source hash. The two replication lines keep their shape: both start
from the original experiment's last commit and are joined by a merge commit. The files at
each line's tip are byte-identical to the source branches.

The three-way comparison was not replayed. It was added in one new commit, with two changes so
it works here: its script reads the folders from disk instead of from git, and its links point
to the folders in this repository. Its output is unchanged.

## Commit hashes cited in the READMEs

The READMEs and protocols cite source hashes (for example `e070eba` for the original
pre-registration). The source commits remain the evidence of when each step was committed.
This table maps each one to its counterpart here.

| Source commit | This repository | Subject |
|---|---|---|
| `e070eba` | `5bd2758` | Pre-register MCP query formulation experiment protocol |
| `2f20901` | `8c49f68` | Record MCP experiment runs, raw responses and deduplicated pool |
| `9dc3521` | `7465c2c` | Add provisional relevance judgements for the MCP experiment pool |
| `a770ba7` | `a00a991` | Add metrics, sensitivity analyses and README for MCP experiment |
| `df11c02` | `9498c82` | Remove institutional proxy and link resolver URLs from MCP experiment logs |
| `62ae253` | `5844923` | Draft replacement appendix for the MCP comparison post |
| `d2eb1b5` | `cdf7dfe` | Reframe appendix draft as a standalone experiment |
| `202a4ef` | `e5bf07f` | Add Codex replication instructions for the MCP experiment |
| `ca2163d` | `7b9d7f9` | Add main-text revisions aligning the post with Appendix A |
| `84e7572` | `e7d983e` | Prepare Opus replication with deep search safeguards |
| `330641c` | `db5122b` | Add deep search safeguards to Codex replication instructions |
| `c0d8d2d` | `b70106d` | Pre-register replication of MCP query formulation experiment |
| `b9dc5ea` | `4c71d09` | Record replication runs, raw responses and deduplicated pool |
| `f656da7` | `1ffa127` | Add provisional relevance judgements for the replication pool |
| `dbd7447` | `2d2e61d` | Add replication metrics and README |
| `cab6f76` | `ac0629d` | Compare replication with original MCP experiment |
| `34b74f5` | `cdcc418` | Pre-register Opus replication of MCP query formulation experiment |
| `6aa0dab` | `01b4a04` | Redact institutional LibKey links in Opus replication log extractor |
| `8057224` | `f95c022` | Record Opus replication runs, raw responses and deduplicated pool |
| `357ec9f` | `7983806` | Add provisional relevance judgements for the Opus replication pool |
| `68f8b4c` | `67c7d59` | Add Opus replication metrics and README |
| `68335d4` | `1f70df3` | Compare Opus replication with original MCP experiment |
| `9f48de2` | `0d9279f` | Update Opus replication README with post-rebase commit hashes |
| `9f9ec97` | `7adc325` | Add deep research metric comparison at every cut-off to COMPARISON.md |
