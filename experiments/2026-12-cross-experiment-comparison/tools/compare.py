"""POST HOC comparison of the four deep research experiments (Undermind deep search against
Consensus deep research at max effort). Recomputes precision@k, relative recall@k and nDCG@k from
each experiment's own pool, judgements and ranked lists, so every number traces to committed data.

Cut-offs: 5, 10, 20, 30, 50 and each list's full length. Writes ../analysis/metrics.csv and
../analysis/COMPARISON.md. Run: python3 -I tools/compare.py
"""
import csv, json, math, re, unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parents[1] / "analysis"
EXPS = [("Screening", "2026-12-llm-screening-deep-research"),
        ("Boolean search", "2026-12-llm-boolean-search-deep-research"),
        ("Library WTP", "2026-12-library-wtp-deep-research"),
        ("OpenAlex for SRs", "2026-12-openalex-sr-deep-research")]
CUTS = [5, 10, 20, 30, 50]
GAIN = {2: 3, 1: 1, 0: 0}
RUNLABEL = {"D1": "Undermind", "D2": "Consensus table", "D2c": "Consensus table + cited-only"}


def nt(t):
    return re.sub(r"[\W_]", "", unicodedata.normalize("NFKC", t or "").casefold())


def dedup(seq):
    out, seen = [], set()
    for w in seq:
        out.append(None if w in seen else w)
        seen.add(w)
    return out


def load(d):
    works = json.loads((d / "pool/works.json").read_text(encoding="utf-8"))
    grades = {r["work_id"]: int(r["grade"]) for r in csv.DictReader(open(d / "judgements/judgements.csv", encoding="utf-8"))}
    ranked = {}
    for wid, w in works.items():
        for run, ranks in w["found_by"].items():
            for r in ranks:
                ranked.setdefault(run, {})[r] = wid
    lists = {run: dedup([by[r] for r in sorted(by)]) for run, by in ranked.items()}
    return works, grades, lists


def screening_d2c(d, works, grades):
    """The screening experiment's D2c was post hoc (analysis/POSTHOC_D2_CITED.md); rebuild it the
    same way: ranked table, then cited-only papers in order of first citation."""
    by_key = {}
    for wid, w in works.items():
        for m in w["member_records"]:
            by_key[m["key"]] = wid
            by_key["title:" + nt(m["title"])] = wid
            by_key["title:" + re.sub(r"[^a-z0-9]", "", m["title"].lower())] = wid
    merge = {"10.1101/2024.06.01.24308323": "W006"}
    new = {"10.48550/arxiv.2604.27006": "P001"}
    g = dict(grades); g["P001"] = 2
    d2 = json.loads((d / "runs/D2.json").read_text(encoding="utf-8"))
    cites = json.loads(json.loads((d / d2["parsed_from"][0]).read_text(encoding="utf-8"))["response_text"])["interactions"][0]["citations"]
    def wof(doi, title):
        doi = (doi or "").lower()
        return merge.get(doi) or new.get(doi) or by_key.get(doi) or by_key.get("title:" + nt(title)) \
            or by_key.get("title:" + re.sub(r"[^a-z0-9]", "", (title or "").lower()))
    table = [wof(i["doi"], i["title"]) for i in d2["items"]]
    tdois = {i["doi"] for i in d2["items"]}
    extra = [wof(c.get("doi"), c["title"]) for c in sorted(cites, key=lambda c: c["n"]) if (c.get("doi") or "").lower() not in tdois]
    assert all(table) and all(extra)
    return dedup(table + extra), g


def metrics(seq, grades, k):
    top = (seq + [None] * k)[:k]
    rel = sum(1 for w in top if w and grades[w] == 2)
    R = sum(1 for v in grades.values() if v == 2)
    dcg = sum(GAIN[grades[w]] / math.log2(i + 2) for i, w in enumerate(top) if w)
    ideal = sorted((GAIN[v] for v in grades.values()), reverse=True)[:k]
    idcg = sum(v / math.log2(i + 2) for i, v in enumerate(ideal))
    return rel / k, rel / R, dcg / idcg, rel


