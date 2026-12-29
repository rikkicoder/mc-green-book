import numpy as np


def plain_pi(n, seed):
    rng = np.random.default_rng(seed)
    u = rng.random(n)
    v = rng.random(n)
    inside = (u**2 + v **2) <=1
    est = 4*inside.mean()
    se = 4*(inside.std(ddof=1)/np.sqrt(n))

    return est,se

def antithetic_pi(n,seed):
    rng = np.random.default_rng(seed)
    u = rng.random(n // 2)
    v = rng.random(n // 2)
    inside_pos = ((u**2 + v**2) <= 1).astype(float)

    inside_neg = (((1-u)**2 + (1-v)**2) <= 1).astype(float)

    paired = 0.5 *(inside_pos + inside_neg)
    est =  4*paired.mean()
    se = 4*paired.std(ddof=1)/np.sqrt(n)

    return est,se

if __name__ == "__main__":
    for seed in [0, 1, 2]:
        e1, s1 = plain_pi(100_000, seed)
        e2, s2 = antithetic_pi(100_000, seed)
        print(f"seed={seed}: plain  est={e1:.4f} se={s1:.4f}")
        print(f"           anti   est={e2:.4f} se={s2:.4f}   ratio {s2/s1:.2f}")
