"""Experiment 2: Particle Swarm Optimization (PSO)
Problem: minimize the Sphere function f(x) = sum(x_i^2).
"""
import random

# ---- Parameters ----
N_PARTICLES = 20
DIM = 2
W = 0.7            # inertia weight
C1 = 1.5           # cognitive coefficient
C2 = 1.5           # social coefficient
MAX_ITER = 100
LOWER, UPPER = -10, 10


def f(x):
    return sum(v * v for v in x)


def pso():
    pos = [[random.uniform(LOWER, UPPER) for _ in range(DIM)] for _ in range(N_PARTICLES)]
    vel = [[random.uniform(-1, 1) for _ in range(DIM)] for _ in range(N_PARTICLES)]
    pbest = [p[:] for p in pos]
    pbest_val = [f(p) for p in pos]
    g_idx = pbest_val.index(min(pbest_val))
    gbest, gbest_val = pbest[g_idx][:], pbest_val[g_idx]

    for it in range(MAX_ITER):
        for i in range(N_PARTICLES):
            for d in range(DIM):
                r1, r2 = random.random(), random.random()
                vel[i][d] = (W * vel[i][d]
                             + C1 * r1 * (pbest[i][d] - pos[i][d])
                             + C2 * r2 * (gbest[d] - pos[i][d]))
                pos[i][d] += vel[i][d]
                pos[i][d] = max(LOWER, min(UPPER, pos[i][d]))
            val = f(pos[i])
            if val < pbest_val[i]:
                pbest[i], pbest_val[i] = pos[i][:], val
                if val < gbest_val:
                    gbest, gbest_val = pos[i][:], val
        if (it + 1) % 10 == 0:
            print(f"Iteration {it + 1:3d}: gbest value = {gbest_val:.8f}")
    return gbest, gbest_val


if __name__ == "__main__":
    random.seed(42)
    best, val = pso()
    print("\nGbest position:", [round(v, 6) for v in best])
    print("Gbest fitness :", val)
