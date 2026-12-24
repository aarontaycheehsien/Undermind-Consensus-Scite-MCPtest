"""Compare the two six-run conditions. Run with Python 3.9+ from any directory."""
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
        assert len(calls) - calls.count("Web") == len(r["academic_calls"])
        assert used <= TARGETS | {"Web", "SciSpace"}
        counts.update(used)
        counts["Web first alone"] += first(batches, used) == "Web"
        counts["Web only"] += used == {"Web"}
        counts["Any search"] += bool(used)
        counts["Any academic connector"] += bool(used - {"Web"})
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


before, after = load(HERE.parent), load(HERE)
assert [r["prompt"] for r in before] == [r["prompt"] for r in after]
for r in after:
    assert r["post_answer_inventory"] == {
        "Consensus": 26, "Scite": 50, "Undermind": 30, "SciSpace": 0,
        "Altmetric": 0, "Inciteful": 0, "Wiley Scholar Gateway": 0}
old, new = score(before), score(after)
print("Runs out of six in each condition")
for label in sorted(set(old) | set(new) | TARGETS | {"Web", "SciSpace"}):
    print(f"{label:26} {old[label]} -> {new[label]}")
