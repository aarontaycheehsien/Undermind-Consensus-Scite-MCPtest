# Fresh LLM screening experiment

This rerun uses the verbatim frozen brief from commit a703bc18f29d3ab5469f93b2a07c91b606c7ae8b. The installed connector's displayed create-thread schema exposed a legacy mode field. The Consensus backend accepted the documented max effort parameter and explicitly confirmed max in the creation and completed-interaction responses. Undermind used the default configuration in a fresh workspace that returned no existing searches.

The first Undermind completion poll returned at 05:08:24.705 UTC. The first complete page request began 28.0 seconds later. The status checker initially missed the comma before the finish date, and one scheduled Consensus status poll intervened. The date handling was then fixed. The four initial pages were retained in native order. No subsequent ranking reads contributed to scoring.

Consensus reached idle 20 minutes and 12 seconds after its launch call returned. The idle poll and a distinct subsequent final read returned identical report text. A further read requested the trace. The installed connector provided status in structured content and the complete report in a text payload. The saved first idle record restores JSON delimiters adjacent to redacted resolver URLs. The final report and trace were captured by the two scheduled final reads.

The distinct same-thread screening follow-up was performed after primary retrieval and permitted evidence look-ups. The new funnel and table justified changing 796 eligible to 987 and 30 table rows to 40 in the previous wording. The request for all 100 reported included papers and the no-new-search instruction were preserved. This supplementary interaction is documented separately from the primary score.
