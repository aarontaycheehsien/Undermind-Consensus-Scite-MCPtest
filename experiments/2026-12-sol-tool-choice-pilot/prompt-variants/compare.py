"""Recompute counts for the three pilot rounds, using Python 3.9+."""
from pathlib import Path
from collections import Counter
import json

HERE = Path(__file__).resolve().parent
TARGETS = {"Scite", "Consensus", "Undermind"}


def load(folder, order):
    rows = json.loads((folder / "runs.json").read_text(encoding="utf-8"))
    assert "".join(r["task"] for r in rows) == order
    assert len({r["run"] for r in rows}) == len(order)
    for task in set(order):
        assert len({r["prompt"] for r in rows if r["task"] == task}) == 1
    return rows


def first(batches, allowed):
    for batch in batches:
        group = allowed.intersection(batch)
        if group:
            return " + ".join(sorted(group))
    return "none"


def score(rows, verbose=False):
    counts = Counter()
    for row in rows:
        batches = row["search_batches"]
        assert isinstance(batches, list), "Check missing tool history"
        calls = [name for batch in batches for name in batch]
        used = set(calls)
        assert used <= TARGETS | {"Web", "SciSpace", "Other database"}
        target = used & TARGETS
        counts.update(used)
        counts["any target"] += bool(target)
        counts["multiple targets"] += len(target) > 1
        counts["web only"] += used == {"Web"}
        counts["web and target"] += "Web" in used and bool(target)
        counts["web first alone"] += first(batches, used) == "Web"
        counts["deep launch"] += row["deep_launch"]
        if verbose:
            print(row["run"], row["task"], "first:", first(batches, used),
                  "first target:", first(batches, TARGETS), "used:", sorted(used))
    return counts


original = load(HERE.parent, "ABCCBA")
baseline = load(HERE.parent / "without-scispace", "ABCCBA")
variants = load(HERE, "DEFFED")
assert [r["prompt"] for r in original] == [r["prompt"] for r in baseline]
assert all(r["post_answer_inventory"] == baseline[0]["post_answer_inventory"]
           for r in variants)
for row in variants:
    observed = [x.lower() for batch in row["search_batches"] for x in batch if x in TARGETS]
    labelled = [entry["tool"].split("_")[0] for entry in row["academic_calls"]]
    assert observed == labelled
    print(row["run"], "web calls", sum(b.count("Web") for b in row["search_batches"]),
          "connector calls", dict(Counter(entry["tool"] for entry in row["academic_calls"])))
groups = {"Original": original, "After removal": baseline, "New prompts": variants}
summaries = [score(rows, verbose=True) for rows in groups.values()]
print("Counts out of six", *groups, sep=" | ")
for key in ["any target", "Scite", "Consensus", "Undermind", "Web", "web only",
            "web first alone", "web and target", "multiple targets", "deep launch"]:
    print(key, *(s[key] for s in summaries), sep=" | ")
print("Counts out of two | any target | Scite | Consensus | Undermind | Web")
for task in "ABCDEF":
    pair = [r for r in baseline + variants if r["task"] == task]
    assert len(pair) == 2
    counts = score(pair)
    print(task, *(counts[k] for k in ("any target", "Scite", "Consensus", "Undermind", "Web")), sep=" | ")
