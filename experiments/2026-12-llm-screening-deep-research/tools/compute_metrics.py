"""Compute the protocol's metrics (section 9) from runs/, pool/works.json and
judgements/judgements.csv. Writes analysis/metrics.csv and analysis/RESULTS.md.

Re-run after changing any grade:  python3 -I tools/compute_metrics.py
"""
import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
OUT = HERE / "analysis"
GAIN = {2: 3, 1: 1, 0: 0}
LABEL = {"D1": "Undermind deep search", "D2": "Consensus deep research (max effort)"}
CUTS = [10, 20, 30, 40, 50]


def load():
    works = json.loads((HERE / "pool" / "works.json").read_text(encoding="utf-8"))
    rows = list(csv.DictReader(open(HERE / "judgements" / "judgements.csv", encoding="utf-8")))
    grades = {r["work_id"]: int(r["grade"]) for r in rows}
    rules = {r["work_id"]: r["rule"] for r in rows}
    ranked = {}
    for wid, w in works.items():
        for run, ranks in w["found_by"].items():
            for r in ranks:
                ranked.setdefault(run, {})[r] = wid
    lists = {}
    for run, by_rank in ranked.items():
        seq, seen = [], set()
        for r in sorted(by_rank):
            wid = by_rank[r]
            seq.append(None if wid in seen else wid)  # later copies of a work score 0
            seen.add(wid)
        lists[run] = seq
    return works, grades, rules, lists


def metrics(seq, grades, k):
    top = (seq + [None] * k)[:k]
    rel2 = sum(1 for w in top if w and grades[w] == 2)
    rel1 = sum(1 for w in top if w and grades[w] >= 1)
    R2 = sum(1 for g in grades.values() if g == 2)
    R1 = sum(1 for g in grades.values() if g >= 1)
    dcg = sum(GAIN[grades[w]] / math.log2(i + 2) for i, w in enumerate(top) if w)
    ideal = sorted((GAIN[g] for g in grades.values()), reverse=True)[:k]
    idcg = sum(g / math.log2(i + 2) for i, g in enumerate(ideal))
    return {"P": rel2 / k, "R": rel2 / R2 if R2 else 0.0, "nDCG": dcg / idcg if idcg else 0.0,
            "P_len": rel1 / k, "R_len": rel1 / R1 if R1 else 0.0, "rel2": rel2}


def table(lists, grades, runs):
    rows = []
    for run in runs:
        n = len(lists[run])
        for k in sorted(set(CUTS + [n])):
            m = metrics(lists[run], grades, k)
            rows.append({"run": run, "label": LABEL[run], "list_length": n, "k": k,
                         **{key: round(v, 4) if isinstance(v, float) else v for key, v in m.items()}})
    return rows


