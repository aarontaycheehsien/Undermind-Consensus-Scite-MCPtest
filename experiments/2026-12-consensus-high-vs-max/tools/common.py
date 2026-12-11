"""Shared definitions: topics, paths, normalisation and the Consensus report parser (protocol C5).
The table parser is the one used by the later max-effort experiments (OpenAlex-for-SR parse_runs.py),
so the high and max lists are read by the same rule."""
import json
import re
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
EXP = HERE.parent
RAW = HERE / "raw"
RUNS = HERE / "runs"
POOL = HERE / "pool"

# topic code -> (label, original folder, brief prefix used to recognise the new high-effort thread)
TOPICS = {
    "SCR": ("LLM title and abstract screening", "2026-12-llm-screening-deep-research",
            "How well do large language models (LLMs) work as title and abstract screeners"),
    "BOOL": ("LLM-generated Boolean search strategies", "2026-12-llm-boolean-search-deep-research",
             "How well do large language models (LLMs) work to generate Boolean search"),
    "WTP": ("Willingness to pay for academic library services", "2026-12-library-wtp-deep-research",
            "How willing are users to pay for academic library services?"),
    "OA": ("OpenAlex alone for systematic reviews", "2026-12-openalex-sr-deep-research",
           "Can OpenAlex be used alone as the bibliographic source for systematic reviews?"),
}
SOL = EXP / "2026-12-deep-research-sol-xhigh"


def norm_doi(doi):
    if not doi:
        return None
    doi = doi.strip().rstrip(").,").lower()
    return re.sub(r"^https?://(dx\.)?doi\.org/", "", doi)


def clean(text):
    return re.sub(r"\s+", " ", text or "").strip()


def ntitle(t):
    return re.sub(r"[\W_]", "", unicodedata.normalize("NFKC", t or "").casefold())


def ntitle_ascii(t):
    return re.sub(r"[^a-z0-9]", "", (t or "").lower())


def prefix_match(title, citations):
    t = ntitle(title)
    if len(t) < 25:
        return None
    hits = [c for c in citations if len(ntitle(c["title"])) >= 25
            and (ntitle(c["title"]).startswith(t) or t.startswith(ntitle(c["title"])))]
    return hits[0] if len(hits) == 1 else None


RANK_HEAD_STRICT = r"^\|\s*Rank\s*\|.*$"
# Extended after the high-effort reports were read (README, deviation 1): also a first column headed
# "Ranked ..." whose cells read "1. Title", and later Rank tables whose numbering continues the list.
RANK_HEAD_EXT = r"^\|\s*Rank(?:ed)?(?:\s+\w+)?\s*\|.*$"


def _table_rows(resp, head, it, cites, by_title, by_n):
    section = resp[head.start():]
    end = re.search(r"^(?!\|).*\S.*$", section, re.M)
    section_end = head.start() + (end.start() if end else len(section))
    section = resp[head.start():section_end]
    cols = [c.strip().lower() for c in head.group(0).strip().strip("|").split("|")]
    rows = []
    for ln in section.splitlines():
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        if not ln.startswith("|") or not cells:
            continue
        m = re.match(r"(\d+)\.?(?:\s+|$)", cells[0])
        if not m:
            continue
        row = dict(zip(cols, cells))
        title = next((row[c] for c in cols if "title" in c or "paper" in c or "study" in c), cells[1])
        if title == cells[0]:
            title = cells[0][m.end():]  # "1. Title" in a "Ranked Paper" column
        row_text = title
        title = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", title)
        ital = re.search(r"\*([^*]+)\*", title)
        title = (ital.group(1) if ital else title).strip("*_ ")
        doi_cell = next((row[c] for c in cols if "doi" in c), "")
        doi_m = re.search(r"10\.\d{4,9}/[^\s|)\]]+", doi_cell)
        doi = norm_doi(doi_m.group(0)) if doi_m else None
        refs = [int(x) for x in re.findall(r"\[(\d+)(?:\.\d+)?\]", ln)]
        c = cites.get(doi) or by_title.get(ntitle(title)) or prefix_match(title, it["citations"]) \
            or (by_n.get(refs[0]) if refs else None)
        rows.append({"rank": int(m.group(1)), "title": clean(c["title"] if c else title),
                     "table_text": clean(row_text),
                     "doi": doi or (norm_doi(c.get("doi")) if c else None),
                     "year": c.get("year") if c else None,
                     "vendor_id": c.get("paper_id") if c else None})
    return rows, section_end


def parse_interaction(it, strict=False):
    """Return (table items, table + cited-only items, how, meta) from one idle interaction.
    strict=True applies the frozen rule literally: the first table whose first column is exactly 'Rank'."""
    resp = it["response"]
    cites = {norm_doi(c.get("doi")): c for c in it["citations"] if c.get("doi")}
    by_title = {ntitle(c["title"]): c for c in it["citations"]}
    by_n = {c["n"]: c for c in it["citations"]}
    pat = re.compile(RANK_HEAD_STRICT if strict else RANK_HEAD_EXT, re.M | re.I)
    head = pat.search(resp)
    items, how = [], None
    if head:
        heading = [h for h in re.findall(r"^#+ (.*)$", resp[:head.start()], re.M)][-1:] or ["(none)"]
        items, pos = _table_rows(resp, head, it, cites, by_title, by_n)
        n_tables = 1
        while not strict and items:
            nxt = pat.search(resp, pos)
            if not nxt:
                break
            more, pos2 = _table_rows(resp, nxt, it, cites, by_title, by_n)
            if not more or more[0]["rank"] != items[-1]["rank"] + 1:
                break
            items, pos, n_tables = items + more, pos2, n_tables + 1
        how = (f"the explicit ranked table (first table with a Rank column, under the heading '{heading[0]}')"
               + (f", continued in {n_tables - 1} further table(s) with consecutive ranks" if n_tables > 1 else "")
               + ("" if strict else "; extended rule (deviation 1)"))
    if not items:
        for rank, c in enumerate(sorted(it["citations"], key=lambda x: x["n"]), 1):
            items.append({"rank": rank, "title": clean(c["title"]), "doi": norm_doi(c.get("doi")),
                          "year": c.get("year"), "vendor_id": c.get("paper_id")})
        how = "order of first citation in the report (no explicit ranked table; protocol C5)"
    in_table = {i["doi"] for i in items if i["doi"]} | {ntitle(i["title"]) for i in items}
    extra = [c for c in sorted(it["citations"], key=lambda x: x["n"])
             if norm_doi(c.get("doi")) not in in_table and ntitle(c["title"]) not in in_table]
    items_c = items + [{"rank": len(items) + j, "title": clean(c["title"]), "doi": norm_doi(c.get("doi")),
                        "year": c.get("year"), "vendor_id": c.get("paper_id"), "citation_n": c["n"]}
                       for j, c in enumerate(extra, 1)]
    meta = {"stats": it.get("stats"), "step_count": it.get("step_count"), "n_cited": len(it["citations"]),
            "status": it.get("status"), "effort": it.get("effort"), "search_mode": it.get("search_mode"),
            "created_at": it.get("created_at")}
    return items, items_c, how, meta


def load_json(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))
