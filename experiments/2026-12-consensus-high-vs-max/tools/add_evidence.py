"""Attach evidence to new works without an abstract (protocol section 7) and write the blind grading
file. Order: Sol pool abstract (already attached by build_pool.py); Scite search_literature; OpenAlex
get_work; passages quoted in the Consensus reports (high runs in raw/, max run B in the Sol folder).

Writes pool/supplementary_evidence.json and pool/blind_grading.md (shuffled, no run labels, seed
20261211). Run after build_pool.py: python3 -I tools/add_evidence.py
"""
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import POOL, RAW, SOL, TOPICS, load_json, norm_doi, ntitle  # noqa: E402


def scite_and_openalex():
    found = {}
    for f in sorted(RAW.glob("*.json")):
        rec = load_json(f)
        if rec["tool"].endswith("search_literature"):
            for h in json.loads(rec["response_text"]).get("hits", []):
                if (h.get("abstract") or "").strip():
                    for k in (norm_doi(h.get("doi")), "title:" + ntitle(h.get("title"))):
                        found.setdefault(k, (h["abstract"].strip(), f"Scite search_literature, raw/{f.name}"))
        elif rec["tool"].endswith("get_work") and not rec["is_error"]:
            w = json.loads(rec["response_text"])
            if (w.get("abstract") or "").strip():
                for k in (norm_doi(w.get("doi")), "title:" + ntitle(w.get("title"))):
                    found.setdefault(k, (w["abstract"].strip(), f"OpenAlex get_work, raw/{f.name}"))
    return found


def consensus_quotes():
    """title key / DOI -> list of (quote, source) from every Consensus report used here."""
    files = [p for p in sorted(RAW.glob("*.json"))]
    for _, folder, _ in TOPICS.values():
        d2 = load_json(SOL / folder / "runs/D2.json")
        files.append(SOL / folder / d2["parsed_from"][0])
    quotes = {}
    for f in files:
        rec = load_json(f)
        if not rec["tool"].endswith("get_thread"):
            continue
        try:
            d = json.loads(rec["response_text"])
        except json.JSONDecodeError:
            continue
        if d.get("status") != "idle":
            continue
        for c in d["interactions"][0]["citations"]:
            qs = [s["quote"] for s in c.get("snippets", [])]
            if not qs:
                continue
            for k in (norm_doi(c.get("doi")), "title:" + ntitle(c["title"])):
                if k and k not in quotes:
                    quotes[k] = (qs, str(f.relative_to(f.parents[1])) if f.parent.name == "raw" else str(f))
    return quotes


def main():
    new = load_json(POOL / "new_works.json")
    sa, cq = scite_and_openalex(), consensus_quotes()
    supp = {}
    for wid, w in new.items():
        keys = [k for k in (norm_doi(w.get("doi")), "title:" + ntitle(w["title"])) if k]
        hit = next((sa[k] for k in keys if k in sa), None)
        truncated = (w.get("abstract") or "").rstrip().endswith("...")
        if w.get("abstract") and not (truncated and hit):
            w["evidence"] = "abstract (Sol pool works.json)" + (", truncated" if truncated else "")
            continue
        if truncated:  # deviation 2: a truncated Sol abstract is replaced by the full one
            w["sol_abstract_truncated"] = w["abstract"]
        if hit:
            w["abstract"], w["evidence"] = hit
        else:
            q = next((cq[k] for k in keys if k in cq), None)
            if q:
                w["abstract"] = "Passages quoted by Consensus: " + " | ".join(q[0])
                w["evidence"] = f"Consensus quotations, {q[1]}"
            else:
                w["evidence"] = "title only"
        supp[wid] = {"doi": w.get("doi"), "title": w["title"], "evidence": w["evidence"], "text": w.get("abstract", "")}
    (POOL / "supplementary_evidence.json").write_text(json.dumps(supp, ensure_ascii=False, indent=1), encoding="utf-8")
    (POOL / "new_works.json").write_text(json.dumps(new, ensure_ascii=False, indent=1), encoding="utf-8")
    order = list(new)
    random.Random(20261211).shuffle(order)
    md = ["# Blind grading file: new works", "", "Shuffled (seed 20261211); run labels removed. Grade against the topic's frozen rules.", ""]
    for topic in TOPICS:
        md += [f"## {topic}: {TOPICS[topic][0]}", ""]
        for wid in [x for x in order if new[x]["topic"] == topic]:
            w = new[wid]
            md += [f"### {wid}", f"**{w['title']}** ({w.get('year') or 'n.d.'}) DOI: {w.get('doi') or 'none'}",
                   f"Evidence: {w['evidence']}", "", (w.get("abstract") or "(none)")[:3000], ""]
    (POOL / "blind_grading.md").write_text("\n".join(md), encoding="utf-8")
    print({wid: w["evidence"] for wid, w in new.items() if not w["evidence"].startswith("abstract")})


if __name__ == "__main__":
    main()
