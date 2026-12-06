"""Compare the Scite variants with the original experiment's best Undermind and
Consensus basic runs on P@10, P@20, R@20, nDCG@10 and nDCG@20.

Undermind (B7) and Consensus (B6) figures are read from the original
experiment's analysis/metrics.csv. Scite variants are scored with score.py.
R@20 counts only the original 28 grade-2 works, so it matches the original
figures; P and nDCG use every grade known under the chosen reading.

Usage: python tools/compare.py   (prints both readings, writes analysis/comparison.csv)
"""
import csv, json, sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from score import HERE, ORIG, load, norm, score  # noqa: E402

VARIANTS = [
    ("B1", "Scite, original Boolean (4 Dec)"),
    ("B1r", "Scite, original Boolean rerun (6 Dec)"),
    ("V1", "Scite V1: original terms, title or abstract only"),
    ("V3", "Scite V3: wider vocabulary, title or abstract"),
    ("V4", "Scite V4: search concept in title, no systematic-review concept"),
    ("V2", "Scite V2: search concept in title (recommended)"),
    ("V5", "Scite V5: V2 plus AI terms and a title-only branch"),
]
ORIGINAL = [("B7", "Undermind, hypothetical abstract"), ("B6", "Consensus, natural-language question")]


def original_rows():
    m = {}
    for r in csv.DictReader(open(ORIG / "analysis/metrics.csv", encoding="utf-8")):
        m[(r["run"], int(r["k"]))] = r
    for rid, label in ORIGINAL:
        a, b = m[(rid, 10)], m[(rid, 20)]
        yield {"run": rid, "label": label, "P@10": float(a["P"]), "P@20": float(b["P"]),
               "R@20": float(b["R"]), "nDCG@10": float(a["nDCG"]), "nDCG@20": float(b["nDCG"])}


def main():
    g0 = {r["work_id"]: int(r["grade"]) for r in csv.DictReader(open(ORIG / "judgements/judgements.csv", encoding="utf-8"))}
    orig2 = {w for w, g in g0.items() if g == 2}
    out = []
    for reading in ("primary", "strict"):
        grades, doi2w = load(reading)
        rows = list(original_rows())
        for rid, label in VARIANTS:
            dois = json.loads((HERE / "runs" / f"{rid}.json").read_text(encoding="utf-8"))["dois"]
            m10, m20 = score(dois, grades, doi2w, 10), score(dois, grades, doi2w, 20)
            found = {doi2w.get(norm(d)) for d in dois[:20]} & orig2
            rows.append({"run": rid, "label": label, "P@10": m10["P@k"], "P@20": m20["P@k"],
                         "R@20": len(found) / len(orig2), "nDCG@10": m10["nDCG@k"], "nDCG@20": m20["nDCG@k"]})
        print(f"\n{reading} reading\n")
        print("| Run | P@10 | P@20 | R@20 | nDCG@10 | nDCG@20 |\n|---|---|---|---|---|---|")
        for r in rows:
            print(f"| {r['label']} | {r['P@10']:.2f} | {r['P@20']:.2f} | {r['R@20']:.2f} | {r['nDCG@10']:.3f} | {r['nDCG@20']:.3f} |")
            out.append({"reading": reading, **{k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items()}})
    with open(HERE / "analysis/comparison.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)


if __name__ == "__main__":
    main()
