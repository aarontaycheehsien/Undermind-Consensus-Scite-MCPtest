"""Build the deduplicated judging pool from runs/*.json (protocol sections 6 and 7).

Records are grouped into works by:
  1. identical normalised DOI;
  2. identical normalised title (catches preprint and published versions with the same title);
  3. the manual version merges listed in MANUAL_MERGES, each with a reason, for versions
     whose titles differ. These are also written to pool/merges.md.

Outputs:
  pool/works.json      work id -> canonical metadata, member records, runs that found it
  pool/merges.md       every group with more than one distinct record
  pool/blind_pool.csv  works in shuffled order (seed 20261210), without run labels, for judging
"""
import csv
import json
import random
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
RUNS = HERE / "runs"
POOL = HERE / "pool"
BASIC_DEPTH = 20
SEED = 20261210

# Pairs of DOIs that are versions of one study but whose titles differ.
MANUAL_MERGES = [
    ("10.1101/2023.12.15.23300018", "10.7326/m23-3389",
     "Tran et al.: medRxiv preprint and Annals of Internal Medicine 2024 article; same authors, same five Cochrane reviews "
     "(22,665 citations) and GPT-3.5 Turbo screening"),
    ("10.1101/2023.09.06.23295072", "10.1186/s12874-025-02569-3",
     "Cai et al.: medRxiv preprint and BMC Medical Research Methodology 2025 article; same authors and the same LARS pipeline"),
    ("10.1101/2025.09.02.25334159", "10.1002/cesm.70082",
     "Fagerberg et al.: medRxiv preprint and Cochrane Evidence Synthesis and Methods 2026 article; same authors, same batch-size study"),
    ("10.1101/2025.07.16.25331632", "10.1097/fjc.0000000000001768",
     "Teperikidis et al.: medRxiv preprint and Journal of Cardiovascular Pharmacology article; same Synthesa AI validation"),
    ("10.1101/2023.12.17.23300102", "10.1093/jamia/ocae166",
     "Akinseloyin et al.: medRxiv preprint and JAMIA 2024 article; same authors, same question-answering framework and CLEF data"),
    ("10.1093/eurpub/ckae144.686", "10.1093/jamiaopen/ooaf098",
     "Nordmann et al.: conference abstract and JAMIA Open 2026 article; same ChatGPT 4.0 versus Rayyan study with the same results "
     "(accuracy 68%, sensitivity 88-89%, NPV 99%)"),
    ("10.48550/arxiv.2412.15247", "10.1186/s12874-025-02583-5",
     "Trad et al.: arXiv preprint and BMC Medical Research Methodology article; same authors and the same vitamin D review"),
    ("10.1101/2024.09.06.24313186", "10.1016/j.jval.2025.09.008",
     "Janoudi et al.: Loon Lens 1.0 medRxiv preprint and Value in Health 2025 article; same eight CDA reviews, 3,796 citations and "
     "results; the journal version adds a confidence analysis"),
    ("10.64898/2026.09.25.26364021", "10.3390/info17111160",
     "Matsui and Takaesu: medRxiv preprint and Information 2026 article on Jev; same 4,527 records and results"),
    ("10.23970/ahrqepcwhitepapermachine2", "10.1017/rsm.2026.10118",
     "Adam et al.: AHRQ white paper and Research Synthesis Methods 2026 article of the same living rapid review and evidence map"),
]
# Considered and not merged: 10.48550/arxiv.2307.06464 (Syriani et al. 2023, arXiv) and 10.1016/j.cola.2024.101287
# (Syriani et al. 2024, Journal of Computer Languages). Same authors, but the abstracts describe different analyses
# (consistency and comparison with traditional classifiers, against prompt strategies on five datasets).


SUP_FILE = Path(__file__).resolve().parent.parent / "pool" / "supplementary_evidence.json"
SUP = json.loads(SUP_FILE.read_text(encoding="utf-8")) if SUP_FILE.exists() else {}


def norm_title(t):
    return re.sub(r"[^a-z0-9]", "", (t or "").lower())


