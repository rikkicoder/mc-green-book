from sim import simulate

def q1(rng):
    count = 2
    coin1 = rng.integers(0, 2)
    coin2 = rng.integers(0, 2)
    prev, now = coin1, coin2
    while True:
        if prev == 0 and now == 1:
            break
        if count % 2 == 0:
            coin1 = rng.integers(0, 2)
            prev, now = coin2, coin1
        else:
            coin2 = rng.integers(0, 2)
            prev, now = coin1, coin2
        count += 1
    return count % 2

if __name__ == "__main__":
    est, se = simulate(q1, 100_000, 42)
    print(f"P(player 1 wins) = {est:.4f} +- {1.96*se:.4f}   exact 4/9 = {4/9:.4f}")