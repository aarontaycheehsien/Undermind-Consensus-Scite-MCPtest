"""Recompute pilot counts from coded call batches. Python 3, no dependencies."""
import json
from collections import Counter
from pathlib import Path

runs = json.loads(Path(__file__).with_name("runs.json").read_text(encoding="utf-8"))
targets = {"Consensus", "Scite", "Undermind"}
assert [r["task"] for r in runs] == list("ABCCBA")
assert len({r["run"] for r in runs}) == 6

def first(batches, allowed=None):
    for batch in batches:
        group = set(batch)
        if allowed is not None:
            group &= allowed
        if group:
            return "+".join(sorted(group))
    return "none"

choices = {}
any_use = Counter()
for run in runs:
    batches = run["search_batches"]
    assert isinstance(batches, list), "Resolve or explicitly exclude missing data"
    calls = [source for batch in batches for source in batch]
    used = set(calls)
    assert len(calls) - calls.count("Web") == len(run["academic_calls"])
    assert used <= targets | {"Web", "SciSpace"}
    choices[run["run"]] = first(batches, targets)
    print(run["run"], run["task"], "first overall", first(batches),
          "first target", choices[run["run"]], "all", sorted(used))
    any_use.update(used)
    any_use["other academic"] += bool(used - targets - {"Web"})
    any_use["web only"] += used == {"Web"}
    any_use["any search"] += bool(used)
    any_use["any target"] += bool(used & targets)
    any_use["multiple targets"] += len(used & targets) > 1
    any_use["autonomous research"] += run["deep_launch"]
print("Runs with each type of use")
for label in sorted(set(any_use) | targets | {"Web", "other academic"}):
    print(label, any_use[label], "/", len(runs))
print("Shared answer anchors", sorted(set.intersection(*(set(r["anchors"]) for r in runs))))
print("First target", dict(Counter(choices.values())))
for task in "ABC":
    pair = [choices[r["run"]] for r in runs if r["task"] == task]
    assert len(pair) == 2
    print(task, *pair, "same outcome" if pair[0] == pair[1] else "different outcomes")
lists = [set(r["anchors"]) for r in runs if r["task"] == "B"]
print("Shared in the two five-paper lists", len(lists[0] & lists[1]))
