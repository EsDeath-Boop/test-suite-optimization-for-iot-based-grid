import random
from simulator import pick_scenarios

TEST_TYPES = [
    "Functional",
    "Communication",
    "Fault Injection",
    "Security",
    "Performance",
    "Boundary"
]

def generate_test_case(test_id, device, seed=None):
    if seed is not None:
        random.seed(seed + test_id)
    scenario = random.choice(pick_scenarios())

    return {
        "id": test_id,
        "device_id": device["id"],
        "device_type": device["type"],
        "protocol": device["protocol"],
        "scenario": scenario,
        "test_type": random.choice(TEST_TYPES),
        "impact": round(random.uniform(0.2, 1.0), 2),
        "failure_prob": round(random.uniform(0.1, 0.9), 2),
        "coverage": round(random.uniform(0.3, 0.9), 2),
        "execution_time": round(random.uniform(0.5, 3.5), 2)
    }

def generate_baseline_suite(devices, count=300, seed=None):
    tests = []
    for i in range(count):
        device = random.choice(devices)
        tests.append(generate_test_case(i + 1, device, seed=seed))
    return tests
