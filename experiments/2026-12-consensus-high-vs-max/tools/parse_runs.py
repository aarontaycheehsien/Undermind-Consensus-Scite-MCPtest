"""Write one ranked list per run and list type to runs/<RUN>-<TOPIC>.json.

  H   new high-effort ranked table, from the first idle get_thread response without trace (raw/)
  Hc  H followed by the papers its report cites outside the table, in order of first citation
  A   max run A (Claude Opus 5.5, 10 Dec): the original experiment's committed runs/D2.json
  Ac  its runs/D2c.json; for screening (no committed D2c) the table followed by the cited-only
      papers parsed from the original raw response with the same rule
  B   max run B (GPT-6.2 Sol, 11 Dec): the Sol folder's runs/D2.json
  Bc  its runs/D2c.json; for screening, built from its raw response as for Ac
  Hlit, Hlitc  sensitivity for deviation 1: the frozen rule read literally, written only where it differs
Also saves each high-effort report and agent trace. Run: python3 -I tools/parse_runs.py
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import EXP, RAW, RUNS, SOL, TOPICS, load_json, norm_doi, ntitle, parse_interaction  # noqa: E402


def slim(items):
    return [{"rank": i["rank"], "title": i["title"], "doi": norm_doi(i.get("doi")), "year": i.get("year"),
             **({"citation_n": i["citation_n"]} if "citation_n" in i else {})} for i in items]


def high_responses():
    """topic -> (raw file, interaction) for the first idle read without trace; and trace reads."""
    first, trace = {}, {}
    for f in sorted(RAW.glob("*.json")):
        rec = load_json(f)
        if not rec["tool"].endswith("get_thread") or rec["is_error"]:
            continue
        d = json.loads(rec["response_text"])
        if d.get("status") != "idle":
            continue
        it = d["interactions"][0]
        topic = next((t for t, (_, _, p) in TOPICS.items() if it["input_message"].startswith(p)), None)
        if topic is None:
            continue
        if (rec["arguments"] or {}).get("include_trace"):
            trace.setdefault(topic, (f.name, it))
        else:
            first.setdefault(topic, (f.name, it))
    return first, trace


def cited_extension(table, raw_path):
    """Table items followed by cited-only papers parsed from a committed raw get_thread response."""
    rec = load_json(raw_path)
    text = rec["response_text"]
    it = json.loads(text)["interactions"][0]
    _, items_c, _, _ = parse_interaction(it)
    extra = [i for i in items_c if "citation_n" in i]
    in_table = {i["doi"] for i in table if i.get("doi")} | {ntitle(i["title"]) for i in table}
    extra = [i for i in extra if i["doi"] not in in_table and ntitle(i["title"]) not in in_table]
    return table + [dict(i, rank=len(table) + j) for j, i in enumerate(extra, 1)]


def write(run, topic, items, source, how, meta=None):
    out = {"run": run, "topic": topic, "source": source, "ranking_used": how, "n_items": len(items),
           **({"consensus_reported": meta} if meta else {}), "items": slim(items)}
    (RUNS / f"{run}-{topic}.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    return len(items)


def main():
    RUNS.mkdir(exist_ok=True)
    first, trace = high_responses()
    for topic, (label, folder, _) in TOPICS.items():
        orig, sol = EXP / folder, SOL / folder
        for run, base in (("A", orig), ("B", sol)):
            d2 = load_json(base / "runs/D2.json")
            n = write(run, topic, d2["items"], f"{base.relative_to(EXP)}/runs/D2.json", d2.get("ranking_used"),
                      d2.get("consensus_reported"))
            if (base / "runs/D2c.json").exists():
                c = load_json(base / "runs/D2c.json")["items"]
                src = f"{base.relative_to(EXP)}/runs/D2c.json"
            else:
                c = cited_extension(d2["items"], base / d2["parsed_from"][0])
                src = f"table from runs/D2.json, cited-only papers parsed from {base.relative_to(EXP)}/{d2['parsed_from'][0]}"
            nc = write(run + "c", topic, c, src, "table, then cited-only papers in order of first citation")
            print(f"{topic} {run}: table {n}, with cited-only {nc}")
        if topic not in first:
            print(f"{topic} H: no idle response yet")
            continue
        name, it = first[topic]
        items, items_c, how, meta = parse_interaction(it)
        n = write("H", topic, items, f"raw/{name}", how, meta)
        nc = write("Hc", topic, items_c, f"raw/{name}", "table, then cited-only papers in order of first citation")
        (RUNS / f"H-{topic}_consensus_report.md").write_text(it["response"], encoding="utf-8")
        if topic in trace:
            tr = trace[topic][1].get("agent_trace")
            (RUNS / f"H-{topic}_agent_trace.txt").write_text(
                tr if isinstance(tr, str) else json.dumps(tr, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"{topic} H: table {n}, with cited-only {nc}; {how}; {meta}")
        # Sensitivity for deviation 1: the frozen rule read literally
        lit, lit_c, how_lit, _ = parse_interaction(it, strict=True)
        if [i["title"] for i in lit] != [i["title"] for i in items]:
            write("Hlit", topic, lit, f"raw/{name}", "SENSITIVITY (deviation 1): " + how_lit, meta)
            write("Hlitc", topic, lit_c, f"raw/{name}", "SENSITIVITY: literal table, then cited-only papers")
            print(f"{topic} Hlit: table {len(lit)}, with cited-only {len(lit_c)}; {how_lit}")


if __name__ == "__main__":
    main()
