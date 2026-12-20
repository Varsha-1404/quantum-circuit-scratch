# 2-Qubit Quantum Circuit Simulator from Scratch

This project implements a tiny 2-qubit quantum circuit simulator using only pure NumPy matrices (no Qiskit or external quantum libraries). I built it to practice the matrix math behind superposition, entanglement, quantum interference, and Deutsch's algorithm, and to compare exact probabilities with 1,000 simulated random measurement shots.

## What it does and how it works

- `quantum_circuit.py` defines the single-qubit gates (`I`, `X`, `Y`, `Z`, `H`), lifts them to 2 qubits using Kronecker products (`np.kron`), and defines the 4x4 `CNOT` matrix (q0 control, q1 target). It runs:
  - Bell state `|Phi+>` (`H` on q0, `CNOT`)
  - Bell state `|Psi->` (`X` on q0 and q1, `H` on q0, `CNOT`)
  - Interference check (`H` followed by `H` on q0)
  - Deutsch's algorithm for a constant oracle (`I`) and a balanced oracle (`CNOT`)
  It also runs 1,000 Monte Carlo measurement shots per circuit using Python's `random` module, writes `results/circuit_summary.csv`, and verifies the exact amplitudes in `check_physics()`.
- `plots.py` saves bar charts comparing theory and simulated shots in `figures/`.

## How to run

Install numpy and matplotlib:
```bash
pip install -r requirements.txt
```

Run the simulator and make the plots:
```bash
python quantum_circuit.py
```

## Results

![2-Qubit Circuit Results](figures/circuit_results.png)

![Quantum Interference](figures/interference_hh.png)

The simulated 1,000-shot frequencies match exact theory closely (`max_shot_diff = 0.020` for `|Phi+>`):
- Bell `|Phi+>` gives `0.50 |00>` and `0.50 |11>` (shots: `0.480` and `0.520`).
- Bell `|Psi->` gives `0.50 |01>` and `0.50 |10>` (shots: `0.506` and `0.494`).
- Applying `H` once gives `0.50 |00>` and `0.50 |10>`, and applying `H` a second time cancels `|10>` completely back to `1.00 |00>`.
- In Deutsch's algorithm, the constant oracle always puts q0 in `|0>` (shots: `0.510 |00>`, `0.490 |01>`), and the balanced oracle always puts q0 in `|1>` (shots: `0.488 |10>`, `0.512 |11>`).
