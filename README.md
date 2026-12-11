# BIS Lab – Bio-Inspired Systems (BMSCE)

Python implementations of the seven lab experiments. Pure Python 3, no external libraries.

| # | File | Algorithm | Problem solved |
|---|------|-----------|----------------|
| 1 | `1_genetic_algorithm.py` | Genetic Algorithm | Maximize f(x) = x² (0–31) |
| 2 | `2_particle_swarm_optimization.py` | PSO | Minimize Sphere function |
| 3 | `3_ant_colony_optimization.py` | ACO | Travelling Salesman Problem |
| 4 | `4_cuckoo_search.py` | Cuckoo Search | Minimize Sphere function |
| 5 | `5_grey_wolf_optimizer.py` | GWO | Minimize Sphere function |
| 6 | `6_parallel_cellular_algorithm.py` | Parallel Cellular Algorithm | Minimize Sphere function |
| 7 | `7_gene_expression_algorithm.py` | Gene Expression Algorithm | Minimize Sphere function |

## Run
```bash
python 1_genetic_algorithm.py
```
Each script prints progress and the best solution found. A fixed random seed (42) is used so results are reproducible; remove `random.seed(42)` for different runs.
