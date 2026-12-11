"""Experiment 3: Ant Colony Optimization (ACO)
Problem: Travelling Salesman Problem (shortest tour through all cities).
"""
import math
import random

# ---- Parameters ----
N_ANTS = 10
ALPHA = 1.0          # importance of pheromone
BETA = 3.0           # importance of heuristic (1/distance)
RHO = 0.5            # evaporation rate
Q = 100              # pheromone deposit constant
INIT_PHEROMONE = 1.0
MAX_ITER = 50

CITIES = [(0, 0), (2, 6), (5, 2), (6, 6), (8, 3), (1, 3), (4, 8)]
N = len(CITIES)


def dist(a, b):
    return math.dist(CITIES[a], CITIES[b])


DIST = [[dist(i, j) for j in range(N)] for i in range(N)]


def tour_length(tour):
    return sum(DIST[tour[i]][tour[(i + 1) % N]] for i in range(N))


def choose_next(cur, unvisited, pher):
    weights = []
    for j in unvisited:
        tau = pher[cur][j] ** ALPHA
        eta = (1.0 / DIST[cur][j]) ** BETA
        weights.append(tau * eta)
    total = sum(weights)
    probs = [w / total for w in weights]
    return random.choices(unvisited, weights=probs)[0]


def aco():
    pher = [[INIT_PHEROMONE] * N for _ in range(N)]
    best_tour, best_len = None, float("inf")

    for it in range(MAX_ITER):
        all_tours = []
        for _ in range(N_ANTS):
            start = random.randrange(N)
            tour = [start]
            unvisited = [c for c in range(N) if c != start]
            while unvisited:
                nxt = choose_next(tour[-1], unvisited, pher)
                tour.append(nxt)
                unvisited.remove(nxt)
            L = tour_length(tour)
            all_tours.append((tour, L))
            if L < best_len:
                best_tour, best_len = tour[:], L

        # evaporation
        for i in range(N):
            for j in range(N):
                pher[i][j] *= (1 - RHO)
        # deposit
        for tour, L in all_tours:
            for i in range(N):
                a, b = tour[i], tour[(i + 1) % N]
                pher[a][b] += Q / L
                pher[b][a] += Q / L

        if (it + 1) % 10 == 0:
            print(f"Iteration {it + 1:2d}: best distance = {best_len:.4f}")
    return best_tour, best_len


if __name__ == "__main__":
    random.seed(42)
    tour, length = aco()
    print("\nBest route:", " -> ".join(map(str, tour + [tour[0]])))
    print("Best distance:", round(length, 4))
