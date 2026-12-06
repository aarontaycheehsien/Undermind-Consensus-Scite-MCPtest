"""Score every run, original and new, under the strict reading only.

Original runs (B1 to B7, D1, D2 of the 4 December experiment) are read from that
experiment's pool/works.json; the Scite variants from runs/. Grades: the original
judgements with W037 at grade 1, plus extra_judgements.csv `strict_grade`.
Recall counts every work graded 2 under this reading (27 from the original pool
plus those first found by the variants).

Usage: python tools/strict_all.py   (prints a table, writes analysis/strict_all.csv)
"""
import csv, json, math, sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from score import HERE, ORIG, GAIN, load, norm  # noqa: E402

ORIGINAL = [("B1", "Scite, Boolean (original)"), ("B2", "Scite, keywords"), ("B3", "Scite, question"),
            ("B4", "Consensus, Boolean"), ("B5", "Consensus, keywords"), ("B6", "Consensus, question"),
            ("B7", "Undermind, hypothetical abstract"), ("D1", "Undermind deep search"),
            ("D2", "Consensus deep research")]
VARIANTS = [("V1", "Scite V1: original terms, title or abstract"),
            ("V3", "Scite V3: wider vocabulary, title or abstract"),
            ("V4", "Scite V4: search concept in title, no review concept"),
            ("V2", "Scite V2: search concept in title"),
            ("V5", "Scite V5: V2 plus AI terms and title-only branch")]


def original_lists():
    works = json.loads((ORIG / "pool/works.json").read_text(encoding="utf-8"))
    ranked = {}
    for wid, w in works.items():
        for run, ranks in w["found_by"].items():
            for r in ranks:
                ranked.setdefault(run, {})[r] = wid
    return {run: [by[r] for r in sorted(by)] for run, by in ranked.items()}


def metrics(wids, grades, k):
    R2 = sum(1 for g in grades.values() if g == 2)
    ideal = sorted((GAIN[g] for g in grades.values()), reverse=True)[:k]
    idcg = sum(x / math.log2(i + 2) for i, x in enumerate(ideal))
    seen, rel2, dcg = set(), 0, 0.0
    for i, w in enumerate(wids[:k]):
        if w is None or w in seen:
            continue
        seen.add(w)
        g = grades[w]
        dcg += GAIN[g] / math.log2(i + 2)
        rel2 += g == 2
    return rel2 / k, rel2 / R2, dcg / idcg, rel2


def main():
    grades, doi2w = load("strict")
    lists = original_lists()
    for rid, _ in VARIANTS:
        dois = json.loads((HERE / "runs" / f"{rid}.json").read_text(encoding="utf-8"))["dois"]
        lists[rid] = [doi2w.get(norm(d)) for d in dois]
    R2 = sum(1 for g in grades.values() if g == 2)
    print(f"Strict reading: {R2} works graded 2\n")
    print("| Run | P@10 | P@20 | R@20 | nDCG@10 | nDCG@20 | grade-2 in top 20 |\n|---|---|---|---|---|---|---|")
    rows = []
    for rid, label in ORIGINAL + VARIANTS:
        p10, _, n10, _ = metrics(lists[rid], grades, 10)
        p20, r20, n20, c = metrics(lists[rid], grades, 20)
        print(f"| {label} | {p10:.2f} | {p20:.2f} | {r20:.2f} | {n10:.3f} | {n20:.3f} | {c} |")
        rows.append({"run": rid, "label": label, "P@10": round(p10, 3), "P@20": round(p20, 3), "R@20": round(r20, 3),
                     "nDCG@10": round(n10, 3), "nDCG@20": round(n20, 3), "grade2_top20": c})
    with open(HERE / "analysis/strict_all.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)


if __name__ == "__main__":
    main()
