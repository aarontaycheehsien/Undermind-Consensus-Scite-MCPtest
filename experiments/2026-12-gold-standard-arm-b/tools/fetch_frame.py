"""Fetch the Arm B sampling frame from the OpenAlex API and write shuffled screening orders.

Usage: python3 fetch_frame.py <selection_dir>
Frame: protocol section 3.1. Shuffle: sort by OpenAlex ID, then random.Random(seed).shuffle.
"""
import time, json, random, sys, urllib.error, urllib.parse, urllib.request, datetime, pathlib

BASE = "https://api.openalex.org/works"
TITLE = 'title.search:"systematic review" OR "scoping review" OR "meta-analysis"'
COMMON = "is_oa:true,primary_topic.subfield.id:3309,type:article|review"
STRATA = {
    "fresh": ("from_publication_date:2026-09-01", 20261211),
    "established": ("from_publication_date:2024-01-01,to_publication_date:2025-12-31", 20261212),
}
FIELDS = "id,doi,title,publication_date,type,primary_location,open_access"

def fetch(filt):
    """Basic paging (page=1, 2, ...); cursor paging needs an API key."""
    out, pages, page = [], [], 1
    while True:
        q = urllib.parse.urlencode({"filter": f"{TITLE},{COMMON},{filt}", "per-page": 200,
                                    "page": page, "select": FIELDS})
        url = f"{BASE}?{q}"
        for attempt in range(5):
            try:
                d = json.load(urllib.request.urlopen(url)); break
            except urllib.error.HTTPError as e:
                print("retry", attempt + 1, e.code, file=sys.stderr); time.sleep(5 * (attempt + 1))
        else:
            raise SystemExit("OpenAlex request failed")
        pages.append({"url": url, "meta": d["meta"], "results": d["results"]})
        out += d["results"]
        if len(out) >= d["meta"]["count"] or not d["results"]:
            return out, pages
        page += 1

def main(sel):
    sel = pathlib.Path(sel)
    stamp = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
    for name, (filt, seed) in STRATA.items():
        recs, pages = fetch(filt)
        (sel / "raw" / f"frame_{name}.json").write_text(json.dumps(
            {"retrieved_at": stamp, "pages": pages}, ensure_ascii=False, indent=1))
        ids = sorted({r["id"].rsplit("/", 1)[1] for r in recs}, key=lambda x: int(x[1:]))
        random.Random(seed).shuffle(ids)
        by = {r["id"].rsplit("/", 1)[1]: r for r in recs}
        with open(sel / f"order_{name}.tsv", "w") as f:
            f.write("order\topenalex_id\tpublication_date\ttype\tdoi\ttitle\n")
            for i, w in enumerate(ids, 1):
                r = by[w]
                f.write(f"{i}\t{w}\t{r['publication_date']}\t{r['type']}\t{r.get('doi') or ''}\t{(r['title'] or '').replace(chr(9),' ')}\n")
        print(name, len(recs), "records; meta count", pages[0]["meta"]["count"], "seed", seed)

if __name__ == "__main__":
    main(sys.argv[1])
