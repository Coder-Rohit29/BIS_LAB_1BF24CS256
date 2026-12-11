"""Experiment 6: Parallel Cellular Algorithm
Cells are arranged on a toroidal grid. Each cell interacts with its Moore
neighbourhood (8 neighbours). All cells are updated SYNCHRONOUSLY
(double-buffering), which is what makes the update 'parallel'.
Problem: minimize the Sphere function f(x) = sum(x_i^2).
"""
import random

# ---- Parameters ----
ROWS, COLS = 5, 5            # grid size -> 25 cells
DIM = 2
MAX_ITER = 100
LOWER, UPPER = -10, 10
STEP = 0.5                   # random exploration step
LEARN = 0.5                  # attraction towards best neighbour


def f(x):
    return sum(v * v for v in x)


def neighbours(r, c):
    """Moore neighbourhood with wrap-around (toroidal grid)."""
    return [((r + dr) % ROWS, (c + dc) % COLS)
            for dr in (-1, 0, 1) for dc in (-1, 0, 1) if (dr, dc) != (0, 0)]


def parallel_cellular():
    grid = [[[random.uniform(LOWER, UPPER) for _ in range(DIM)]
             for _ in range(COLS)] for _ in range(ROWS)]
    best, best_fit = None, float("inf")

    for it in range(MAX_ITER):
        new_grid = [[None] * COLS for _ in range(ROWS)]   # next state buffer
        for r in range(ROWS):
            for c in range(COLS):
                cell = grid[r][c]
                # best neighbour (including itself)
                cand = [grid[nr][nc] for nr, nc in neighbours(r, c)] + [cell]
                nb_best = min(cand, key=f)
                # update rule: move towards best neighbour + small random move
                new = [cell[d] + LEARN * random.random() * (nb_best[d] - cell[d])
                       + random.uniform(-STEP, STEP) for d in range(DIM)]
                new = [max(LOWER, min(UPPER, v)) for v in new]
                new_grid[r][c] = new if f(new) < f(cell) else cell[:]
        grid = new_grid

        for row in grid:
            for cell in row:
                if f(cell) < best_fit:
                    best, best_fit = cell[:], f(cell)
        if (it + 1) % 10 == 0:
            print(f"Iteration {it + 1:3d}: best fitness = {best_fit:.10f}")
    return best, best_fit


if __name__ == "__main__":
    random.seed(42)
    b, bf = parallel_cellular()
    print("\nBest cell:", [round(v, 6) for v in b])
    print("Best fitness:", bf)
