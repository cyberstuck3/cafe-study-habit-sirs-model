"""SIRS model of the 'studying at cafés' habit among students.

1. Estimates initial conditions and parameters from the survey data.
2. Simulates the discrete (forward Euler) SIRS model.
3. Saves the plots to figures/.

Compartments
    S  susceptible : students open to being drawn into the habit
    A  active      : students who currently study at cafés regularly
    R  aware       : students who realized the habit wastes money/time and stopped

Run from the repository root: python sirs_model.py
"""

import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

OUT = "figures"
os.makedirs(OUT, exist_ok=True)

# ── 1. Survey → initial conditions ──────────────────────────────────────────
likert = pd.read_csv("data/survey_likert.csv")
durations = pd.read_csv("data/survey_durations.csv")

ITEMS = {k: [f"{k}{i}" for i in range(1, 6)] for k in ("S", "A", "R", "L")}

# Index per compartment = sum of its 5 items / 25 (maximum score)
index = pd.DataFrame({k: likert[ITEMS[k]].sum(axis=1) / 25 for k in ("S", "A", "R")})
# Each respondent belongs to the compartment with the highest index
# (ties go to the first of S, A, R).
likert["compartment"] = index.idxmax(axis=1)
counts = likert["compartment"].value_counts().reindex(["S", "A", "R"])

N = len(likert)
S0, A0, R0_init = (int(counts[k]) for k in ("S", "A", "R"))

# ── 2. Survey → parameters ──────────────────────────────────────────────────
# Transmission rate β = c · p
#   c : contact intensity = mean normalized total score over all 20 items
#   p : probability that a susceptible student becomes active on contact (assumed)
all_items = sum(ITEMS.values(), [])
c = (likert[all_items].mean(axis=1) / 5).mean()
p = 0.4
beta = c * p

# Awareness rate γ = 1 / mean weeks until the habit felt under control
gamma = 1 / durations["weeks_to_aware"].mean()
# Relapse rate σ = 1 / mean weeks of staying away before returning
sigma = 1 / durations["weeks_to_relapse"].mean()

basic_reproduction_number = beta / gamma

print("=" * 60)
print("  ESTIMATES FROM THE SURVEY")
print("=" * 60)
print(f"  Respondents (Likert part)   : {N}")
print(f"  Respondents (duration part) : {len(durations)}")
print(f"  Initial S / A / R           : {S0} / {A0} / {R0_init}")
print(f"  Contact intensity c         : {c:.4f}")
print(f"  Transmission rate β = c·p   : {beta:.4f} per week (p = {p})")
print(f"  Awareness rate γ            : {gamma:.4f} per week "
      f"(mean {durations['weeks_to_aware'].mean():.2f} weeks)")
print(f"  Relapse rate σ              : {sigma:.4f} per week "
      f"(mean {durations['weeks_to_relapse'].mean():.2f} weeks)")
print(f"  Basic reproduction number   : R₀ = β/γ = {basic_reproduction_number:.3f}")
verdict = "dies out" if basic_reproduction_number < 1 else "persists"
print(f"  → R₀ {'<' if basic_reproduction_number < 1 else '≥'} 1, so the trend {verdict}.")

# ── 3. Discrete SIRS simulation (forward Euler) ─────────────────────────────
#   S_{t+1} = S_t + Δt (−b S_t A_t + σ R_t)
#   A_{t+1} = A_t + Δt ( b S_t A_t − γ A_t)
#   R_{t+1} = R_t + Δt ( γ A_t − σ R_t)
# with b = β / N (mass-action form of β S A / N).
b = beta / N
dt = 1          # one week
t_max = 50

S, A, R = [S0], [A0], [R0_init]
for _ in range(t_max):
    s, a, r = S[-1], A[-1], R[-1]
    S.append(s + dt * (-b * s * a + sigma * r))
    A.append(a + dt * (b * s * a - gamma * a))
    R.append(r + dt * (gamma * a - sigma * r))

sim = pd.DataFrame({"week": range(t_max + 1), "S": S, "A": A, "R": R})
sim.to_csv("data/simulation.csv", index=False)
print(f"\n  After {t_max} weeks: S = {S[-1]:.2f}, A = {A[-1]:.4f}, R = {R[-1]:.4f}")

# ── 4. Plots ────────────────────────────────────────────────────────────────
plt.style.use("seaborn-v0_8-whitegrid")
COLORS = {"S": "#3498db", "A": "#e74c3c", "R": "#2ecc71"}
NAMES = {"S": "Susceptible (S)", "A": "Active (A)", "R": "Aware (R)"}

# 4a. Survey compartments
fig, ax = plt.subplots(figsize=(6, 4))
bars = ax.bar([NAMES[k] for k in counts.index], counts.values,
              color=[COLORS[k] for k in counts.index])
ax.bar_label(bars)
ax.set_title("Survey respondents by dominant compartment (N = 77)")
ax.set_ylabel("Students")
fig.tight_layout()
fig.savefig(f"{OUT}/1_survey_compartments.png", dpi=150)
plt.close(fig)

# 4b. Time series
fig, ax = plt.subplots(figsize=(8, 5))
for k in ("S", "A", "R"):
    ax.plot(sim["week"], sim[k], label=NAMES[k], lw=2.5, color=COLORS[k])
ax.set_title("Discrete SIRS dynamics: studying at cafés")
ax.set_xlabel("Time (weeks)")
ax.set_ylabel("Number of students")
ax.legend()
fig.tight_layout()
fig.savefig(f"{OUT}/2_sirs_dynamics.png", dpi=150)
plt.close(fig)

# 4c. Phase portrait: active vs susceptible
fig, ax = plt.subplots(figsize=(6, 6))
ax.plot(sim["S"], sim["A"], "-o", color="purple", markersize=4, label="Trajectory")
ax.plot(S0, A0, "ro", markersize=8, label=f"Start ({S0}, {A0})")
ax.plot(N, 0, "go", markersize=8, label=f"Trend-free equilibrium ({N}, 0)")
ax.set_title("Phase portrait: active vs susceptible")
ax.set_xlabel("Susceptible (S)")
ax.set_ylabel("Active (A)")
ax.legend()
fig.tight_layout()
fig.savefig(f"{OUT}/3_phase_portrait.png", dpi=150)
plt.close(fig)

# 4d. Cobweb diagram of the reduced map A_{t+1} = f(A_t) with S ≈ N − A
a_vals = np.linspace(0, N, 200)
f_vals = a_vals + dt * (b * (N - a_vals) * a_vals - gamma * a_vals)
fig, ax = plt.subplots(figsize=(6, 6))
ax.plot(a_vals, f_vals, color="blue", lw=2, label=r"$A_{t+1} = f(A_t)$")
ax.plot(a_vals, a_vals, "--", color="gray", label="Identity line $y = x$")
x = A0
for _ in range(15):
    y = x + dt * (b * (N - x) * x - gamma * x)
    ax.plot([x, x], [x, y], color="#e74c3c", lw=1)
    ax.plot([x, y], [y, y], color="#e74c3c", lw=1)
    x = y
ax.set_title("Cobweb diagram of the reduced active-compartment map")
ax.set_xlabel("$A_t$")
ax.set_ylabel("$A_{t+1}$")
ax.legend()
fig.tight_layout()
fig.savefig(f"{OUT}/4_cobweb.png", dpi=150)
plt.close(fig)

print(f"\n  Plots saved to {OUT}/")
