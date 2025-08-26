
# Simple pedagogical phenylalanine (Phe) trajectory simulator for PKU
# NOT MEDICAL ADVICE.
# One-compartment discrete-time model:
#   P_{t+1} = P_t + intake - k_clear * P_t
# Intake depends on diet adherence (0..1): intake = baseline_intake * (1 - adherence)
# Outputs CSV and optional PNG

import csv, os
import matplotlib.pyplot as plt

def simulate(days=30, P0=100.0, baseline_intake=12.0, adherence=0.85, k_clear=0.10, out_csv="phe_trajectory.csv", out_png="phe_trajectory.png"):
    P = P0
    rows = [("day","phe_umol_L")]
    for d in range(days):
        intake = baseline_intake * (1.0 - max(0.0, min(1.0, adherence)))
        P = max(0.0, P + intake - k_clear*P)
        rows.append((d+1, P))
    with open(out_csv,"w",newline="",encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerows(rows)
    # Plot
    plt.figure()
    xs = [r[0] for r in rows[1:]]
    ys = [r[1] for r in rows[1:]]
    plt.plot(xs, ys)
    plt.xlabel("Day")
    plt.ylabel("Phenylalanine (μmol/L, arbitrary units)")
    plt.title("PKU – Phenylalanine trajectory (pedagogical)")
    plt.tight_layout()
    plt.savefig(out_png, dpi=140)
    plt.close()
    return out_csv, out_png

if __name__ == "__main__":
    simulate()