def main():
    POOL.mkdir(exist_ok=True)
    runs = {}
    for f in sorted(RUNS.glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        depth = BASIC_DEPTH if d["run_id"].startswith("B") else len(d["items"])
        runs[d["run_id"]] = d["items"][:depth]

    # union-find over record keys
    parent = {}

    def key(item):
        return item["doi"] or "title:" + norm_title(item["title"])

    def find(x):
        parent.setdefault(x, x)
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[max(ra, rb)] = min(ra, rb)

    records = {}
    by_title = {}
    for run, items in runs.items():
        for it in items:
            k = key(it)
            find(k)
            if k not in records or len(it.get("abstract") or "") > len(records[k].get("abstract") or ""):
                records[k] = it  # keep the copy with the fullest abstract
            nt = norm_title(it["title"])
            if nt in by_title:
                union(k, by_title[nt])
            else:
                by_title[nt] = k
    for a, b, _ in MANUAL_MERGES:
        if a in parent and b in parent:
            union(a, b)

    groups = {}
    for k in records:
        groups.setdefault(find(k), []).append(k)

    # stable work ids: order of first appearance across runs in run-id order
    order = []
    for run, items in runs.items():
        for it in items:
            g = find(key(it))
            if g not in order:
                order.append(g)
    work_of = {g: f"W{n:03d}" for n, g in enumerate(order, 1)}

    works = {}
    for g in order:
        members = groups[g]
        # canonical record: prefer a non-preprint DOI with the longest abstract
        def score(k):
            r = records[k]
            pre = bool(re.match(r"10\.(48550|1101|21203)/", r["doi"] or ""))
            return (not pre, len(r.get("abstract") or ""))
        canon = records[max(members, key=score)]
        abstract = max((records[k].get("abstract") or "" for k in members), key=len)
        evidence_note = "abstract"
        if len(abstract) < 150:
            extra = next((SUP[k] for k in members if k in SUP), None)
            if extra:
                abstract, evidence_note = extra["text"], "supplementary: " + extra["source"]
            else:
                evidence_note = "title only: no abstract returned by any service or by the supplementary lookups"
        found = {}
        for run, items in runs.items():
            for it in items:
                if find(key(it)) == g:
                    found.setdefault(run, []).append(it["rank"])
        works[work_of[g]] = {"title": canon["title"], "year": canon["year"], "doi": canon["doi"],
                             "member_records": [{"key": k, "title": records[k]["title"]} for k in members],
                             "abstract": abstract, "evidence": evidence_note, "found_by": found}

    (POOL / "works.json").write_text(json.dumps(works, ensure_ascii=False, indent=2), encoding="utf-8")

    lines = ["# Merged records", "",
             "Works with more than one distinct record (different DOI or title), and the rule that merged them.", ""]
    manual = {frozenset((a, b)): why for a, b, why in MANUAL_MERGES}
    for wid, w in works.items():
        if len(w["member_records"]) > 1:
            keys = [m["key"] for m in w["member_records"]]
            why = next((v for s, v in manual.items() if s <= set(keys)), "identical normalised title")
            lines.append(f"- **{wid}** ({why})")
            for m in w["member_records"]:
                lines.append(f"  - `{m['key']}`: {m['title']}")
    dup_runs = [(wid, run, ranks) for wid, w in works.items() for run, ranks in w["found_by"].items() if len(ranks) > 1]
    lines += ["", "## Runs that returned more than one version of the same work", ""]
    lines += [f"- {run}: {wid} at ranks {ranks} (later ranks score 0, protocol section 7)" for wid, run, ranks in dup_runs] or ["- None"]
    (POOL / "merges.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    ids = list(works)
    random.Random(SEED).shuffle(ids)
    with open(POOL / "blind_pool.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["work_id", "title", "year", "doi", "evidence", "abstract"])
        for wid in ids:
            x = works[wid]
            w.writerow([wid, x["title"], x["year"], x["doi"], x["evidence"], x["abstract"]])
    print(f"{sum(len(v) for v in runs.values())} records -> {len(records)} distinct records -> {len(works)} works")


if __name__ == "__main__":
    main()
