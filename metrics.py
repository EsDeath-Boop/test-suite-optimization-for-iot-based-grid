def coverage_score(tests):
    if not tests: return 0.0
    return round(sum(t['coverage'] for t in tests) / len(tests), 3)

def redundancy_ratio(before, after):
    if not before: return 0.0
    return round(1 - (len(after) / len(before)), 3)

def fault_detection_effectiveness(tests):
    if not tests: return 0.0
    detected = sum(1 for t in tests if t['failure_prob'] > 0.5)
    return round(detected / len(tests), 3)

def execution_cost(tests):
    return round(sum(t['execution_time'] for t in tests), 3)
