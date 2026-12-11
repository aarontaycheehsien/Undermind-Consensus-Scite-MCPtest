"""Build each topic's pool (protocol sections 5 and 6) from runs/*.json.

Records are matched to the original experiment's works by normalised DOI, then normalised title
(Unicode-aware and ASCII forms) against its member records, then by the manual merges below.
Records that match nothing become new works (N001, ...), themselves merged by DOI and title.
Abstracts for new works come from the Sol replication's pool where it holds the same record.

Writes pool/<TOPIC>_works.json, pool/new_works.json (evidence for grading), pool/blind_new_works.csv
(shuffled, no run labels, seed 20261211), pool/merges.md and prints near-duplicate candidates.
Run: python3 -I tools/build_pool.py
"""
import csv
import difflib
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import EXP, POOL, RUNS, SOL, TOPICS, load_json, norm_doi, ntitle, ntitle_ascii  # noqa: E402

RUN_ORDER = ["A", "Ac", "B", "Bc", "H", "Hc", "Hlit", "Hlitc"]
# Carried over from the screening experiment's post hoc cited-only analysis (POSTHOC_D2_CITED.md),
# as in ../2026-12-cross-experiment-comparison/tools/compare.py.
EXTRA_KEYS = {"SCR": {"10.1101/2024.06.01.24308323": "W006"}}
EXTRA_WORKS = {"SCR": {"P001": {"doi": "10.48550/arxiv.2604.27006", "grade": 2,
                                "title": "Beyond Accuracy: LLM Variability in Evidence Screening for Software Engineering SLRs",
                                "note": "graded 2 in the screening experiment's POSTHOC_D2_CITED.md"}}}
# Manual version merges made in this experiment: (topic, record DOI or 'title:<normalised>', work it joins, reason).
MANUAL_MERGES = [
    ("SCR", "10.1101/2025.08.11.25333429", "W035",
     "medRxiv preprint of the Biology Methods and Protocols paper; same title apart from case and hyphenation"),
    ("BOOL", "10.2196/preprints.85051", "W011",
     "JMIR preprint record of MedRAGent; same title with '(Preprint)' appended; W011 is the medRxiv version"),
    ("BOOL", "10.23970/ahrqepcwhitepapermachine2", "W046",
     "AHRQ report of the Adam et al. living rapid review and evidence map, same authors and project as the journal "
     "article W046; the screening experiment merged the same pair (its W053)"),
    ("OA", "10.1101/2025.06.09.25329285", "OA-N002",
     "medRxiv preprint of the Trials to Publications full-text study published in Trials (OA-N002); "
     "same abstract sentences"),
]
# Considered and not merged: OA 10.22541/au.169028985.56828301/v1 ("... A Simulation Study Protocol and
# Framework", 2023) and W003 (the 2025 Research Synthesis Methods simulation study): a protocol is a separate
# publication under the topic's rule S6, so it is graded on its own.


def index_original(topic):
    folder = EXP / TOPICS[topic][1]
    works = load_json(folder / "pool/works.json")
    grades = {r["work_id"]: r for r in csv.DictReader(open(folder / "judgements/judgements.csv", encoding="utf-8"))}
    idx = {}
    for wid, w in works.items():
        for m in w["member_records"] + [{"key": w.get("doi") or "", "title": w["title"]}]:
            k = m["key"]
            if k.startswith("10."):
                idx.setdefault(norm_doi(k), wid)
            for t in (ntitle(m["title"]), ntitle_ascii(m["title"])):
                if t:
                    idx.setdefault("title:" + t, wid)
    for k, wid in EXTRA_KEYS.get(topic, {}).items():
        idx[k] = wid
    for wid, w in EXTRA_WORKS.get(topic, {}).items():
        idx[w["doi"]] = wid
        idx["title:" + ntitle(w["title"])] = wid
    return works, grades, idx


def sol_abstracts(topic):
    works = load_json(SOL / TOPICS[topic][1] / "pool/works.json")
    idx = {}
    for w in works.values():
        if not w.get("abstract"):
            continue
        for m in w["member_records"]:
            if m["key"].startswith("10."):
                idx[norm_doi(m["key"])] = w["abstract"]
            idx["title:" + ntitle(m["title"])] = w["abstract"]
    return idx


