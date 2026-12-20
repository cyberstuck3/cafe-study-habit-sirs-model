# Will the "Studying at Cafés" Trend Last? An SIRS Model Fitted to Survey Data

Studying at cafés spreads among university students much like a contagious disease: friends invite friends, social media posts create FOMO, some students later stop because it drains their allowance, and some relapse when a new café goes viral. This project models that cycle with an **SIRS compartmental model**, estimates its parameters from **our own survey of 77 students**, and analyzes whether the trend persists or dies out. Group project at Universitas Negeri Yogyakarta (2026).

## Problem

- Café studying spreads through social interaction: peer pressure, invitations, and FOMO from social media.
- Students who used to study at home or in the library become susceptible after being exposed to it.
- Some later become aware that it wastes money or leaves work unfinished, and stop.
- Boredom, discounts, or a persistent friend can make them relapse and become susceptible again.

The question: is café studying an "endemic" habit that stays, or a trend that fades on its own?

## Goals

1. Build an SIRS model of the habit and convert it from continuous to discrete time.
2. Estimate the initial conditions and parameters from survey data.
3. Find the equilibria and the basic reproduction number R₀, and analyze their stability.
4. Simulate the model and interpret the result.

## Model

| Compartment | Meaning |
|---|---|
| **S** susceptible | open to being drawn into the habit |
| **A** active | currently studies at cafés regularly |
| **R** aware | realized the habit wastes money or time and stopped |

```
        β·S·A/N           γ·A
   S ───────────▶ A ───────────▶ R
   ▲                             │
   └──────────── σ·R ────────────┘   (relapse)
```

Continuous model, with constant population N = S + A + R:

```
dS/dt = −β·S·A/N + σ·R
dA/dt =  β·S·A/N − γ·A
dR/dt =  γ·A − σ·R
```

Discrete model (forward Euler, Δt = 1 week):

```
S(t+1) = S(t) + Δt·(−β·S·A/N + σ·R)
A(t+1) = A(t) + Δt·( β·S·A/N − γ·A)
R(t+1) = R(t) + Δt·( γ·A − σ·R)
```

Assumptions: constant population (no graduation or drop-out), homogeneous mixing, constant parameters, transmission through contact between susceptible and active students, and relapse proportional to the number of aware students.

## Data: our survey

We designed a two-part Google Forms questionnaire for 6th-semester Mathematics students. The anonymized responses are in [`data/`](data/), and the English questions are in the [codebook](data/codebook.md).

**Part 1 (77 respondents): 20 Likert items (1–5)**, five for each of the S, A, R, and relapse phases. For each respondent, an index is computed per compartment (sum of its 5 items / 25), and the respondent is assigned to the compartment with the highest index.

![Survey compartments](figures/1_survey_compartments.png)

**Part 2 (50 respondents): open questions in weeks**, such as how long it took until the habit felt under control, and how long a student stays away before returning.

## Parameter estimation

| Quantity | How it is estimated | Value |
|---|---|---|
| S(0), A(0), R(0) | dominant compartment of each respondent | 15, 15, 47 (N = 77) |
| Contact intensity c | mean normalized score over all 20 items | 0.5897 |
| Transmission rate β | β = c · p, with assumed p = 0.4 | **0.2359** per week |
| Awareness rate γ | 1 / mean weeks until the habit felt under control (3.06) | **0.3268** per week |
| Relapse rate σ | 1 / mean weeks before returning to cafés (3.48) | **0.2874** per week |

So each week, about 33% of active students become aware and about 29% of aware students relapse.

## Analysis

**Basic reproduction number.** R₀ = β / γ = 0.2359 / 0.3267 ≈ **0.72**. On average, one active student draws in fewer than one other student before stopping.

**Equilibria.**
- *Trend-free equilibrium* (S, A, R) = (N, 0, 0) = (77, 0, 0).
- *Endemic equilibrium*: it would need S* = N / R₀ ≈ 107 > N = 77, so it does not exist in reality. It only exists when R₀ > 1.

**Stability of the discrete model.** Using S = N − A − R, the system reduces to two dimensions. At the trend-free equilibrium, the Jacobian has eigenvalues 1 + Δt(β − γ) ≈ 0.909 and 1 − Δt·σ ≈ 0.713. Both lie inside the unit circle, so the trend-free equilibrium is **locally asymptotically stable** (Jury criterion for difference equations).

## Simulation results

![SIRS dynamics](figures/2_sirs_dynamics.png)

Starting from the survey's initial conditions, active students decay toward zero within a few months. Aware students also decline as they relapse into the susceptible group, but with no active students left to "infect" them, they never become active again. By week 50, almost all 77 students are susceptible.

| Phase portrait | Cobweb diagram |
|---|---|
| ![Phase portrait](figures/3_phase_portrait.png) | ![Cobweb](figures/4_cobweb.png) |

- **Phase portrait.** The trajectory moves smoothly from (15, 15) to the equilibrium (77, 0) with no spiral or oscillation, so the decline is monotonic rather than seasonal.
- **Cobweb diagram.** The reduced map A(t+1) = f(A(t)) lies below the identity line for every A in (0, N]. Every iteration therefore lowers A, and the only fixed point is A = 0.

## Conclusion

The café-studying trend among these students **fades on its own**. Students become aware of the cost faster (γ ≈ 0.33 per week) than the habit spreads (β ≈ 0.24 per week), giving R₀ ≈ 0.72 < 1. Financial awareness and unfinished work outweigh peer influence, although relapse (σ) keeps some students susceptible to being pulled back.

**Limitations.** The contact probability p = 0.4 is assumed rather than measured, the sample is a single cohort, and the questionnaire relies on self-reported durations. R₀ depends directly on p: the trend would persist (R₀ > 1) if p were above about 0.55.

## Repository structure

```
sirs_model.py               estimation from the survey, discrete simulation, plots
data/survey_likert.csv      Likert responses (anonymized)
data/survey_durations.csv   duration responses (anonymized)
data/codebook.md            questionnaire items in English
data/simulation.csv         simulated S, A, R per week
figures/                    survey distribution, dynamics, phase portrait, cobweb
```

## How to run

```bash
pip install -r requirements.txt
python sirs_model.py
```

## Team

Nanda Permatasari · Afifah Setyaningsih · Kikiyan Himmatal Ulya · Aifa Maladina Ulya · Shabrina Laili Hasna
