import json, os
from simulator import generate_devices
from test_suite_generator import generate_baseline_suite
from optimizer import optimize_test_suite
from metrics import coverage_score, redundancy_ratio, fault_detection_effectiveness, execution_cost
from visualize import plot_size, plot_coverage, plot_execution

DATA_DIR = os.path.join(os.path.dirname(__file__), 'data')

def load_json(path):
    with open(path, 'r') as f:
        return json.load(f)

def save_json(path, obj):
    with open(path, 'w') as f:
        json.dump(obj, f, indent=2)

def main():
    print('=== IoT Smart Grid Test Suite Optimization - RUN ===')

    devices_path = os.path.join(DATA_DIR, 'devices.json')
    baseline_path = os.path.join(DATA_DIR, 'baseline_suite.json')
    scenarios_path = os.path.join(DATA_DIR, 'scenarios.json')

    if os.path.exists(devices_path):
        print('Loading devices from', devices_path)
        devices = load_json(devices_path)
    else:
        print('devices.json not found; generating devices...')
        devices = generate_devices(100, seed=42)
        os.makedirs(DATA_DIR, exist_ok=True)
        save_json(devices_path, devices)

    if os.path.exists(baseline_path):
        print('Loading baseline test suite from', baseline_path)
        baseline = load_json(baseline_path)
    else:
        print('baseline_suite.json not found; generating baseline suite...')
        baseline = generate_baseline_suite(devices, 300, seed=42)
        save_json(baseline_path, baseline)

    baseline_count = len(baseline)
    baseline_coverage = coverage_score(baseline)
    baseline_exec = execution_cost(baseline)
    baseline_fde = fault_detection_effectiveness(baseline)

    print('\nBaseline metrics:')
    print(' Count:', baseline_count)
    print(' Coverage:', baseline_coverage)
    print(' Execution cost (sim):', baseline_exec)
    print(' FDE (sim):', baseline_fde)

    optimized = optimize_test_suite(baseline, target_count=max(30, int(len(baseline)*0.5)))

    optimized_count = len(optimized)
    optimized_coverage = coverage_score(optimized)
    optimized_exec = execution_cost(optimized)
    optimized_fde = fault_detection_effectiveness(optimized)

    print('\nOptimized metrics:')
    print(' Count:', optimized_count)
    print(' Coverage:', optimized_coverage)
    print(' Execution cost (sim):', optimized_exec)
    print(' FDE (sim):', optimized_fde)

    optimized_path = os.path.join(DATA_DIR, 'optimized_suite.json')
    save_json(optimized_path, optimized)
    print('\nOptimized suite saved to', optimized_path)

    summary = {
        'baseline_count': baseline_count,
        'optimized_count': optimized_count,
        'baseline_coverage': baseline_coverage,
        'optimized_coverage': optimized_coverage,
        'baseline_exec': baseline_exec,
        'optimized_exec': optimized_exec,
        'baseline_fde': baseline_fde,
        'optimized_fde': optimized_fde
    }
    summary_path = os.path.join(DATA_DIR, 'summary.json')
    save_json(summary_path, summary)
    print('Summary saved to', summary_path)

    plots_dir = os.path.join(DATA_DIR, 'plots')
    plot_size(baseline_count, optimized_count, os.path.join(plots_dir, 'size.png'))
    plot_coverage(baseline_coverage, optimized_coverage, os.path.join(plots_dir, 'coverage.png'))
    plot_execution(baseline_exec, optimized_exec, os.path.join(plots_dir, 'execution.png'))
    print('Plots saved to', plots_dir)

    print('\nDone.')

if __name__ == '__main__':
    main()
