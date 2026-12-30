# Problems simulated

The three problems this repo simulates are from *A Practical Guide to
Quantitative Finance Interviews* (Xinfeng Zhou).

---

## Problem 1 — Alternating coin-flip game

Two players, A and B, take turns flipping a fair coin. A flips first.
The game ends the first time the most recent two flips in sequence
are **T then H**. Whoever flipped the H wins.

What is the probability that player A wins?

**Exact answer:** 4/9 ≈ 0.4444
**Simulated here:** `step4_coin_game.py`

_Green Book reference: chapter 5.1, section on Markov chains / coin
patterns. (Fill in exact page.)_

---

## Problem 2 — Gambler's ruin

A gambler starts with k = 5 dollars and bets 1 dollar on each flip of
a fair coin: heads, win 1; tails, lose 1. He stops when he hits 0
(ruin) or N = 10 (goal). What is the probability he reaches N before 0?

**Exact answer:** k / N = 5 / 10 = 0.5000
**Simulated here:** `step6_gambler.py`, three seeds to show the
estimator does not depend on the random stream.

_Green Book reference: chapter 5.2, martingale / random-walk section.
(Fill in exact page.)_

---

## Problem 3 — Conditional dice

You roll three fair six-sided dice. Given that all three come up
distinct, what is the probability that their sum is at least 14?

**Exact answer:** 12 / 120 = 0.1000
Only two unordered distinct triples have sum ≥ 14:
(6, 5, 3) with sum 14 and (6, 5, 4) with sum 15. Each has 3! = 6
ordered permutations, so 12 of the 120 ordered distinct triples
satisfy the condition.

**Simulated here:** `step7_rejection.py`, via rejection sampling
(trials where the three dice are not all distinct are thrown away).
The keep rate (fraction of trials kept) is 6·5·4 / 6³ = 120 / 216 ≈ 0.556.

_Green Book reference: chapter 4.3, conditional probability. (Fill in
exact page.)_

---

## Also inside

`step5_convergence.py` is problem 1 again, plotted at N = 100 to
100 000 to show the standard error shrinking at the √N rate.

`step8_antithetic.py` estimates π by sampling the quarter-circle
inside the unit square (not a Green Book problem, but the cleanest
setting for a plain-vs-antithetic variance-reduction demo).