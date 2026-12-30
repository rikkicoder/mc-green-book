from sim import simulate_with_rejection

def three_dice(rng):
    d = rng.integers(1, 7, 3)
    if len(set(d.tolist())) != 3:
        return None
    return int(d.sum() >= 14)

if __name__ == "__main__":
    for s in (4, 5, 6):
        est, se, keep_rate = simulate_with_rejection(three_dice, 10_000, s)
        print(f"seed={s}: {est:.4f} +- {1.96*se:.4f}   exact 0.1000   keep rate {keep_rate:.4f}")