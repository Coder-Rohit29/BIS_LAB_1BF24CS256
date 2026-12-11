"""Experiment 1: Genetic Algorithm (GA)
Problem: maximize f(x) = x^2 for 0 <= x <= 31 (5-bit chromosome).
"""
import random

# ---- Parameters ----
POP_SIZE = 6
CHROM_LEN = 5
CROSSOVER_RATE = 0.8
MUTATION_RATE = 0.05
GENERATIONS = 30


def fitness(chrom):
    x = int("".join(map(str, chrom)), 2)
    return x * x


def init_population():
    return [[random.randint(0, 1) for _ in range(CHROM_LEN)] for _ in range(POP_SIZE)]


def selection(pop):
    """Roulette-wheel selection (fitness proportional)."""
    fits = [fitness(c) for c in pop]
    total = sum(fits)
    if total == 0:
        return random.choice(pop)[:]
    r = random.uniform(0, total)
    cum = 0
    for c, f in zip(pop, fits):
        cum += f
        if cum >= r:
            return c[:]
    return pop[-1][:]


def crossover(p1, p2):
    """Single-point crossover."""
    if random.random() < CROSSOVER_RATE:
        pt = random.randint(1, CHROM_LEN - 1)
        return p1[:pt] + p2[pt:], p2[:pt] + p1[pt:]
    return p1[:], p2[:]


def mutate(chrom):
    """Bit-flip mutation."""
    return [1 - g if random.random() < MUTATION_RATE else g for g in chrom]


def genetic_algorithm():
    pop = init_population()
    best = max(pop, key=fitness)[:]
    for gen in range(GENERATIONS):
        new_pop = [best[:]]  # elitism: keep best
        while len(new_pop) < POP_SIZE:
            p1, p2 = selection(pop), selection(pop)
            c1, c2 = crossover(p1, p2)
            new_pop.extend([mutate(c1), mutate(c2)])
        pop = new_pop[:POP_SIZE]
        gen_best = max(pop, key=fitness)
        if fitness(gen_best) > fitness(best):
            best = gen_best[:]
        print(f"Generation {gen + 1:2d}: best = {best}, "
              f"x = {int(''.join(map(str, best)), 2)}, fitness = {fitness(best)}")
    return best


if __name__ == "__main__":
    random.seed(42)
    b = genetic_algorithm()
    print("\nBest chromosome:", b)
    print("Best x:", int("".join(map(str, b)), 2), "| Fitness:", fitness(b))
