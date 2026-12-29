import numpy as np
import matplotlib.pyplot as plt

def simulate(trial_fn, n, seed =0):
    rng = np.random.default_rng(seed)
    results = np.array([trial_fn(rng) for _ in range(n)])
    estimate = results.mean()
    standard_error = results.std(ddof =1)/np.sqrt(n)
    return estimate, standard_error

def q1(rng):

    count  = 2
    coin1 = rng.integers(0,2)
    coin2 = rng.integers(0,2)
    prev = coin1 
    now = coin2
    while True:
        if prev == 0 and now  == 1 :
            break
        if count % 2 == 0:
            coin1 =  rng.integers(0,2)
            prev = coin2
            now = coin1
        else:
            coin2 = rng.integers(0,2)
            prev = coin1
            now = coin2
        count += 1
    return (count%2)
        


if __name__ == "__main__":
    #sanity check : one coin flip returns 0 or 1
    coin = lambda rng : int(rng.integers(0,2))
    est ,se = simulate(q1,100000,42)
    print (f"P(heads) = {est:.4f} +- {1.96*se:.4f}") #95% ci means 1.96*se


# Ns = [100,300,1000,3000,10000,30_000,100_000]
# ests,ses = [], []

# for n in Ns :
#     e,s = simulate(q1,n,seed = 42)
#     ests.append(e)
#     ses.append(s)
    
# ests,ses = np.array(ests),np.array(ses)

# plt.figure(figsize =(7,4))
# plt.semilogx(Ns,ests,'o-',label = 'estimate')
# plt.fill_between(Ns,ests - 1.96*ses,ests+ 1.96*ses,alpha = 0.2, label = '95% CI')
# plt.axhline(4/9,color = 'red', linestyle = '--', label  = 'exact 4/9')
# plt.xlabel('N (log scale)')
# plt.ylabel('P(player 1 wins)')

# plt.legend()
# plt.tight_layout()
# plt.savefig('q1_convergence.png', dpi = 120)


def gambler (rng, k =5 ,N =10):
    x = k
    while 0 < x < N :
        x += 1 if rng.integers(0,2) else -1
    return int(x == N)

for seed in (1,2,3) :
    est,se = simulate(gambler,50_000,seed =seed)
    print(f"seed = {seed} : {est:.4f} +- {1.96*se:.4f} exact (0.5000)")


def three_dice(rng) :
    d= rng.integers(1,7,3)
    if len(set(d.tolist())) != 3:
        return None
    return int(d.sum() >= 14)

def simulate_with_rejection(trial_fn, n_keep, seed =0):
    rng = np.random.default_rng(seed)
    kept, tried =[] ,0
    while len(kept) < n_keep :
        r = trial_fn(rng); tried += 1
        if r is not None:
            kept.append(r)
    kept  = np.array(kept)
    return kept.mean(),kept.std(ddof =1)/np.sqrt(len(kept)),len(kept)/tried

    
for s in (4,5,6):
    est,se,kper = simulate_with_rejection(three_dice,10_000,s)
    print(f"seed = {s} : {est:.4f} +- {1.96*se:.4f} exact (0.1000) and keep rate = {kper:.4f}")



