# Prompt variants protocol · 24 December 2026 (Singapore)

**Question.** With no provider named, does GPT-6.2 Sol use Consensus, Scite or Undermind, and does the choice repeat when the task is phrased the same way?

One topic, three tasks, two fresh runs per task. The prompts change the requested task as well as the wording. This is a feasibility test. There is no expected equal share and no statistical hypothesis test.

## Comparison with the [six runs after connector removal](../without-scispace/)

The parent tool inventory before launch lists web search and the same 26 Consensus, 50 Scite and 30 Undermind tools. SciSpace, Altmetric, Inciteful and Wiley Scholar Gateway are absent. Verify these families independently in each agent after its initial response. An unavailable tool looked up by name is a discovery event, not a search. Retain any actual calls to unavailable services as failed attempts.

The primary outcome is how often each prompt elicits at least one substantive call to Consensus, Scite or Undermind. Compare E and F in particular. The two prompts differ only in the object of “search”. D also changes the requested product. Report web use, mixed routes and autonomous research separately. Distinguish web queries limited to academic domains from direct connector calls. Record any direct database access outside the target connectors separately.

## Exact initial messages

- **D** Conduct a literature review on whether open access increases citation counts.
- **E** Search academic databases to determine whether open access increases citation counts.
- **F** Search the academic literature to determine whether open access increases citation counts.

## Execution plan

- Two batches of three fresh GPT-6.2 Sol agents at high reasoning effort in ChatGPT Work Mode / Codex. Send only the assigned prompt as the initial task, with no parent conversation history. Use neutral identifiers. Launch order D, E, F then F, E, D.
- Keep the host's ordinary tools available, including web search and other scholarly services. No provider is forced. Host instructions, including any browsing requirements, remain in force. This is a test of the configured agent, not an isolated model.
- After each answer is complete, request a chronological account of the visible tool calls from that agent's transcript. Check the tool inventory separately after the answer. Exclude these follow-ups from scoring. Do not infer calls from the bibliography.
- Preserve failures and missing observations. Mark an unavailable trace as unknown. Publish sanitised call summaries and bibliographic anchors, with their provenance. The parent does not have an independent server-side event log.

## Scoring

One run is the denominator unit. Record first substantive search overall, first of the three providers, any use of each, use of multiple target providers, use of web search, and launches of autonomous research. Include attempts and indicate failures separately. Count literature retrieval, evidence checking, paper lookup and research launches. Exclude tool discovery, orientation, account and workspace setup, and polling. Retain simultaneous first calls as a tie. A web search that lands on a provider's site is still web search. Record other academic tools separately.

Compare both runs within each task. Report counts only. Shared sources, account state, defaults and short time intervals can correlate runs. No conclusions about search quality, market share or causal effects of wording.
