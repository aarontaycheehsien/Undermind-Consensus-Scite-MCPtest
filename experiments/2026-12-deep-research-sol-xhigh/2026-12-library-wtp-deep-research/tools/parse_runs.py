"""Parse the verbatim tool responses in raw/ into one ranked list per run (runs/D1.json, runs/D2.json).

Raw files are chosen from their recorded call arguments, not from hard-coded numbers:
  D1 list   the first complete read of each page of the D1 deep search
            (inspect_deep_searches, not status_only, by offset)
  D1 info   every get_reference_info response (abstracts, DOIs)
  D2        the first Consensus get_thread response with status 'idle' and no trace
  D2c       secondary list: the D2 ranked table followed by the papers the report cites inline but
            leaves out of the table, in order of first citation (protocol section 5.2, C5)
Each run file records which raw responses it was parsed from.
"""
import json
import re
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
RAW = HERE / "raw"
RUNS = HERE / "runs"
D1_NAME = "D1 willingness to pay for academic library services deep search"


def norm_doi(doi):
    if not doi:
        return None
    doi = doi.strip().rstrip(").,").lower()
    return re.sub(r"^https?://(dx\.)?doi\.org/", "", doi)


def clean(text):
    return re.sub(r"\s+", " ", text or "").strip()


def records():
    for f in sorted(RAW.glob("*.json")):
        yield f.name, json.loads(f.read_text(encoding="utf-8"))


def text_of(rec):
    text = rec["response_text"]
    if text.startswith('{"result"'):
        text = json.loads(text)["result"]  # Undermind wraps its text in {"result": ...}
    return text


def d1_files():
    pages, info = {}, []
    for name, rec in records():
        tool, args = rec["tool"], rec["arguments"] or {}
        if tool.endswith("inspect_deep_searches") and args.get("names") == [D1_NAME] \
                and not args.get("status_only") and "completed" in text_of(rec)[:300]:
            pages.setdefault(args.get("offset", 0), name)  # first complete read of each page only
        elif tool.endswith("get_reference_info"):
            info.append(name)
    return [pages[k] for k in sorted(pages)], info


def undermind_info(names):
    """cite key -> {doi, link, title, year, abstract} from get_reference_info (full) responses."""
    info = {}
    for name in names:
        text = text_of(json.loads((RAW / name).read_text(encoding="utf-8")))
        text = text.split("\nPDF symbols - ")[0]
        heads = list(re.finditer(r"^\[(\w+)\] (.+?) \((\d{4}|Unknown Year)\)\n", text, re.M | re.S))  # titles may wrap
        for j, m in enumerate(heads):
            end = heads[j + 1].start() if j + 1 < len(heads) else len(text)
            body = text[m.end():end]
            doi = re.search(r"^DOI: (\S+)", body, re.M)
            link = re.search(r"^No DOI found\. Link: (\S+)", body, re.M)
            abstract = body.split("\n\n", 1)[1] if "\n\n" in body else ""
            abstract = "" if clean(abstract) == "Abstract unavailable" else abstract
            info[m.group(1)] = {"doi": norm_doi(doi.group(1)) if doi else None,
                                "link": link.group(1) if link else None, "title": clean(m.group(2)),
                                "year": int(m.group(3)) if m.group(3).isdigit() else None,
                                "abstract": clean(abstract)}
    return info


def parse_d1():
    pages, info_files = d1_files()
    info = undermind_info(info_files)
    native, total = [], None
    for name in pages:
        text = text_of(json.loads((RAW / name).read_text(encoding="utf-8")))
        native += re.findall(r"^\s+\[(\w+)\] r=([\d.]+) - ", text, re.M)
        t = re.search(r"Relevant Papers \(showing \d+-\d+ of (\d+)\)", text)
        total = int(t.group(1)) if t else total
    items = []
    for rank, (key, score) in enumerate(native, 1):
        rec = info[key]
        items.append({"rank": rank, "title": rec["title"], "doi": rec["doi"], "link": rec["link"],
                      "year": rec["year"], "vendor_id": key, "vendor_score": float(score),
                      "abstract": rec["abstract"]})
    first = text_of(json.loads((RAW / pages[0]).read_text(encoding="utf-8")))
    summary_list = re.findall(r"^\s+\d+\. \[(\w+)\] \*", first, re.M)  # numbered list in the report, if any
    return items, summary_list, total, pages, info_files


def d2_file():
    for name, rec in records():
        args = rec["arguments"] or {}
        if rec["tool"].endswith("get_thread") and not args.get("include_trace"):
            d = json.loads(rec["response_text"])
            if d.get("status") == "idle":
                return name, d
    raise SystemExit("no idle Consensus get_thread response without trace")


def ntitle(t):
    # Unicode-aware: keeps letters and digits in every script (Persian, Korean, accented Latin)
    return re.sub(r"[\W_]", "", unicodedata.normalize("NFKC", t or "").casefold())


def prefix_match(title, citations):
    """A table title that is a prefix of a cited title (or the reverse), at least 25 characters long."""
    t = ntitle(title)
    if len(t) < 25:
        return None
    hits = [c for c in citations if len(ntitle(c["title"])) >= 25
            and (ntitle(c["title"]).startswith(t) or t.startswith(ntitle(c["title"])))]
    return hits[0] if len(hits) == 1 else None


