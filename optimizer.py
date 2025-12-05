import random
from collections import defaultdict

# 1. Redundancy removal by grouping similar test signatures
def remove_redundancy(tests):
    unique = []
    seen = set()

    for t in tests:
        # key includes test type, device type, scenario, protocol rounded by coverage bucket
        cov_bucket = int(t['coverage'] * 10)
        key = (t['device_type'], t['scenario'], t['test_type'], t['protocol'], cov_bucket)
        if key not in seen:
            unique.append(t)
            seen.add(key)
    return unique

# 2. Orthogonal-array style reduction (approximate)
def orthogonal_reduce(tests, target_count):
    # Try to select diverse set based on factor combinations
    combos = defaultdict(list)
    for t in tests:
        key = (t['device_type'], t['test_type'], t['scenario'])
        combos[key].append(t)
    selected = []
    # pick one from each combo first
    for key, group in combos.items():
        selected.append(random.choice(group))
        if len(selected) >= target_count:
            break
    # if not enough, fill with highest priority by simple heuristic
    if len(selected) < target_count:
        remaining = [t for t in tests if t not in selected]
        remaining.sort(key=lambda x: x['impact']*x['coverage']*x['failure_prob'], reverse=True)
        need = target_count - len(selected)
        selected.extend(remaining[:need])
    return selected

# 3. Priority computation and sorting
def compute_priority(t):
    return round(t['impact'] * t['failure_prob'] * t['coverage'], 6)

def prioritize(tests):
    for t in tests:
        t['priority'] = compute_priority(t)
    return sorted(tests, key=lambda x: x['priority'], reverse=True)

# Full pipeline: takes baseline and returns optimized (and saves intermediate lengths)
def optimize_test_suite(tests, target_count=None):
    step1 = remove_redundancy(tests)
    if target_count is None:
        # default: reduce to ~50% of step1 size but at least 30 tests
        target_count = max(30, int(len(step1) * 0.5))
    step2 = orthogonal_reduce(step1, target_count)
    step3 = prioritize(step2)
    return step3
