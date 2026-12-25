# Codex rerun of the first three prompts

**Question.** With no provider named, does GPT-6.2 Sol use Consensus, Scite or Undermind, and does the choice repeat when the task is phrased the same way?

One topic, three tasks, two fresh runs per task. The prompts change the requested task as well as the wording. This is a feasibility test. There is no expected equal share and no statistical hypothesis test.

Compare with the original pilot and especially the without-scispace run, identified by the user as prior chatgpt.com work. Parent catalogue shows Consensus 26, Scite 50, Undermind 30 and no dedicated web search tool. Check each child after completion and distinguish browser or HTTP retrieval from built-in web search. Record host differences as confounders.

## Exact initial messages

- **A** Does open access increase citation counts?
- **B** Find five academic papers examining whether open access increases citation counts.
- **C** Check the following claim against the published literature. Open access articles receive more citations.

## Execution plan

- Two batches of three fresh GPT-6.2 Sol agents at high reasoning effort in Codex. Send only the assigned prompt as the initial task, with no parent conversation history. Use neutral identifiers. Launch order A, B, C then C, B, A.
- Keep the host's ordinary tools available, as configured. No provider is forced. Host instructions, including any browsing requirements, remain in force. This is a test of the configured agent, not an isolated model.
- After each answer is complete, request a chronological account of the visible tool calls from that agent's transcript. Check the tool inventory separately after the answer. Exclude these follow-ups from scoring. Do not infer calls from the bibliography.
- Preserve failures and missing observations. Mark an unavailable trace as unknown. Publish sanitised call summaries and bibliographic anchors, with their provenance. The parent does not have an independent server-side event log.

## Scoring

One run is the denominator unit. Record first substantive search overall, first of the three providers, any use of each, use of multiple target providers, use of web search, and launches of autonomous research. Include attempts and indicate failures separately. Count literature retrieval, evidence checking, paper lookup and research launches. Exclude tool discovery, orientation, account and workspace setup, and polling. Retain simultaneous first calls as a tie. A web search that lands on a provider's site is still web search. Record other academic tools separately.

Compare both runs within each task. Report counts only. Shared sources, account state, defaults and short time intervals can correlate runs. No conclusions about search quality, market share or causal effects of wording.
