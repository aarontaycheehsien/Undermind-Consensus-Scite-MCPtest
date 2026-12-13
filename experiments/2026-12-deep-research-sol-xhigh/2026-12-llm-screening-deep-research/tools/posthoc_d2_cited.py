"""Reproduce the post-hoc screening comparison using this run's citations."""
import argparse
import csv
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
POSTHOC = HERE / "posthoc_cited"


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def doi_key(doi):
    return re.sub(r"^https?://(?:dx\.)?doi\.org/", "", (doi or "").strip().lower())


def title_key(title):
    return re.sub(r"[^a-z0-9]", "", (title or "").lower())


def mark_duplicates(ids):
    seen = set()
    positions = []
    for wid in ids:
        positions.append(None if wid in seen else wid)
        seen.add(wid)
    return positions


def read_inputs():
    works = read_json(HERE / "pool/works.json")
    d2 = read_json(HERE / "runs/D2.json")
    d1 = read_json(HERE / "runs/D1.json")
    raw = read_json(HERE / d2["parsed_from"][0])
    response = json.loads(raw["response_text"])["interactions"][0]
    return works, d1["items"], d2["items"], response


def work_lookup(works):
    by_key = {}
    for wid, work in works.items():
        for record in work["member_records"]:
            by_key[record["key"]] = wid
            by_key["title:" + title_key(record["title"])] = wid

    # The preprint and the journal report the same majority-voting MAP and WSS.
    by_key["10.1101/2025.08.11.25333429"] = by_key["10.1093/biomethods/bpag006"]

    def lookup(record):
        return by_key.get(doi_key(record.get("doi"))) or by_key.get("title:" + title_key(record["title"]))

    return lookup


def prepare(works, table, response):
    lookup = work_lookup(works)
    table_dois = {doi_key(row["doi"]) for row in table if row["doi"]}
    new, appendix = [], []
    for paper in sorted(response["citations"], key=lambda row: row["n"]):
        if doi_key(paper.get("doi")) in table_dois:
            continue
        wid = lookup(paper)
        if wid is None:
            wid = f"P{len(new) + 1:03d}"
            quotes = [item["quote"] for item in paper.get("snippets", [])
                      if f"[{item['marker']}]" in response["response"]]
            new.append({"work_id": wid, "title": paper["title"],
                        "doi": doi_key(paper.get("doi")), "quotes": quotes})
        appendix.append({"citation": paper["n"], "work_id": wid,
                         "title": paper["title"], "doi": doi_key(paper.get("doi"))})
    POSTHOC.mkdir(exist_ok=True)
    for filename, data in (("appended_citations.json", appendix), ("new_works.json", new)):
        (POSTHOC / filename).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return appendix, new


def read_grades(path):
    with path.open(encoding="utf-8", newline="") as source:
        return {row["work_id"]: (int(row["grade"]), row["rule"]) for row in csv.DictReader(source)}


def render(works, d1, table, response, appendix, new):
    lookup = work_lookup(works)
    grades = read_grades(HERE / "judgements/judgements.csv")
    added = read_grades(POSTHOC / "judgements.csv")
    if set(added) != {work["work_id"] for work in new}:
        raise ValueError("Supplementary judgements do not match the fresh supplemental works.")
    grades.update(added)
    d1_ids, d2_ids = [lookup(row) for row in d1], [lookup(row) for row in table]
    if any(wid is None for wid in d1_ids + d2_ids):
        raise ValueError("A primary ranked row was absent from the locked pool.")
    lists = {
        "D1": mark_duplicates(d1_ids),
        "D2 ranked table": mark_duplicates(d2_ids),
        "D2 ranked table plus cited-only": mark_duplicates(d2_ids + [r["work_id"] for r in appendix]),
    }
    relevant = {wid for wid, (grade, _) in grades.items() if grade == 2}
    reviews = {wid for wid in relevant if grades[wid][1] in ("S5", "S10")}
    new_relevant = sum(grade == 2 for grade, _ in added.values())
    md = [
        "# Screening post-hoc analysis of cited papers",
        "",
        f"The Consensus response cited {len(response['citations'])} papers and listed {len(table)} ranked table entries. "
        f"{len(appendix)} citations have a DOI absent from the table or lack a DOI. This analysis appends those citations in "
        "first-citation order. A second occurrence of the same work contributes zero gain.",
        "",
        f"The expanded pool adds {len(added)} works, including {new_relevant} at grade 2. Relative recall uses all "
        f"{len(relevant)} grade-2 works in the expanded pool. The primary files retain their original scope.",
        "",
        "| List | Positions | Distinct works | Grade 2 | Full precision | Relative recall | Reviews found |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for name, row in lists.items():
        unique = {w for w in row if w is not None}
        relevant_count = len(unique & relevant)
        md.append(f"| {name} | {len(row)} | {len(unique)} | {relevant_count} | "
                  f"{relevant_count / len(row):.3f} | {relevant_count / len(relevant):.3f} | "
                  f"{len(unique & reviews)} of {len(reviews)} |")
    md.extend(["", "## Appended citations", "",
               "| Citation | Work | Grade | In D1 | Version of a table work | Title |",
               "|---:|---|---:|---|---|---|"])
    for row in appendix:
        wid = row["work_id"]
        title = row["title"].replace("|", "\\|")
        md.append(f"| {row['citation']} | {wid} | {grades[wid][0]} | "
                  f"{'yes' if wid in d1_ids else 'no'} | {'yes' if wid in d2_ids else 'no'} | {title} |")
    out = HERE / "analysis/POSTHOC_D2_CITED.md"
    out.write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"Saved secondary results for {len(relevant)} grade-2 works to {out.name}.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prepare", action="store_true", help="Extract citations for separate grading")
    args = parser.parse_args()
    works, d1, d2, response = read_inputs()
    appendix, new = prepare(works, d2, response)
    if args.prepare:
        print(f"Found {len(appendix)} cited-only records, including {len(new)} works absent from the primary pool.")
    else:
        render(works, d1, d2, response, appendix, new)


if __name__ == "__main__":
    main()
