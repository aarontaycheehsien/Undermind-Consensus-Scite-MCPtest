"""Score Scite query variants against the original experiment's judgements.

Each runs/<ID>.json holds {"label", "query", "total", "dois": [ranked DOIs]}.
DOIs map to works through the original experiment's pool/works.json (published DOI
or any member-record DOI); other DOIs take their grade from extra_judgements.csv,
where the `work` column merges versions. Later copies of a work score 0, as in the
original protocol. A DOI with no grade anywhere is reported as unjudged and scored 0.

Two readings:
  primary  original grades, plus extra_judgements.csv `grade`
  strict   studies that use an LLM to find literature (not to write a search
           strategy) drop to grade 1: `strict_grade` for new works, and W037 in
           the original pool, the precedent the primary reading follows.

Recall denominator: every distinct grade-2 work known under that reading (the
original 28 plus grade-2 works first found here).

Usage: python tools/score.py   (writes analysis/metrics.csv and prints tables)
"""
import csv, json, math, re
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
ORIG = HERE.parent / "2026-12-mcp-query-formulation"
GAIN = {2: 3, 1: 1, 0: 0}
STRICT_POOL_OVERRIDES = {"W037": 1}
ORDER = ["B1", "B1r", "V1", "V3", "V4", "V2", "V5"]


def norm(d):
    return re.sub(r"^https?://(dx\.)?doi\.org/", "", (d or "").strip().lower())


def load(reading):
    works = json.loads((ORIG / "pool/works.json").read_text(encoding="utf-8"))
    grades = {r["work_id"]: int(r["grade"]) for r in csv.DictReader(open(ORIG / "judgements/judgements.csv", encoding="utf-8"))}
    if reading == "strict":
        grades.update(STRICT_POOL_OVERRIDES)
    doi2w = {}
    for wid, w in works.items():
        for d in [w.get("doi")] + [m.get("key") for m in w.get("member_records", [])]:
            if d and "/" in d:
                doi2w[norm(d)] = wid
    for r in csv.DictReader(open(HERE / "extra_judgements.csv", encoding="utf-8")):
        wid = r["work"] or norm(r["doi"])
        doi2w[norm(r["doi"])] = wid
        if wid not in grades:
            grades[wid] = int(r["strict_grade" if reading == "strict" else "grade"])
    return grades, doi2w


def score(dois, grades, doi2w, k):
    R2 = sum(1 for g in grades.values() if g == 2)
    ideal = sorted((GAIN[g] for g in grades.values()), reverse=True)[:k]
    idcg = sum(g / math.log2(i + 2) for i, g in enumerate(ideal))
    seen, rel2, rel1, dcg, unjudged = set(), 0, 0, 0.0, []
    for i, d in enumerate(dois[:k]):
        d = norm(d)
        if d not in doi2w:
            unjudged.append(d); continue
        wid = doi2w[d]
        if wid in seen:
            continue
        seen.add(wid)
        g = grades[wid]
        dcg += GAIN[g] / math.log2(i + 2)
        rel2 += g == 2
        rel1 += g >= 1
    return {"P@k": rel2 / k, "R@k": rel2 / R2, "nDCG@k": dcg / idcg, "grade2": rel2,
            "grade1+": rel1, "distinct": len(seen), "unjudged": unjudged, "R2": R2}


def main():
    runs = {f.stem: json.loads(f.read_text(encoding="utf-8")) for f in (HERE / "runs").glob("*.json")}
    out = []
    for reading in ("primary", "strict"):
        grades, doi2w = load(reading)
        print(f"\n## {reading} reading (known grade-2 works: {sum(1 for g in grades.values() if g == 2)})")
        print(f"{'run':4} {'hits':>5} {'P@20':>5} {'R@20':>5} {'nDCG@20':>7} {'g2':>3} {'g1+':>4} {'distinct':>8} {'unjudged':>8}")
        for rid in [r for r in ORDER if r in runs]:
            m = score(runs[rid]["dois"], grades, doi2w, 20)
            print(f"{rid:4} {runs[rid]['total']:>5} {m['P@k']:5.2f} {m['R@k']:5.2f} {m['nDCG@k']:7.3f} {m['grade2']:3} {m['grade1+']:4} {m['distinct']:8} {len(m['unjudged']):8}")
            out.append({"reading": reading, "run": rid, "hits": runs[rid]["total"], "k": 20,
                        **{x: (round(v, 3) if isinstance(v, float) else v) for x, v in m.items() if x != "unjudged"},
                        "unjudged": len(m["unjudged"])})
        if "V2" in runs:
            n = len(runs["V2"]["dois"])
            m = score(runs["V2"]["dois"], grades, doi2w, n)
            print(f"V2 complete result set ({n} records): {m['grade2']} grade-2 works, {m['grade1+']} grade 1 or 2, {m['distinct']} distinct works, R = {m['R@k']:.2f}")
            out.append({"reading": reading, "run": "V2", "hits": runs["V2"]["total"], "k": n,
                        **{x: (round(v, 3) if isinstance(v, float) else v) for x, v in m.items() if x != "unjudged"},
                        "unjudged": len(m["unjudged"])})
    (HERE / "analysis").mkdir(exist_ok=True)
    with open(HERE / "analysis/metrics.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)


if __name__ == "__main__":
    main()