def main():
    OUT.mkdir(exist_ok=True)
    works, grades, rules, lists = load()
    runs = [r for r in LABEL if r in lists]
    R2 = sum(1 for g in grades.values() if g == 2)
    R1 = sum(1 for g in grades.values() if g >= 1)
    rows = table(lists, grades, runs)
    with open(OUT / "metrics.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

    sets = {r: {w for w in lists[r] if w} for r in runs}
    rel = {w for w, g in grades.items() if g == 2}
    counts = {g: sum(1 for x in grades.values() if x == g) for g in (2, 1, 0)}

    md = ["# Results", "",
          f"Pool: {len(works)} works after deduplication: {counts[2]} at grade 2 (meet the inclusion "
          f"criterion), {counts[1]} at grade 1, {counts[0]} at grade 0. Judgements are provisional LLM "
          "judgements (see judgements/README.md).", "",
          "Strict measures count grade 2 only. P = precision; R = relative recall against the pool's "
          f"{R2} grade-2 works (the union of two runs, not all relevant literature); nDCG uses gains 3/1/0. "
          "Positions past the end of a list count as non-relevant, which penalises short lists.", "",
          "## Both runs at each cut-off", "",
          "| Run | List length | k | P@k | R@k | nDCG@k | Grade-2 works in top k | Lenient P@k |",
          "|---|---|---|---|---|---|---|---|"]
    for row in rows:
        md.append(f"| {row['run']} | {row['list_length']} | {row['k']} | {row['P']:.2f} | {row['R']:.2f} | "
                  f"{row['nDCG']:.3f} | {row['rel2']} | {row['P_len']:.2f} |")

    md += ["", "## Grade composition of each full list", "",
           "| Run | Works | Grade 2 | Grade 1 | Grade 0 | Duplicate positions |", "|---|---|---|---|---|---|"]
    for run in runs:
        ws = [w for w in lists[run] if w]
        md.append(f"| {run} | {len(ws)} | {sum(grades[w] == 2 for w in ws)} | {sum(grades[w] == 1 for w in ws)} | "
                  f"{sum(grades[w] == 0 for w in ws)} | {sum(1 for w in lists[run] if w is None)} |")

    if len(runs) == 2:
        a, b = runs
        jac = len(sets[a] & sets[b]) / len(sets[a] | sets[b])
        ra, rb = sets[a] & rel, sets[b] & rel
        jrel = len(ra & rb) / len(ra | rb) if ra | rb else 0
        md += ["", "## Overlap", "",
               f"- All works: {len(sets[a] & sets[b])} shared of {len(sets[a] | sets[b])} (Jaccard {jac:.2f}).",
               f"- Grade-2 works: {len(ra & rb)} found by both, {len(ra - rb)} by {a} only, "
               f"{len(rb - ra)} by {b} only (Jaccard {jrel:.2f}).", ""]
        for run, only in ((a, ra - rb), (b, rb - ra)):
            md.append(f"### Grade-2 works found only by {run} ({len(only)})")
            md.append("")
            ranks = {w: i for i, w in reversed(list(enumerate(lists[run], 1))) if w}
            for w in sorted(only, key=lambda x: ranks[x]):
                md.append(f"- rank {ranks[w]}: {w} {works[w]['title']} ({works[w]['year']})")
            md.append("")

    reviews = {w for w, g in grades.items() if g == 2 and rules[w] in ("S5", "S10")}
    primary = rel - reviews
    md += ["## Exploratory (post hoc, not in the protocol): reviews and primary studies", "",
           "Grade-2 works split into evidence syntheses (rule S5 or S10: systematic, scoping, rapid or "
           "meta-epidemiological reviews and meta-analyses) and primary empirical studies.", "",
           "| Run | Reviews found | Primary studies found |", "|---|---|---|"]
    for run in runs:
        md.append(f"| {run} | {len(sets[run] & reviews)} of {len(reviews)} | {len(sets[run] & primary)} of {len(primary)} |")
    md.append("")
    if len(runs) == 2:
        a, b = runs
        ranks_a = {w: i for i, w in reversed(list(enumerate(lists[a], 1))) if w}
        top_a = {w for w in lists[a][:len(lists[b])] if w}
        md += [f"{b}'s {len(lists[b])} works against {a}'s top {len(lists[b])}: {len(top_a & sets[b])} in common. "
               f"Ranks in {a} of the works both runs found: "
               + ", ".join(str(ranks_a[w]) for w in sorted(sets[a] & sets[b], key=lambda x: ranks_a[x])) + ".", ""]
    md += ["## Sensitivity (fixed in the protocol)", ""]
    s1 = [w for w, r in rules.items() if r == "S1"]
    alt = {w: (1 if rules[w] == "S1" and g == 2 else g) for w, g in grades.items()}
    md += [f"**S1. Multi-stage studies regraded 1** (a 'primary focus' reading, like the earlier experiment's "
           f"rule R1): {len(s1)} works carry rule S1; grade-2 works fall from {R2} to "
           f"{sum(1 for g in alt.values() if g == 2)}.", "",
           "| Run | k | P@k | R@k | nDCG@k | P@k (S1) | R@k (S1) | nDCG@k (S1) |", "|---|---|---|---|---|---|---|---|"]
    for run in runs:
        for k in sorted(set([20, 50, len(lists[run])])):
            x, y = metrics(lists[run], grades, k), metrics(lists[run], alt, k)
            md.append(f"| {run} | {k} | {x['P']:.2f} | {x['R']:.2f} | {x['nDCG']:.3f} | {y['P']:.2f} | "
                      f"{y['R']:.2f} | {y['nDCG']:.3f} |")

    d1 = json.loads((HERE / "runs" / "D1.json").read_text(encoding="utf-8"))
    summary = d1.get("summary_ranked_list_not_scored") or []
    if summary:
        key_to_work = {m["key"]: wid for wid, w in works.items() for m in w["member_records"]}
        by_key = {it["vendor_id"]: it for it in d1["items"]}
        seq, seen = [], set()
        for k in summary:
            it = by_key.get(k)
            if not it:
                continue
            wid = key_to_work.get(it["doi"]) or key_to_work.get(
                "title:" + "".join(c for c in it["title"].lower() if c.isalnum()))
            seq.append(None if wid in seen else wid)
            seen.add(wid)
        parts = []
        for k in sorted(set([10, 20, len(seq)])):
            m = metrics(seq, grades, k)
            parts.append(f"P@{k} {m['P']:.2f}, R@{k} {m['R']:.2f}, nDCG@{k} {m['nDCG']:.3f}")
        md += ["", f"**S2. D1 scored on the {len(seq)}-paper ranked list in Undermind's written summary** "
               f"instead of its score-ordered list of {len(d1['items'])}: " + "; ".join(parts) + ".", ""]
    else:
        md += ["", "**S2.** Undermind's written summary has no ranked list, so S2 could not be computed.", ""]
    (OUT / "RESULTS.md").write_text("\n".join(md), encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main()
