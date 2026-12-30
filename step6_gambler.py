from sim import simulate

def gambler(rng, k=5, N=10):
    x = k
    while 0 < x < N:
        x += 1 if rng.integers(0, 2) else -1
    return int(x == N)

if __name__ == "__main__":
    for seed in (1, 2, 3):
        est, se = simulate(gambler, 50_000, seed=seed)
        print(f"seed={seed}: {est:.4f} +- {1.96*se:.4f}   exact 0.5000")