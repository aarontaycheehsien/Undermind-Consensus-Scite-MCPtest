# Fresh Boolean-search experiment

The study used the frozen brief from commit a703bc18f29d3ab5469f93b2a07c91b606c7ae8b. Both the creation and the completed Consensus interaction confirmed max effort. The launch order was Consensus followed by Undermind in a fresh workspace that listed no existing searches.

One extra read-only orientation call was made before workspace creation when the retry detector matched a rate-limit example within the orientation response. The detector was corrected before the later experiments. The first page request started 0.54 seconds after the Undermind completed status returned.

Consensus became idle 12 minutes and 9 seconds after its creation response. One further final report read and one trace read followed. The idle and final report texts were identical.

Evidence retrieval followed the frozen source order. The OpenAlex connector was not exposed in this host, so individual Works were fetched by exact DOI from the same OpenAlex API through the browser. The records log the fields used, including abstracts reconstructed from the inverted index. The initial web-tool attempts could not access those API URLs and are retained in the raw log. No OpenAlex discovery searches were performed.
