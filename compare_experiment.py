import csv
import os
import numpy as np
import matplotlib.pyplot as plt


def load_stabilizers(path, method_name):
    labels = []
    vals = []
    errs = []
    with open(path, "r", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row["method"] == method_name:
                labels.append(row["quantity"])
                vals.append(float(row["value"]))
                u = row["uncertainty"].strip()
                errs.append(float(u) if u != "" else 0.0)
    return labels, np.array(vals), np.array(errs)


def main():
    labels_sim, vals_sim, _ = load_stabilizers("data/ffcs2026_sim_stabilizers.csv", "ideal")
    labels_hw, vals_hw, errs_hw = load_stabilizers("data/ffcs2026_hw_iqm_emerald.csv", "ideal")

    assert labels_sim == labels_hw
    diff = vals_sim - vals_hw
    mean_sim = float(np.mean(vals_sim))
    mean_hw = float(np.mean(vals_hw))
    mean_drop = float(np.mean(diff))

    os.makedirs("results", exist_ok=True)
    with open("results/experiment_comparison.csv", "w") as f:
        f.write("stabilizer,ideal_sim,iqm_emerald_hw,hw_uncertainty,gap\n")
        for i in range(len(labels_sim)):
            f.write(f"{labels_sim[i]},{vals_sim[i]:.5f},{vals_hw[i]:.5f},{errs_hw[i]:.5f},{diff[i]:.5f}\n")

    x = np.arange(len(labels_sim))
    width = 0.36
    os.makedirs("figures", exist_ok=True)
    fig, ax = plt.subplots(figsize=(8.8, 5.0))

    ax.bar(x - width / 2, vals_sim, width, color="#1f77b4", label=f"Ideal simulator (mean = {mean_sim:.3f})")
    ax.bar(x + width / 2, vals_hw, width, yerr=errs_hw, capsize=4, color="#d62728", label=f"IQM Emerald hardware (mean = {mean_hw:.3f})")

    ax.axhline(1.0, color="black", linestyle=":", linewidth=1.0, alpha=0.6, label="Perfect noiseless value (1.00)")
    ax.set_xticks(x)
    ax.set_xticklabels(labels_sim, fontsize=10)
    ax.set_ylim(0, 1.26)
    ax.set_xlabel("6-qubit graph-state stabilizer and edge witness")
    ax.set_ylabel("Expectation value")
    ax.set_title("Ideal Quantum Simulation vs Real Hardware (FFCS 2026, Zenodo 10.5281/zenodo.24378543)")
    ax.legend(loc="upper center", ncol=3, fontsize=8.3)
    ax.grid(True, axis="y", alpha=0.3)

    fig.tight_layout()
    fig.savefig("figures/theory_vs_experiment.png", dpi=180, bbox_inches="tight")
    plt.close(fig)

    assert mean_hw < mean_sim
    print(f"comparison passed: ideal mean = {mean_sim:.3f} | IQM Emerald mean = {mean_hw:.3f} | mean noise drop = {mean_drop:.3f}")


if __name__ == "__main__":
    main()
