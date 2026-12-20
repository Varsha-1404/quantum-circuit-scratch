import os
import numpy as np
import matplotlib.pyplot as plt


BASIS_LABELS = ["|00>", "|01>", "|10>", "|11>"]


def plot_circuits_summary(results, n_shots):
    os.makedirs("figures", exist_ok=True)
    fig, axes = plt.subplots(2, 2, figsize=(9.5, 6.8), sharey=True)
    names = list(results.keys())
    x = np.arange(len(BASIS_LABELS))
    width = 0.36

    for idx in range(4):
        ax = axes[idx // 2][idx % 2]
        name = names[idx]
        theory, sim = results[name]
        ax.bar(x - width / 2, theory, width, color="#1f77b4", label="Exact theory")
        ax.bar(x + width / 2, sim, width, color="#ff7f0e", label=f"{n_shots} random shots")
        ax.set_xticks(x)
        ax.set_xticklabels(BASIS_LABELS, fontsize=10)
        ax.set_ylim(0, 1.12)
        ax.set_title(name)
        ax.grid(True, axis="y", alpha=0.3)
        if idx % 2 == 0:
            ax.set_ylabel("Probability")
        if idx == 0:
            ax.legend(loc="upper right", fontsize=8)

    fig.suptitle("2-Qubit Circuit Simulator: Exact Theory vs Monte Carlo Shots", fontsize=12)
    fig.tight_layout()
    fig.savefig("figures/circuit_results.png", dpi=180, bbox_inches="tight")
    plt.close(fig)


def plot_interference(mid_probs, fin_probs):
    os.makedirs("figures", exist_ok=True)
    fig, axes = plt.subplots(1, 2, figsize=(8.5, 3.8), sharey=True)
    x = np.arange(len(BASIS_LABELS))

    axes[0].bar(x, mid_probs, color="#9467bd", width=0.55)
    axes[0].set_title("After 1st H gate on q0 (Superposition)")
    axes[0].set_xticks(x)
    axes[0].set_xticklabels(BASIS_LABELS)
    axes[0].set_ylabel("Probability")
    axes[0].set_ylim(0, 1.12)
    axes[0].grid(True, axis="y", alpha=0.3)

    axes[1].bar(x, fin_probs, color="#2ca02c", width=0.55)
    axes[1].set_title("After 2nd H gate on q0 (Interference)")
    axes[1].set_xticks(x)
    axes[1].set_xticklabels(BASIS_LABELS)
    axes[1].grid(True, axis="y", alpha=0.3)

    fig.suptitle("Quantum Interference: H followed by H Returns to |00>", fontsize=12)
    fig.tight_layout()
    fig.savefig("figures/interference_hh.png", dpi=180, bbox_inches="tight")
    plt.close(fig)


def make_all_plots(results, mid_hh, fin_hh, n_shots):
    plot_circuits_summary(results, n_shots)
    plot_interference(mid_hh, fin_hh)
