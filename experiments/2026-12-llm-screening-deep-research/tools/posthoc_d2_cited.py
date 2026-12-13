"""POST HOC, not in the protocol. Score D2 as its ranked table followed by the papers the Consensus
report cites inline but leaves out of that table (in order of first citation), and compare with D1.

The pre-registered D2 list (protocol section 5.2, C5) is the ranked table only; this script does not
change runs/, pool/, judgements/ or analysis/metrics.csv. It writes analysis/POSTHOC_D2_CITED.md.

Two cited-only papers are not in the pool. They are handled here, after the main judgements were
committed and the metrics computed:
  10.1101/2024.06.01.24308323  "Prompting is all you need": treated as the preprint of W006 (Cao et al.),
                               same design (ten reviews, four review-question types, prompt templates);
                               the post hoc merge is a judgement made from quoted abstract passages.
  10.48550/arxiv.2604.27006    "Beyond Accuracy" (Hida et al., 2026): a new work, graded 2 post hoc from
                               the abstract passages quoted in the Consensus report.
"""
import csv
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
POSTHOC_MERGE = {"10.1101/2024.06.01.24308323": "W006"}
POSTHOC_NEW = {"10.48550/arxiv.2604.27006": ("P001", 2)}


def norm_title(t):
    return re.sub(r"[^a-z0-9]", "", (t or "").lower())


def main():
    works = json.loads((HERE / "pool" / "works.json").read_text(encoding="utf-8"))
    rows = list(csv.DictReader(open(HERE / "judgements" / "judgements.csv", encoding="utf-8")))
    grades = {r["work_id"]: int(r["grade"]) for r in rows}
    rules = {r["work_id"]: r["rule"] for r in rows}
    by_key = {}
    for wid, w in works.items():
        for m in w["member_records"]:
            by_key[m["key"]] = wid
            by_key["title:" + norm_title(m["title"])] = wid
    d2 = json.loads((HERE / "runs" / "D2.json").read_text(encoding="utf-8"))
    raw = json.loads((HERE / d2["parsed_from"][0]).read_text(encoding="utf-8"))
    cites = json.loads(raw["response_text"])["interactions"][0]["citations"]

    def work_of(doi, title):
        doi = (doi or "").lower()
        if doi in POSTHOC_MERGE:
            return POSTHOC_MERGE[doi]
        if doi in POSTHOC_NEW:
            wid, g = POSTHOC_NEW[doi]
            grades[wid] = g
            rules[wid] = "post hoc"
            return wid
        return by_key.get(doi) or by_key.get("title:" + norm_title(title))

    table = [work_of(i["doi"], i["title"]) for i in d2["items"]]
    table_dois = {i["doi"] for i in d2["items"]}
    cited_only = [c for c in sorted(cites, key=lambda c: c["n"]) if (c.get("doi") or "").lower() not in table_dois]
    extra = [(c, work_of(c.get("doi"), c["title"])) for c in cited_only]
    assert all(w for _, w in extra), "unmatched cited paper"

    def dedup(seq):
        out, seen = [], set()
        for w in seq:
            out.append(None if w in seen else w)
            seen.add(w)
        return out

    lists = {"D2 table (primary)": dedup(table), "D2 table + cited-only": dedup(table + [w for _, w in extra])}
    d1 = json.loads((HERE / "runs" / "D1.json").read_text(encoding="utf-8"))
    d1_seq = dedup([by_key.get(i["doi"]) or by_key.get("title:" + norm_title(i["title"])) for i in d1["items"]])
    lists = {"D1": d1_seq, **lists}
    rel = {w for w, g in grades.items() if g == 2}
    reviews = {w for w in rel if rules.get(w) in ("S5", "S10")}

    md = ["# POST HOC: Consensus cited papers outside its ranked table", "",
          "**Not in the protocol.** The pre-registered D2 list is the report's 30-row ranked table. The "
          f"report also cites {len(cites)} papers inline; {len(cited_only)} of them are not in the table. "
          "This analysis appends those papers to the table in order of first citation and rescores. "
          "The primary results in RESULTS.md are unchanged.", "",
          f"Relevant set: the pool's grade-2 works plus one new grade-2 work found only among the cited "
          f"papers, {len(rel)} in all.", "",
          "| List | Positions | Distinct works | Grade-2 works | Precision (whole list) | Relative recall | Reviews found |",
          "|---|---|---|---|---|---|---|"]
    for name, seq in lists.items():
        ws = [w for w in seq if w]
        r2 = sum(1 for w in ws if grades[w] == 2)
        md.append(f"| {name} | {len(seq)} | {len(ws)} | {r2} | {r2 / len(seq):.2f} | {r2 / len(rel):.2f} | "
                  f"{len(set(ws) & reviews)} of {len(reviews)} |")
    md += ["", "## The cited-only papers", "", "| Citation n | Work | Grade | In D1 | Title |", "|---|---|---|---|---|"]
    d1_set = {w for w in d1_seq if w}
    in_table = {w for w in table if w}
    for c, w in extra:
        note = " (version of a ranked-table entry)" if w in in_table else ""
        md.append(f"| {c['n']} | {w}{note} | {grades[w]} | {'yes' if w in d1_set else 'no'} | {c['title']} |")
    out = HERE / "analysis" / "POSTHOC_D2_CITED.md"
    out.write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main()