def main():
    OUT.mkdir(exist_ok=True)
    rows = []
    matched = {}
    for topic, folder in EXPS:
        d = ROOT / "experiments" / folder
        works, grades, lists = load(d)
        sets = {}
        if "D2c" not in lists:
            lists["D2c"], g2 = screening_d2c(d, works, grades)
            sets["D2c"] = g2
        match_t = min(len(lists["D1"]), len(lists["D2"]))   # shorter of Undermind and the Consensus table
        match_c = min(len(lists["D1"]), len(lists["D2c"]))  # shorter of Undermind and table + cited-only
        matched[topic] = (match_t, match_c)
        for run in ("D1", "D2", "D2c"):
            g = sets.get(run, grades)
            seq = lists[run]
            R = sum(1 for v in g.values() if v == 2)
            for k in sorted(set(CUTS + [len(seq), match_t, match_c])):
                p, r, n, rel = metrics(seq, g, k)
                rows.append({"topic": topic, "run": run, "service": RUNLABEL[run], "list_length": len(seq),
                             "relevant_in_pool": R, "k": k, "k_label": "full" if k == len(seq) else str(k),
                             "matched_depth": ("table" if k == match_t else "") + ("+cited" if k == match_c else ""),
                             "P": round(p, 4), "R": round(r, 4), "nDCG": round(n, 4), "relevant_in_top_k": rel})
    with open(OUT / "metrics.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    get = {(r["topic"], r["run"], r["k"]): r for r in rows}
    full = {(r["topic"], r["run"]): r for r in rows if r["k_label"] == "full"}
    md = ["# POST HOC: comparison of the four deep research experiments", "",
          "Undermind deep search (D1) against Consensus deep research at `max` effort: its ranked table (D2)",
          "and the table followed by papers it cited outside the table (D2c). Every number is recomputed",
          "by `tools/compare.py` from each experiment's committed pool, judgements and ranked lists.", "",
          "- **P@k**: grade-2 (meets the inclusion criterion) works in the top k, divided by k. Positions past",
          "  the end of a list count as non-relevant, so short lists are penalised at large k.",
          "- **R@k**: relative recall: grade-2 works in the top k divided by all grade-2 works the runs found",
          "  between them in that experiment (the pool). It is not recall against all relevant literature.",
          "- **nDCG@k**: gains 3 for grade 2, 1 for grade 1, 0 for grade 0; ideal ranking over the pool.",
          "- **Full list** means k = that run's own list length. Full-list precision and recall describe the",
          "  whole list; full-list nDCG is normalised at a different k for each run, so compare runs on the",
          "  fixed cut-offs instead.",
          "- Later copies of a work already listed score 0. Judgements are provisional LLM judgements.", "",
          "Pool sizes differ (154, 45, 28 and 9 relevant works), so recall is comparable *within* a topic,",
          "not across topics.", ""]
    for name, key in (("Precision@k", "P"), ("Relative recall@k", "R"), ("nDCG@k", "nDCG")):
        md += [f"## {name}", "", "| Topic | Run | List length | @5 | @10 | @20 | @30 | @50 | Full list |",
               "|---|---|---|---|---|---|---|---|---|"]
        for topic, _ in EXPS:
            for run in ("D1", "D2", "D2c"):
                f = full[(topic, run)]
                cells = [f"{get[(topic, run, k)][key]:.2f}" for k in CUTS]
                md.append(f"| {topic} | {RUNLABEL[run]} | {f['list_length']} | " + " | ".join(cells) + f" | {f[key]:.2f} |")
        md.append("")
    md += ["## Matched depth", "",
           "Each topic is also cut at the length of the shorter list, so both services are scored on the same",
           "number of positions and neither is penalised for empty places. *Undermind vs table*: k = the shorter",
           "of Undermind's list and Consensus's ranked table. *Undermind vs table + cited-only*: k = the shorter",
           "of Undermind's list and the Consensus table plus cited-only papers.", "",
           "| Topic | Comparison | k | Run | P@k | R@k | nDCG@k | Relevant in top k |", "|---|---|---|---|---|---|---|---|"]
    for topic, _ in EXPS:
        mt, mc = matched[topic]
        for label, k, runs in (("Undermind vs table", mt, ("D1", "D2")), ("Undermind vs table + cited-only", mc, ("D1", "D2c"))):
            for run in runs:
                r = get[(topic, run, k)]
                md.append(f"| {topic} | {label} | {k} | {RUNLABEL[run]} | {r['P']:.2f} | {r['R']:.2f} | {r['nDCG']:.3f} | {r['relevant_in_top_k']} |")
    md.append("")
    md += ["## Summary", "", "| Topic | Relevant in pool | Undermind found | Consensus table found | Table + cited-only found |",
           "|---|---|---|---|---|"]
    for topic, _ in EXPS:
        f1, f2, f3 = (full[(topic, r)] for r in ("D1", "D2", "D2c"))
        md.append(f"| {topic} | {f1['relevant_in_pool']} | {f1['relevant_in_top_k']} of {f1['list_length']} | "
                  f"{f2['relevant_in_top_k']} of {f2['list_length']} | {f3['relevant_in_top_k']} of {f3['list_length']} |")
    md += ["", "Screening D2c was built post hoc (see that experiment's `analysis/POSTHOC_D2_CITED.md`) and adds one",
           "new grade-2 work, so its relevant set is 155; the other screening rows use the pre-registered 154.", ""]
    (OUT / "COMPARISON.md").write_text("\n".join(md), encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main()
