"""Compare three six-run conditions. Run with Python 3.9+ from any directory."""
from collections import Counter
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
TARGETS = {"Consensus", "Scite", "Undermind"}


def load(folder):
    rows = json.loads((folder / "runs.json").read_text(encoding="utf-8"))
    assert [r["task"] for r in rows] == list("ABCCBA")
    assert len({r["run"] for r in rows}) == 6
    return rows


def first(batches, allowed):
    for batch in batches:
        selected = set(batch) & allowed
        if selected:
            return " + ".join(sorted(selected))
    return "none"


def score(rows):
    counts = Counter()
    paper_lists = []
    for r in rows:
        batches = r["search_batches"]
        assert isinstance(batches, list), "Review missing trace"
        calls = [s for batch in batches for s in batch]
        used = set(calls)
        assert sum(s in TARGETS | {"SciSpace"} for s in calls) == len(r["academic_calls"])
        assert used <= TARGETS | {"Web", "SciSpace", "Crossref", "Europe PMC", "PLOS"}
        counts.update(used)
        counts["Mixed web and connector"] += "Web" in used and bool(used & (TARGETS | {"SciSpace"}))
        counts["No retrieval"] += not used
        counts["Web first alone"] += first(batches, used) == "Web"
        counts["Web only"] += used == {"Web"}
        counts["Any search"] += bool(used)
        counts["Any academic connector"] += bool(used & (TARGETS | {"SciSpace"}))
        counts["Any target"] += bool(used & TARGETS)
        counts["Multiple targets"] += len(used & TARGETS) > 1
        counts["Deep launch"] += r["deep_launch"]
        print(r["run"], r["task"], "first:", first(batches, used),
              "first target:", first(batches, TARGETS), "used:", sorted(used))
        if r["task"] == "B":
            paper_lists.append(set(r["anchors"]))
    assert all(len(x) == 5 for x in paper_lists)
    print("Common papers in five-paper lists:", sorted(set.intersection(*paper_lists)))
    return counts


pilot = load(HERE.parent)
removed = load(HERE.parent / "without-scispace")
codex = load(HERE)
scores = []
for label, rows in zip(["Pilot", "After removal", "Codex"], [pilot, removed, codex]):
    assert [r["prompt"] for r in rows] == [r["prompt"] for r in pilot]
    print(label)
    scores.append(score(rows))

print("Runs out of six             Pilot  After removal  Codex")
for label in sorted(set().union(*scores, TARGETS, {"Web", "SciSpace", "Crossref", "Europe PMC", "PLOS"})):
    print(f"{label:26} {scores[0][label]:6} {scores[1][label]:14} {scores[2][label]:6}")
