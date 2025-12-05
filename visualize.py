import matplotlib.pyplot as plt
import os

def ensure_dir(d):
    os.makedirs(d, exist_ok=True)

def plot_bar_save(before_val, after_val, labels, title, outpath):
    ensure_dir(os.path.dirname(outpath))
    plt.figure(figsize=(6,4))
    plt.bar(['Before','After'], [before_val, after_val])
    plt.title(title)
    plt.ylabel(labels)
    for i, v in enumerate([before_val, after_val]):
        plt.text(i, v + max(before_val, after_val)*0.01, str(v), ha='center')
    plt.tight_layout()
    plt.savefig(outpath)
    plt.close()

def plot_size(before_count, after_count, outpath):
    plot_bar_save(before_count, after_count, 'Test Count', 'Test Suite Size', outpath)

def plot_coverage(before_cov, after_cov, outpath):
    plot_bar_save(before_cov, after_cov, 'Coverage Score', 'Coverage Comparison', outpath)

def plot_execution(before_exec, after_exec, outpath):
    plot_bar_save(before_exec, after_exec, 'Execution Time (sec)', 'Execution Time Comparison', outpath)
