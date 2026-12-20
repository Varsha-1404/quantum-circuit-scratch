# 2-Qubit Quantum Circuit Simulator and Real Hardware Comparison

This project implements a small 2-qubit quantum circuit simulator using only pure NumPy matrices (no Qiskit or black-box quantum libraries) and also compares ideal quantum simulation against real superconducting quantum hardware results from a published open dataset.

## What it does and how it works

- `quantum_circuit.py` defines single-qubit gates (`I`, `X`, `Y`, `Z`, `H`), lifts them to 2 qubits with `np.kron`, and builds the 4x4 `CNOT` matrix. It runs Bell states `|Phi+>` and `|Psi->`, the `H` then `H` interference check, and Deutsch's algorithm (constant and balanced), comparing exact probabilities with 1,000 random measurement shots.
- `plots.py` saves bar charts of exact theory vs 1,000 simulated shots and the `H -> H` interference chart in `figures/`.
- `compare_experiment.py` loads published ideal-simulator vs real **IQM Emerald** superconducting hardware stabilizer and edge-witness values (`data/ffcs2026_sim_stabilizers.csv` and `data/ffcs2026_hw_iqm_emerald.csv`) and plots the hardware noise gap (`figures/theory_vs_experiment.png`). Note honestly that this published dataset runs a **6-qubit graph-state entanglement network** on IQM Emerald (separate from the 2-qubit Bell/Deutsch circuits above) to illustrate how real quantum hardware deviates from ideal theory.

## Data source

Real quantum hardware comparison data in `data/` are from Tittelbaugh, Horgan, Bali, Ruffini, Kilper, Jenkins, and Bash, *Data for "Emulation of Entanglement Distribution Networks on a Quantum Computer" (FFCS 2026)*, Zenodo, DOI: `10.5281/zenodo.24378543` (CC BY 4.0).

## How to run

Install numpy and matplotlib:
```bash
pip install -r requirements.txt
```

Run the 2-qubit simulator:
```bash
python quantum_circuit.py
```

Run the ideal simulator vs real hardware comparison:
```bash
python compare_experiment.py
```

## Results

![2-Qubit Circuit Results](figures/circuit_results.png)

![Quantum Interference](figures/interference_hh.png)

In the ideal 2-qubit simulator, 1,000-shot sampling matches theory closely (`max_shot_diff = 0.020` for `|Phi+>`):
- Bell `|Phi+>`: theory `0.50 |00>`, `0.50 |11>` (shots: `0.480`, `0.520`).
- Bell `|Psi->`: theory `0.50 |01>`, `0.50 |10>` (shots: `0.506`, `0.494`).
- `H -> H` interference cancels `|10>` completely back to `1.00 |00>`.
- Deutsch's algorithm gives `q0 = |0>` for constant (shots: `0.510 |00>`, `0.490 |01>`) and `q0 = |1>` for balanced (shots: `0.488 |10>`, `0.512 |11>`).

### Ideal Simulator vs Real Quantum Hardware

![Theory vs Hardware](figures/theory_vs_experiment.png)

On real superconducting hardware (`IQM Emerald`, `S0-S5` stabilizers and 6 edge witnesses), gate errors, decoherence, and readout noise drop every single measured value far below the ideal simulator: the mean drops from **`0.947`** (ideal simulator) to **`0.629`** (real hardware), an average loss of **`0.318`**.