def parse_d2():
    name, d = d2_file()
    it = d["interactions"][0]
    resp = it["response"]
    cites = {norm_doi(c.get("doi")): c for c in it["citations"] if c.get("doi")}
    by_title = {ntitle(c["title"]): c for c in it["citations"]}
    by_n = {c["n"]: c for c in it["citations"]}
    # the explicitly ranked table: the first markdown table whose header has a "Rank" column
    head = re.search(r"^\|\s*Rank\s*\|.*$", resp, re.M | re.I)
    items, how = [], None
    if head:
        section = resp[head.start():]
        end = re.search(r"^(?!\|).*\S.*$", section, re.M)
        section = section[:end.start()] if end else section
        cols = [c.strip().lower() for c in head.group(0).strip().strip("|").split("|")]
        heading = [h for h in re.findall(r"^#+ (.*)$", resp[:head.start()], re.M)][-1:] or ["(none)"]
        for ln in section.splitlines():
            cells = [c.strip() for c in ln.strip().strip("|").split("|")]
            if not ln.startswith("|") or not cells or not re.fullmatch(r"\d+", cells[0]):
                continue
            row = dict(zip(cols, cells))
            title = next((row[c] for c in cols if "title" in c or "paper" in c or "study" in c), cells[1])
            row_text = title
            title = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", title)  # drop markdown links
            ital = re.search(r"\*([^*]+)\*", title)  # "Author (Year), *Title*": keep the italic title
            title = (ital.group(1) if ital else title).strip("*_ ")
            doi_cell = next((row[c] for c in cols if "doi" in c), "")
            doi_m = re.search(r"10\.\d{4,9}/[^\s|)\]]+", doi_cell)
            doi = norm_doi(doi_m.group(0)) if doi_m else None
            refs = [int(x) for x in re.findall(r"\[(\d+)(?:\.\d+)?\]", ln)]
            c = cites.get(doi) or by_title.get(ntitle(title)) or prefix_match(title, it["citations"]) \
                or (by_n.get(refs[0]) if refs else None)
            items.append({"rank": int(cells[0]), "title": clean(c["title"] if c else title), "table_text": clean(row_text),
                          "doi": doi or (norm_doi(c.get("doi")) if c else None),
                          "year": c.get("year") if c else None, "vendor_id": c.get("paper_id") if c else None,
                          "abstract": ""})
        how = f"the explicit ranked table (first table with a Rank column, under the heading '{heading[0]}')"
    if not items:
        for rank, c in enumerate(sorted(it["citations"], key=lambda x: x["n"]), 1):
            items.append({"rank": rank, "title": clean(c["title"]), "doi": norm_doi(c.get("doi")),
                          "year": c.get("year"), "vendor_id": c.get("paper_id"), "abstract": ""})
        how = "order of first citation in the report (no explicit ranked list; protocol section 5.2, C5)"
    in_table = {i["doi"] for i in items if i["doi"]} | {ntitle(i["title"]) for i in items}
    extra = [c for c in sorted(it["citations"], key=lambda x: x["n"])
             if norm_doi(c.get("doi")) not in in_table and ntitle(c["title"]) not in in_table]
    items_c = items + [{"rank": len(items) + j, "title": clean(c["title"]), "doi": norm_doi(c.get("doi")),
                        "year": c.get("year"), "vendor_id": c.get("paper_id"), "abstract": "",
                        "citation_n": c["n"]} for j, c in enumerate(extra, 1)]
    meta = {"stats": it["stats"], "step_count": it["step_count"], "n_cited": len(it["citations"]),
            "status": it["status"], "effort": it.get("effort"), "search_mode": it.get("search_mode")}
    return items, meta, how, name, items_c


def main():
    RUNS.mkdir(exist_ok=True)
    items, summary_list, total, pages, info_files = parse_d1()
    out = {"run_id": "D1", "service": "Undermind", "tool": "launch_deep_search", "query_type": "Research brief",
           "parsed_from": [f"raw/{n}" for n in pages + info_files],
           "ranking_used": "native relevant-paper list, ordered by Undermind's relevance score r (protocol 5.1, U5)",
           "reported_total": total, "summary_ranked_list_not_scored": summary_list,
           "n_items": len(items), "items": items}
    (RUNS / "D1.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print("D1 Undermind deep:", len(items), "items (reported", total, "),",
          sum(1 for i in items if not i["doi"]), "without DOI,", sum(1 for i in items if len(i["abstract"]) < 150),
          "with abstract under 150 chars; summary list", len(summary_list))
    try:
        items2, meta2, how, name, items2c = parse_d2()
    except SystemExit as e:
        print("D2 not parsed:", e)
        return
    out = {"run_id": "D2", "service": "Consensus", "tool": "create_thread (effort max)",
           "query_type": "Research brief", "parsed_from": [f"raw/{name}"], "ranking_used": how,
           "consensus_reported": meta2, "n_items": len(items2), "items": items2}
    (RUNS / "D2.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print("D2 Consensus deep:", len(items2), "items,", sum(1 for i in items2 if not i["doi"]), "without DOI;",
          how, meta2)
    out = {"run_id": "D2c", "service": "Consensus", "tool": "create_thread (effort max)",
           "query_type": "Research brief", "parsed_from": [f"raw/{name}"],
           "ranking_used": "SECONDARY: the D2 ranked table, then the papers cited inline but not in the table, "
                           "in order of first citation (protocol section 5.2, C5)",
           "n_items": len(items2c), "items": items2c}
    (RUNS / "D2c.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print("D2c Consensus table + cited-only:", len(items2c), "items")


if __name__ == "__main__":
    main()
