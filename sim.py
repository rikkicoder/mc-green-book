import numpy as np

def simulate(trial_fn, n, seed=0):
    rng = np.random.default_rng(seed)
    results = np.array([trial_fn(rng) for _ in range(n)])
    estimate = results.mean()
    standard_error = results.std(ddof=1) / np.sqrt(n)
    return estimate, standard_error

def simulate_with_rejection(trial_fn, n_keep, seed=0):
    rng = np.random.default_rng(seed)
    kept, tried = [], 0
    while len(kept) < n_keep:
        r = trial_fn(rng); tried += 1
        if r is not None:
            kept.append(r)
    kept = np.array(kept)
    return kept.mean(), kept.std(ddof=1) / np.sqrt(len(kept)), len(kept) / tried