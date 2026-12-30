import numpy as np
import matplotlib.pyplot as plt
from sim import simulate
from step4_coin_game import q1

Ns = [100, 300, 1000, 3000, 10_000, 30_000, 100_000]
ests, ses = [], []
for n in Ns:
    e, s = simulate(q1, n, seed=42)
    ests.append(e); ses.append(s)
ests, ses = np.array(ests), np.array(ses)

plt.figure(figsize=(7, 4))
plt.semilogx(Ns, ests, 'o-', label='estimate')
plt.fill_between(Ns, ests - 1.96*ses, ests + 1.96*ses, alpha=0.2, label='95% CI')
plt.axhline(4/9, color='red', linestyle='--', label='exact 4/9')
plt.xlabel('N (log scale)')
plt.ylabel('P(player 1 wins)')
plt.legend()
plt.tight_layout()
plt.savefig('q1_convergence.png', dpi=120)
print("saved q1_convergence.png")