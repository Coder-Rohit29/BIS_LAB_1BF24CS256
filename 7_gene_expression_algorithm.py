"""Experiment 7: Gene Expression Algorithm (GEA)
Genotype  : binary genetic sequence (genes).
Phenotype : real-valued variables obtained by GENE EXPRESSION (decoding).
Problem   : minimize the Sphere function f(x, y) = x^2 + y^2.
"""
import random

# ---- Parameters ----
POP_SIZE = 30
BITS_PER_VAR = 12
N_VARS = 2
N_GENES = BITS_PER_VAR * N_VARS
CROSSOVER_RATE = 0.8
MUTATION_RATE = 0.02
GENERATIONS = 100
LOWER, UPPER = -10, 10


def express(sequence):
    """GENE EXPRESSION: translate a genetic sequence into real variables."""
    vars_ = []
    for v in range(N_VARS):
        bits = sequence[v * BITS_PER_VAR:(v + 1) * BITS_PER_VAR]
        integer = int("".join(map(str, bits)), 2)
        vars_.append(LOWER + integer * (UPPER - LOWER) / (2 ** BITS_PER_VAR - 1))
    return vars_


def fitness(sequence):
    x = express(sequence)
    return sum(v * v for v in x)          # lower is better


def select(pop):
    """Tournament selection (size 3)."""
    return min(random.sample(pop, 3), key=fitness)[:]


def crossover(p1, p2):
    if random.random() < CROSSOVER_RATE:
        pt = random.randint(1, N_GENES - 1)
        return p1[:pt] + p2[pt:], p2[:pt] + p1[pt:]
    return p1[:], p2[:]


def mutate(seq):
    return [1 - g if random.random() < MUTATION_RATE else g for g in seq]


def gea():
    pop = [[random.randint(0, 1) for _ in range(N_GENES)] for _ in range(POP_SIZE)]
    best = min(pop, key=fitness)[:]
    for gen in range(GENERATIONS):
        new_pop = [best[:]]                                   # elitism
        while len(new_pop) < POP_SIZE:
            c1, c2 = crossover(select(pop), select(pop))      # selection + crossover
            new_pop.extend([mutate(c1), mutate(c2)])          # mutation
        pop = new_pop[:POP_SIZE]
        # gene expression happens inside fitness() -> express()
        gb = min(pop, key=fitness)
        if fitness(gb) < fitness(best):
            best = gb[:]
        if (gen + 1) % 10 == 0:
            print(f"Generation {gen + 1:3d}: best fitness = {fitness(best):.8f}")
    return best


if __name__ == "__main__":
    random.seed(42)
    b = gea()
    print("\nBest genetic sequence:", "".join(map(str, b)))
    print("Expressed solution (x, y):", [round(v, 5) for v in express(b)])
    print("Best fitness:", fitness(b))
