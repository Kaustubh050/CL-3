# Distributed Evolutionary Algorithm using DEAP and multiprocessing
# ---------------------------------------------------------------
# Install required library first:
# pip install deap

import random
from deap import base, creator, tools, algorithms
from multiprocessing import Pool

# ---------------------------------------------------------------
# Step 1: Define Fitness Function
# Goal: Maximize sum of bits in chromosome
# ---------------------------------------------------------------

creator.create("FitnessMax", base.Fitness, weights=(1.0,))
creator.create("Individual", list, fitness=creator.FitnessMax)

toolbox = base.Toolbox()

# Binary chromosome (0 or 1)
toolbox.register("attr_bool", random.randint, 0, 1)

# Individual of length 20
toolbox.register("individual",
                 tools.initRepeat,
                 creator.Individual,
                 toolbox.attr_bool,
                 20)

# Population
toolbox.register("population",
                 tools.initRepeat,
                 list,
                 toolbox.individual)

# ---------------------------------------------------------------
# Step 2: Fitness Evaluation
# ---------------------------------------------------------------

def evaluate(individual):
    return (sum(individual),)

toolbox.register("evaluate", evaluate)

# ---------------------------------------------------------------
# Step 3: Genetic Operators
# ---------------------------------------------------------------

# Two-point crossover
toolbox.register("mate", tools.cxTwoPoint)

# Flip-bit mutation
toolbox.register("mutate",
                 tools.mutFlipBit,
                 indpb=0.05)

# Tournament selection
toolbox.register("select",
                 tools.selTournament,
                 tournsize=3)

# ---------------------------------------------------------------
# Step 4: Main Function
# ---------------------------------------------------------------

def main():

    # Create multiprocessing pool
    pool = Pool()

    # Register parallel map function
    toolbox.register("map", pool.map)

    # Create population
    population = toolbox.population(n=100)

    # Statistics
    stats = tools.Statistics(lambda ind: ind.fitness.values)
    stats.register("avg", lambda x: sum(v[0] for v in x) / len(x))
    stats.register("max", lambda x: max(v[0] for v in x))

    # Hall of Fame
    hof = tools.HallOfFame(1)

    # Run Evolutionary Algorithm
    population, logbook = algorithms.eaSimple(
        population,
        toolbox,
        cxpb=0.5,     # crossover probability
        mutpb=0.2,    # mutation probability
        ngen=20,      # number of generations
        stats=stats,
        halloffame=hof,
        verbose=True
    )

    # Close pool
    pool.close()
    pool.join()

    # Best solution
    print("\nBest Individual:")
    print(hof[0])

    print("\nBest Fitness:")
    print(hof[0].fitness.values[0])

# ---------------------------------------------------------------
# Step 5: Run Program
# ---------------------------------------------------------------

if __name__ == "__main__":
    main()