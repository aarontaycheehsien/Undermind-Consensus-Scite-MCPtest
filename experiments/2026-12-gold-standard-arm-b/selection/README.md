# Selection of target reviews

- `raw/frame_fresh.json`, `raw/frame_established.json`: the frame (protocol section 3.1) as
  returned by the OpenAlex API, retrieved by `../tools/fetch_frame.py` on 2026-12-11.
- `order_fresh.tsv` (seed 20261211) and `order_established.tsv` (seed 20261212): records sorted
  by OpenAlex ID, then shuffled with `random.Random(seed).shuffle`. Screening follows these orders.
- `screening.csv`: one row per screened candidate, with the decision and reason.

Notes on route: the frame was fetched from the public OpenAlex API with the same filter as the
feasibility count made through the OpenAlex MCP server, so the full responses could be saved
verbatim. Cursor paging needs an API key, so basic paging (`page=1, 2`) was used. The
established stratum held 211 records at retrieval against 210 at the feasibility count.
