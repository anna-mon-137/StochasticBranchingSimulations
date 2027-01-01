# Population Genetics Simulations

Python simulations of how a new mutation spreads through a population under natural selection, using two standard models:

- **Wright-Fisher model** (`WrightFisherSimulation.py`): a population of fixed size in which each generation is drawn from the previous one.
- **Discrete-time branching process** (`DiscreteTimeBranchingProcess.py`): a population where each individual has a random number of offspring, so population size is free to change.

Both of these are Markov processes.

I wrote these to learn the models behind population genetics and to practice scientific programming in Python.

## Wright-Fisher
Under this model, the population has a constant size. In each generation, every individual in the next generation is either a mutant or wild type. The chance of being a mutant depends on the previous mutant proportion `p` and the selection coefficient `s`:

```
p' = p(1 + s) / (p(1 + s) + (1 - p))
```

The number of mutants in the next generation is drawn from a binomial distribution with `N` trials and probability `p'` as the parameters. When `s = 0` this is pure genetic drift. Positive `s` means that the mutation is advantageous and negative `s` means that it is disadvantageous. The script runs several independent replicates and plots each trajectory of mutant percentage over time.

On the graph, you can see that if the percentage ever reaches 0 or 100, it permanently stays there. This is because if the population is entirely mutant or wildtype, that means that the other genotype has went extinct.

### Limitations of Wright Fisher
This model assumes random mating, static population sizes, and non-overlapping generations.

## Branching process
Mutants and wild-type individuals reproduce independently. For each generation, the next count is drawn from a Poisson distribution whose mean is the current count, multiplied by `(1 + s)` for mutants and by 1 for wild type. The population size is not fixed, so lineages can grow without limit or die out. The script plots one run of the mutant and wild-type counts together.

### Limitations of Branching Process
This model assumes unlimited resources, no mating between mutants and wild type individuals, non-overlapping generations.

## Requirements
- Python 3.12 or newer (the Wright-Fisher script uses `random.binomialvariate`)
- NumPy
- Matplotlib


## Running
Each script runs on its own:

```
python WrightFisherSimulation.py
python DiscreteTimeBranchingProcess.py
```

Parameters are set at the top of each file:

| Parameter | Meaning |
|---|---|
| `initialMutantCount` | Starting number of mutants in population |
| `initialWTCount` | Starting number of wild-type individuals (branching process) |
| `populationSize` | Fixed population size (Wright-Fisher) |
| `replicates` | Number of independent replicates (Wright-Fisher) |
| `nGenerations` | Number of generations to simulate |
| `selectionCoefficient` | Fitness advantage (`s > 0`) or disadvantage (`s < 0`) of the mutant |

Parameters can be edited to simulate different scenarios.
## Example output
### Wright-Fisher Model
<img width="640" height="480" alt="Figure_1" src="https://github.com/user-attachments/assets/97ad9ac5-8c0b-4bd7-a6ba-1ec6c6bb55ff" />

### Branching Process Model
<img width="470" height="353" alt="image" src="https://github.com/user-attachments/assets/60cc0951-36b8-4c41-9a0c-e680ee154785" />

