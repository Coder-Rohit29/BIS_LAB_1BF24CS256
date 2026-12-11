"""Experiment 4: Cuckoo Search (CS)
Problem: minimize the Sphere function f(x) = sum(x_i^2).
"""
import math
import random

# ---- Parameters ----
N_NESTS = 15
DIM = 2
PA = 0.25            # discovery probability
MAX_ITER = 100
LOWER, UPPER = -10, 10
ALPHA_STEP = 0.01
BETA_LEVY = 1.5


def f(x):
    return sum(v * v for v in x)


def levy_step():
    """Levy flight step using Mantegna's algorithm."""
    sigma = (math.gamma(1 + BETA_LEVY) * math.sin(math.pi * BETA_LEVY / 2)
             / (math.gamma((1 + BETA_LEVY) / 2) * BETA_LEVY
                * 2 ** ((BETA_LEVY - 1) / 2))) ** (1 / BETA_LEVY)
    u = [random.gauss(0, sigma) for _ in range(DIM)]
    v = [random.gauss(0, 1) for _ in range(DIM)]
    return [u[i] / abs(v[i]) ** (1 / BETA_LEVY) for i in range(DIM)]


def clip(x):
    return [max(LOWER, min(UPPER, v)) for v in x]


def cuckoo_search():
    nests = [[random.uniform(LOWER, UPPER) for _ in range(DIM)] for _ in range(N_NESTS)]
    fit = [f(n) for n in nests]
    bi = fit.index(min(fit))
    best, best_fit = nests[bi][:], fit[bi]

    for it in range(MAX_ITER):
        # Generate new solutions via Levy flight
        for i in range(N_NESTS):
            step = levy_step()
            new = clip([nests[i][d] + ALPHA_STEP * step[d] * (nests[i][d] - best[d])
                        + ALPHA_STEP * step[d] for d in range(DIM)])
            j = random.randrange(N_NESTS)       # random nest to compare with
            nf = f(new)
            if nf < fit[j]:
                nests[j], fit[j] = new, nf

        # Abandon a fraction Pa of the worst nests
        n_abandon = int(PA * N_NESTS)
        worst = sorted(range(N_NESTS), key=lambda k: fit[k], reverse=True)[:n_abandon]
        for k in worst:
            nests[k] = [random.uniform(LOWER, UPPER) for _ in range(DIM)]
            fit[k] = f(nests[k])

        # Update best
        bi = fit.index(min(fit))
        if fit[bi] < best_fit:
            best, best_fit = nests[bi][:], fit[bi]
        if (it + 1) % 10 == 0:
            print(f"Iteration {it + 1:3d}: best fitness = {best_fit:.8f}")
    return best, best_fit


if __name__ == "__main__":
    random.seed(42)
    b, bf = cuckoo_search()
    print("\nBest nest:", [round(v, 6) for v in b])
    print("Best fitness:", bf)
