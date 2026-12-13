"""Re-score WTP after splitting two doubtful cross-publication merge groups."""
import ast
import csv
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


HERE = Path(__file__).resolve().parent.parent
OUTPUT = HERE / "analysis"
PORTUGAL_DOI = "10.1177/0961000611411708"
IRAN_DOI = "10.30484/nastinfo.2019.2279"
BILINGUAL_REPORTS = (
    "The Impact of Electronic Information Resources in Portuguese Academic Libraries",
    "O impacto das fontes eletrónicas de informação e o caso b-on - Biblioteca Conhecimento Online nas bibliotecas académicas portuguesas",
)


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def read_csv(path):
    with path.open(encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def write_csv(path, rows):
    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def group_by_doi(works, doi):
    return next(work for work in works.values()
                if any(record["key"] == doi for record in work["member_records"]))


def alternate_builder(works):
    source = (HERE / "tools/build_pool.py").read_text(encoding="utf-8")
    node = next(entry for entry in ast.parse(source).body
                if isinstance(entry, ast.Assign) and ast.unparse(entry.targets[0]) == "MANUAL_MERGES")
    original = ast.literal_eval(node.value)
    groups = [group_by_doi(works, doi) for doi in (PORTUGAL_DOI, IRAN_DOI)]
    keys = [{record["key"] for record in group["member_records"]} for group in groups]
    contrast = [(a, b, reason) for a, b, reason in original
                if not any({a, b} <= members for members in keys)]
    bilingual = [next(record["key"] for record in groups[0]["member_records"]
                       if record["title"] == title) for title in BILINGUAL_REPORTS]
    contrast.append((*bilingual, "English and Portuguese versions of the same final-results presentation."))
    changed_keys = set().union(*keys)
    return source.replace(ast.get_source_segment(source, node.value), repr(contrast), 1), changed_keys


def transfer_grade_rows(works, decisions, alternate):
    by_key = {record["key"]: wid for wid, work in works.items() for record in work["member_records"]}
    output = []
    for wid, work in alternate.items():
        original_ids = {by_key[record["key"]] for record in work["member_records"]}
        if len(original_ids) != 1:
            raise ValueError(f"An alternate work crosses primary work groups: {wid}")
        parent = original_ids.pop()
        output.append({**decisions[parent], "work_id": wid})
    return output


def full_metrics(rows):
    return {r["run"]: r for r in rows if r["k"] == r["list_length"]}


def main():
    works = read_json(HERE / "pool/works.json")
    grades = {row["work_id"]: row for row in read_csv(HERE / "judgements/judgements.csv")}
    original_metrics = full_metrics(read_csv(OUTPUT / "metrics.csv"))
    builder, changed_keys = alternate_builder(works)
    with tempfile.TemporaryDirectory() as folder:
        temp = Path(folder)
        for subfolder in ("tools", "runs", "pool", "judgements", "analysis"):
            (temp / subfolder).mkdir()
        for run in (HERE / "runs").glob("D*.json"):
            shutil.copyfile(run, temp / "runs" / run.name)
        shutil.copyfile(HERE / "pool/supplementary_evidence.json", temp / "pool/supplementary_evidence.json")
        shutil.copyfile(HERE / "tools/compute_metrics.py", temp / "tools/compute_metrics.py")
        (temp / "tools/build_pool.py").write_text(builder, encoding="utf-8")
        subprocess.run([sys.executable, "-I", "tools/build_pool.py"], cwd=temp,
                       check=True, stdout=subprocess.DEVNULL)
        alternate = read_json(temp / "pool/works.json")
        split_grades = transfer_grade_rows(works, grades, alternate)
        write_csv(temp / "judgements/judgements.csv", split_grades)
        subprocess.run([sys.executable, "-I", "tools/compute_metrics.py"], cwd=temp,
                       check=True, stdout=subprocess.DEVNULL)
        shutil.copyfile(temp / "analysis/metrics.csv", OUTPUT / "publication_level_metrics.csv")
        alternate_metrics = full_metrics(read_csv(temp / "analysis/metrics.csv"))

    strict_original = sum(grade["grade"] == "2" for grade in grades.values())
    strict_alternate = sum(grade["grade"] == "2" for grade in split_grades)
    split_rows = {row["work_id"]: row for row in split_grades}
    methods = {
        "Measuring the economic value of the electronic scientific information services in Portuguese academic libraries":
            "The journal abstract names the academic b-on user population and a stated WTP measure.",
        "O impacto das fontes electrónicas de informação no ensino superior em Portugal: uma contribuição para a sua análise no contexto das bibliotecas":
            "The thesis quotations report a contingent valuation and a relationship between demand and price.",
        "The Impact of Electronic Information Resources in Portuguese Academic Libraries":
            "Both bilingual abstracts report contingent-valuation procedures and WTP determinants for academic b-on users.",
        "O impacto das fontes eletrónicas de informação e o caso b-on - Biblioteca Conhecimento Online nas bibliotecas académicas portuguesas":
            "Both bilingual abstracts report contingent-valuation procedures and WTP determinants for academic b-on users.",
        "برآورد ارزش پولی خدمات کتابخانههای دانشگاهی ایران و تعیین عوامل مؤثر بر تمایل به پرداخت کاربران":
            "The article reports academic users' WTP determinants and total monetary value.",
        "مقایسه کاربرد روشهای اقتصاد سنجی در ارزشگذاری اقتصادی خدمات کتابخانهها":
            "The paper reports the 854-user survey and income elasticity for WTP acceptance. The linked survey identifies the university setting.",
        "Analysis of Factors that Influence Users’ Willingness to Pay for the Services of Iranian Academic Libraries by Using the Contingent Valuation Method":
            "The English report names Iranian academic users and independently reports WTP factors.",
    }
    md = [
        "# WTP sensitivity to publication-level grouping",
        "",
        "This alternative retains exact DOI and normalised-title links, the bilingual b-on final-results presentation, "
        "and the established b-on determinant and Kinnucan version links. It separates the b-on journal article, thesis "
        "and final-results presentation, along with the Iranian general valuation article, econometric comparison and "
        "English report. The primary scores and grades were kept as originally locked.",
        "",
        f"The pool changes from {len(works)} to {len(alternate)} works. The strict set changes from {strict_original} "
        f"to {strict_alternate}. The affected publications inherit their locked grade because each provides eligible "
        "evidence. The ranks and cutoff definitions are unchanged.",
        "",
        "| Run | Primary strict hits | Alternate strict hits | Primary full P / R / nDCG | Alternate full P / R / nDCG |",
        "|---|---:|---:|---|---|",
    ]
    def triplet(row):
        return " / ".join(f"{float(row[field]):.3f}" for field in ("P", "R", "nDCG"))
    for run, original in original_metrics.items():
        updated = alternate_metrics[run]
        md.append(f"| {run} | {original['rel2']} | {updated['rel2']} | {triplet(original)} | {triplet(updated)} |")
    md += ["", "## Evidence for split publications", "", "| Publication | Grade | Basis |", "|---|---:|---|"]
    for wid, work in alternate.items():
        if any(record["key"] in changed_keys for record in work["member_records"]):
            basis = methods[work["title"]]
            md.append(f"| {work['title']} | {split_rows[wid]['grade']} | {basis} |")
    (OUTPUT / "PUBLICATION_LEVEL_SENSITIVITY.md").write_text("\n".join(md) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
