"""Run in a checkout with Python 3.9 or later. No network access required."""
import json
from collections import Counter
from pathlib import Path

rows = json.loads(Path(__file__).with_name('runs.json').read_text(encoding='utf-8'))
assert ''.join(r['task'] for r in rows) == 'ABCDDCBA'
assert len({r['run'] for r in rows}) == 8
targets = {'consensus', 'scite', 'undermind'}
scores = {t: Counter() for t in 'ABCD'}
for row in rows:
    task = row['task']
    assert all(r['prompt'] == row['prompt'] for r in rows if r['task'] == task)
    batches = row['batches']
    assert isinstance(batches, list), 'Missing history'
    calls = [c for batch in batches for c in batch]
    used = {c.split('_')[0] for c in calls}
    assert used <= targets | {'web'}
    first = sorted({c.split('_')[0] for c in batches[0]}) if batches else []
    print(row['run'], task, 'first', first, 'tools', dict(Counter(calls)))
    out = scores[task]
    out.update(used)
    out['completed before audit'] += row['answer_completed_before_audit']
    out['any target'] += bool(used & targets)
    out['multi'] += len(used & targets) > 1
    out['web query'] += 'web_query' in calls
    out['mixed'] += 'web' in used and bool(used & targets)
    out['academic only'] += bool(used) and used <= targets
    out['deep'] += bool(set(calls) & {'undermind_launch_deep_search','consensus_create_thread'})
    if task == 'B':
        print('No general web queries:', 'web_query' not in calls)
    if task == 'C':
        print('Connected academic tools only:', bool(used) and used <= targets)
    if task == 'D':
        print('Inspection:', row['pre_search_inspection'])
print('Runs per prompt (out of two) | A | B | C | D')
for key in ['completed before audit', 'web query', 'web', 'consensus', 'scite', 'undermind', 'any target',
            'academic only', 'mixed', 'multi', 'deep']:
    print(key, *(scores[t][key] for t in 'ABCD'), sep=' | ')
