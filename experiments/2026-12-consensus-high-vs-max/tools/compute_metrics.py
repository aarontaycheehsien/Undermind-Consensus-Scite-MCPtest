"""Metrics for protocol section 8 and the classification of section 9.

Grades: original works keep their carried-forward grade; new works take judgements/judgements.csv.
Writes analysis/metrics.csv, analysis/overlap.csv and analysis/RESULTS.md.
Run: python3 -I tools/compute_metrics.py
"""
import csv
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import HERE, POOL, RUNS, TOPICS, load_json  # noqa: E402

GAIN = {2: 3, 1: 1, 0: 0}
LISTS = [("A", "max run A (Opus, 10 Dec)"), ("B", "max run B (Sol, 11 Dec)"), ("H", "high (this run)")]
OUT = HERE / "analysis"


def grades_for(topic, pool):
    new = {}
    jf = HERE / "judgements/judgements.csv"
    if jf.exists():
        new = {r["work_id"]: int(r["grade"]) for r in csv.DictReader(open(jf, encoding="utf-8"))}
    g = {}
    for wid, w in pool.items():
        if w["grade_carried"] is not None:
            g[wid] = w["grade_carried"]
        elif wid in new:
            g[wid] = new[wid]
    return g


def ranked(topic, run, pool):
    by_rank = {}
    for wid, w in pool.items():
        for r in w["found_by"].get(run, []):
            by_rank[r] = wid
    seq, seen = [], set()
    for r in sorted(by_rank):
        wid = by_rank[r]
        seq.append(None if wid in seen else wid)  # later copies of a work score 0
        seen.add(wid)
    return seq


def at_k(seq, g, k, R, ideal):
    top = (seq + [None] * k)[:k]
    rel = sum(1 for w in top if w and g.get(w) == 2)
    dcg = sum(GAIN[g[w]] / math.log2(i + 2) for i, w in enumerate(top) if w and w in g)
    idcg = sum(v / math.log2(i + 2) for i, v in enumerate(ideal[:k]))
    return rel / k, (rel / R if R else 0), (dcg / idcg if idcg else 0), rel


def main():
    OUT.mkdir(exist_ok=True)
    rows, ov_rows, md = [], [], []
    times = load_json(HERE / "analysis/times.json") if (HERE / "analysis/times.json").exists() else {}
    for topic, (label, _, _) in TOPICS.items():
        pool = load_json(POOL / f"{topic}_works.json")
        g = grades_for(topic, pool)
        missing = [wid for wid, w in pool.items() if w["found_by"] and wid not in g]
        if missing:
            print(f"{topic}: {len(missing)} works without a grade; metrics not computed")
            continue
        R = sum(1 for v in g.values() if v == 2)
        ideal = sorted((GAIN[v] for v in g.values()), reverse=True)
        sets = {}
        for suffix, kind in (("", "table"), ("c", "table + cited-only")):
            for run, rlabel in LISTS:
                f = RUNS / f"{run}{suffix}-{topic}.json"
                if not f.exists():
                    continue
                seq = ranked(topic, run + suffix, pool)
                sets[run + suffix] = {w for w in seq if w and g[w] == 2}
                full = at_k(seq, g, len(seq), R, ideal)
                row = {"topic": topic, "run": run, "list": kind, "list_length": len(seq),
                       "grade2_found": full[3], "grade1_found": sum(1 for w in seq if w and g[w] == 1),
                       "grade0_found": sum(1 for w in seq if w and g[w] == 0),
                       "duplicate_positions": sum(1 for w in seq if w is None),
                       "precision_full": round(full[0], 3), "relative_recall": round(full[1], 3),
                       "grade2_in_pool": R}
                for k in (10, 20):
                    p, r, n, _ = at_k(seq, g, k, R, ideal)
                    row[f"P@{k}"], row[f"nDCG@{k}"] = round(p, 3), round(n, 3)
                rows.append(row)
        for suffix in ("", "c"):
            a, b, h = (sets.get(x + suffix, set()) for x in ("A", "B", "H"))
            def jac(x, y):
                return round(len(x & y) / len(x | y), 3) if x | y else None
            lo, hi = min(len(a), len(b)), max(len(a), len(b))
            gap = hi - lo
            cls = None
            if h or (RUNS / f"H{suffix}-{topic}.json").exists():
                cls = "within" if lo - gap <= len(h) <= hi + gap else ("below" if len(h) < lo - gap else "above")
            ov_rows.append({"topic": topic, "list": "table" if not suffix else "table + cited-only",
                            "A_grade2": len(a), "B_grade2": len(b), "H_grade2": len(h),
                            "jaccard_A_B": jac(a, b), "jaccard_H_A": jac(h, a), "jaccard_H_B": jac(h, b),
                            "H_only_vs_both_max": len(h - a - b), "max_union_missed_by_H": len((a | b) - h),
                            "found_by_both_max_missed_by_H": len((a & b) - h),
                            "max_union": len(a | b), "all_three_union": len(a | b | h),
                            "band": f"{lo - gap} to {hi + gap}", "classification": cls})
    with open(OUT / "metrics.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    with open(OUT / "overlap.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(ov_rows[0])); w.writeheader(); w.writerows(ov_rows)
    print(json.dumps(rows, indent=0)[:200])
    return rows, ov_rows, times


if __name__ == "__main__":
    main()
