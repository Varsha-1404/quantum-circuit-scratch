import math
import os
import random
import numpy as np


I_gate = np.array([[1.0, 0.0], [0.0, 1.0]], dtype=complex)
X_gate = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=complex)
Y_gate = np.array([[0.0, -1.0j], [1.0j, 0.0]], dtype=complex)
Z_gate = np.array([[1.0, 0.0], [0.0, -1.0]], dtype=complex)
H_gate = (1.0 / math.sqrt(2.0)) * np.array([[1.0, 1.0], [1.0, -1.0]], dtype=complex)

CNOT_01 = np.array(
    [
        [1.0, 0.0, 0.0, 0.0],
        [0.0, 1.0, 0.0, 0.0],
        [0.0, 0.0, 0.0, 1.0],
        [0.0, 0.0, 1.0, 0.0],
    ],
    dtype=complex,
)

BASIS_LABELS = ["00", "01", "10", "11"]


def basis_state(index):
    state = np.zeros(4, dtype=complex)
    state[index] = 1.0
    return state


def apply_single(state, gate, qubit):
    if qubit == 0:
        full_gate = np.kron(gate, I_gate)
    else:
        full_gate = np.kron(I_gate, gate)
    return full_gate @ state


def probabilities(state):
    probs = []
    for amp in state:
        probs.append(float(abs(amp) ** 2))
    return np.array(probs)


def sample_shots(probs, n_shots, seed=42):
    random.seed(seed)
    counts = np.zeros(len(probs), dtype=int)
    for shot in range(n_shots):
        r = random.random()
        total = 0.0
        for i in range(len(probs)):
            total = total + probs[i]
            if r <= total or i == len(probs) - 1:
                counts[i] = counts[i] + 1
                break
    return counts / float(n_shots)


def bell_phi_plus():
    s = basis_state(0)
    s = apply_single(s, H_gate, 0)
    s = CNOT_01 @ s
    return s


def bell_psi_minus():
    s = basis_state(0)
    s = apply_single(s, X_gate, 0)
    s = apply_single(s, X_gate, 1)
    s = apply_single(s, H_gate, 0)
    s = CNOT_01 @ s
    return s


def interference_hh():
    s = basis_state(0)
    s = apply_single(s, H_gate, 0)
    mid_probs = probabilities(s)
    s = apply_single(s, H_gate, 0)
    final_probs = probabilities(s)
    return mid_probs, final_probs


def deutsch_algorithm(balanced):
    s = basis_state(1)
    s = apply_single(s, H_gate, 0)
    s = apply_single(s, H_gate, 1)
    if balanced:
        s = CNOT_01 @ s
    s = apply_single(s, H_gate, 0)
    probs = probabilities(s)
    p_q0_zero = float(probs[0] + probs[1])
    p_q0_one = float(probs[2] + probs[3])
    return s, p_q0_zero, p_q0_one


def save_results(results):
    os.makedirs("results", exist_ok=True)
    with open("results/circuit_summary.csv", "w") as f:
        f.write("circuit,state,theory_prob,simulated_prob\n")
        for name in results:
            theory, sim = results[name]
            for i in range(len(BASIS_LABELS)):
                f.write(f"{name},{BASIS_LABELS[i]},{theory[i]:.6f},{sim[i]:.6f}\n")


def check_physics():
    phi_p = bell_phi_plus()
    psi_m = bell_psi_minus()
    p_phi = probabilities(phi_p)
    p_psi = probabilities(psi_m)
    mid_p, fin_p = interference_hh()
    _, c0, c1 = deutsch_algorithm(False)
    _, b0, b1 = deutsch_algorithm(True)

    assert abs(float(np.sum(p_phi)) - 1.0) < 1e-12
    assert abs(float(np.sum(p_psi)) - 1.0) < 1e-12
    assert abs(p_phi[0] - 0.5) < 1e-12 and abs(p_phi[3] - 0.5) < 1e-12
    assert abs(p_psi[1] - 0.5) < 1e-12 and abs(p_psi[2] - 0.5) < 1e-12
    assert abs(mid_p[0] - 0.5) < 1e-12 and abs(fin_p[0] - 1.0) < 1e-12
    assert abs(c0 - 1.0) < 1e-12 and abs(c1) < 1e-12
    assert abs(b0) < 1e-12 and abs(b1 - 1.0) < 1e-12

    sim_phi = sample_shots(p_phi, 1000, 42)
    max_shot_diff = float(np.max(np.abs(sim_phi - p_phi)))
    assert max_shot_diff < 0.06

    print(
        f"check passed: |Phi+>={p_phi[0]:.2f}/{p_phi[3]:.2f}, "
        f"H*H->|00>={fin_p[0]:.2f}, Deutsch(const q0=0)={c0:.2f}, "
        f"Deutsch(bal q0=1)={b1:.2f}, max_shot_diff={max_shot_diff:.3f}"
    )


def main():
    from plots import make_all_plots

    check_physics()

    n_shots = 1000
    phi_p = probabilities(bell_phi_plus())
    psi_m = probabilities(bell_psi_minus())
    mid_hh, fin_hh = interference_hh()
    d_const_state, _, _ = deutsch_algorithm(False)
    d_bal_state, _, _ = deutsch_algorithm(True)
    d_const = probabilities(d_const_state)
    d_bal = probabilities(d_bal_state)

    results = {
        "Bell |Phi+>": (phi_p, sample_shots(phi_p, n_shots, 42)),
        "Bell |Psi->": (psi_m, sample_shots(psi_m, n_shots, 43)),
        "Deutsch constant": (d_const, sample_shots(d_const, n_shots, 44)),
        "Deutsch balanced": (d_bal, sample_shots(d_bal, n_shots, 45)),
    }

    save_results(results)
    make_all_plots(results, mid_hh, fin_hh, n_shots)

    for name in results:
        theory, sim = results[name]
        print(f"{name}: theory={np.round(theory, 3)}, 1000_shots={np.round(sim, 3)}")


if __name__ == "__main__":
    main()