def keys_of(item):
    ks = []
    if item.get("doi"):
        ks.append(norm_doi(item["doi"]))
    ks += ["title:" + ntitle(item["title"]), "title:" + ntitle_ascii(item["title"])]
    return ks


def main():
    POOL.mkdir(exist_ok=True)
    manual = {(t, k): (wid, why) for t, k, wid, why in MANUAL_MERGES}
    new_all, merges_md, near = [], ["# Merges", "", "Records joined to a work other than by identical DOI or title.", ""], []
    for topic in TOPICS:
        works, grades, idx = index_original(topic)
        sabs = sol_abstracts(topic)
        pool = {wid: {"title": w["title"], "doi": w.get("doi"), "year": w.get("year"), "origin": "original",
                      "grade_carried": int(grades[wid]["grade"]) if wid in grades else None, "found_by": {}}
                for wid, w in works.items()}
        for wid, w in EXTRA_WORKS.get(topic, {}).items():
            pool[wid] = {"title": w["title"], "doi": w["doi"], "year": None, "origin": "original (post hoc)",
                         "grade_carried": w["grade"], "note": w["note"], "found_by": {}}
        new_idx, n_new = {}, 0
        for run in RUN_ORDER:
            f = RUNS / f"{run}-{topic}.json"
            if not f.exists():
                continue
            for it in load_json(f)["items"]:
                ks = keys_of(it)
                wid = next((idx[k] for k in ks if k in idx), None) or next((new_idx[k] for k in ks if k in new_idx), None)
                mk = next((manual[(topic, k)] for k in ks if (topic, k) in manual), None)
                if mk:
                    wid = mk[0]
                    merges_md.append(f"- {topic}: `{ks[0]}` ({it['title']}) joined {wid}: {mk[1]}")
                if wid is None:
                    n_new += 1
                    wid = f"{topic}-N{n_new:03d}"
                    abstract = next((sabs[k] for k in ks if k in sabs), "")
                    pool[wid] = {"title": it["title"], "doi": it.get("doi"), "year": it.get("year"), "origin": "new",
                                 "grade_carried": None, "abstract": abstract,
                                 "abstract_source": "Sol pool works.json" if abstract else None, "found_by": {}}
                    # near-duplicate candidates against every work already in the pool
                    for owid, ow in pool.items():
                        if owid != wid:
                            r = difflib.SequenceMatcher(None, ntitle(it["title"]), ntitle(ow["title"])).ratio()
                            if r >= 0.75:
                                near.append((topic, wid, owid, round(r, 2), it["title"], ow["title"]))
                for k in ks:
                    new_idx.setdefault(k, wid) if wid.startswith(topic + "-N") else None
                pool[wid]["found_by"].setdefault(run, []).append(it["rank"])
        (POOL / f"{topic}_works.json").write_text(json.dumps(pool, ensure_ascii=False, indent=1), encoding="utf-8")
        new = {wid: w for wid, w in pool.items() if w["origin"] == "new"}
        new_all += [(topic, wid, w) for wid, w in new.items()]
        used = {wid for wid, w in pool.items() if w["found_by"]}
        print(f"{topic}: {len(used)} works in the Consensus lists, {len(new)} new "
              f"({sum(1 for w in new.values() if w['abstract'])} with Sol abstract)")
    (POOL / "new_works.json").write_text(json.dumps({wid: dict(w, topic=t) for t, wid, w in new_all},
                                                    ensure_ascii=False, indent=1), encoding="utf-8")
    rng = random.Random(20261211)
    blind = [(t, wid, w) for t, wid, w in new_all]
    rng.shuffle(blind)
    with open(POOL / "blind_new_works.csv", "w", newline="", encoding="utf-8") as fh:
        wr = csv.writer(fh)
        wr.writerow(["topic", "work_id", "title", "doi", "year", "has_abstract"])
        for t, wid, w in sorted(blind, key=lambda x: list(TOPICS).index(x[0])):
            wr.writerow([t, wid, w["title"], w["doi"] or "", w["year"] or "", "yes" if w["abstract"] else "no"])
    if len(merges_md) == 4:
        merges_md.append("None yet.")
    (POOL / "merges.md").write_text("\n".join(merges_md) + "\n", encoding="utf-8")
    for row in near:
        print("NEAR", *row, sep=" | ")


if __name__ == "__main__":
    main()
