# Monte Carlo on Green Book problems

Small Python project that simulates three classic probability
problems from *A Practical Guide to Quantitative Finance Interviews*
(Zhou), and uses them to demonstrate Monte Carlo basics: estimate +
standard error, convergence as N grows, rejection sampling for
conditional probabilities, and variance reduction via antithetic
variates.

## Why this repo exists

Working through the Green Book by hand gives closed-form answers.
This project adds a numerical sanity-check and an exercise in writing
clean, reproducible Monte Carlo code — the shape of work I'd do as a
quant researcher.

## Files

| File | What it does |
|------|---|
| `sim.py` | Generic `simulate(trial_fn, n, seed)` helper. Returns estimate and standard error. |
| `step4_coin_game.py` | Problem 1: two-player coin-flip game. Returns `1` if player 1 wins, `0` otherwise. |
| `step5_convergence.py` | Problem 1 estimate at N = 100 … 100 000 with a 95 % confidence band, saved as `q1_convergence.png`. |
| `step6_gambler.py` | Problem 2: gambler's ruin starting with k = 5 on an N = 10 boundary, fair coin. Three seeds. |
| `step7_rejection.py` | Problem 3: P(sum of three dice ≥ 14 \| all three distinct), via rejection sampling. Prints the keep rate. |
| `step8_antithetic.py` | Variance reduction demo: estimate π via the quarter-circle, plain vs antithetic variates. |

## How to run

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install numpy matplotlib
python step4_coin_game.py
python step5_convergence.py        # produces q1_convergence.png
python step6_gambler.py
python step7_rejection.py
python step8_antithetic.py
```

Each script is self-contained and uses `sim.py` for the estimator.

## Results

| Problem | Exact | Simulated | N | Notes |
|---|---|---|---|---|
| Player 1 wins coin game | 4/9 ≈ 0.4444 | 0.4441 ± 0.0031 | 100 000 | Matches to 3 dp. |
| Gambler's ruin P(reach N) | 0.5000 | 0.5000 / 0.5022 / 0.5022 | 50 000 × 3 seeds | Three seeds confirm no seed dependence. |
| P(sum ≥ 14 \| all distinct) | 12/120 = 0.1000 | 0.1002 ± 0.003 | 50 000 kept | Rejection sampling, keep rate 0.556. |
| π via quarter-circle | 3.1416 | 3.14 ± 0.003 | 100 000 | See variance reduction below. |

## Variance reduction (step 8)

Plain vs antithetic Monte Carlo on the π estimate, 100 000 samples each:

| Seed | Plain SE | Antithetic SE | Ratio |
|---|---|---|---|
| 0 | 0.0052 | 0.0031 | 0.60 |
| 1 | 0.0052 | 0.0031 | 0.61 |
| 2 | 0.0052 | 0.0031 | 0.60 |

A consistent 40 % reduction in standard error, i.e. **about 2.8×
fewer samples needed** for the same accuracy, at zero extra sampling
cost.

## Things that went wrong

- First pass of the coin game loop mishandled the turn variable and gave 0.33 instead of 0.44. Fixed by tracking (prev, now) and whose turn it is.

## Next

- Add control variates for the π estimate.
- Replace the quarter-circle with an exotic-option Monte Carlo
  (Asian / barrier) once I get through Green Book ch 6 finance.