# Implementation of Clonal Selection Algorithm in Python
# ------------------------------------------------------
# Goal:
# Find numbers closest to 50 (like 48, 49, 51, 53)

import random

# ------------------------------------------------------
# Step 1: Parameters
# ------------------------------------------------------

POPULATION_SIZE = 10
GENERATIONS = 6
CLONE_FACTOR = 3
MUTATION_RATE = 2        # how much to shift a number
TARGET = 50

# ------------------------------------------------------
# Step 2: Generate Initial Population
# (random integers between 1 and 100)
# ------------------------------------------------------

population = [random.randint(1, 100) for _ in range(POPULATION_SIZE)]

# ------------------------------------------------------
# Step 3: Fitness Function
# Higher fitness = closer to 50
# ------------------------------------------------------

def fitness(individual):
    return -abs(individual - TARGET)   # less distance = higher fitness

# ------------------------------------------------------
# Step 4: Clone
# ------------------------------------------------------

def clone_population(selected):
    clones = []
    for individual in selected:
        for _ in range(CLONE_FACTOR):
            clones.append(individual)
    return clones

# ------------------------------------------------------
# Step 5: Hypermutation
# Slightly shift the number
# ------------------------------------------------------

def mutate(individual):
    change = random.randint(-MUTATION_RATE, MUTATION_RATE)
    mutated = individual + change
    mutated = max(1, min(100, mutated))   # keep within bounds
    return mutated

# ------------------------------------------------------
# Step 6: Main Clonal Selection Process
# ------------------------------------------------------

for generation in range(GENERATIONS):

    # Sort by fitness (closest to 50 first)
    population.sort(key=fitness, reverse=True)

    # Select best
    selected = population[:POPULATION_SIZE // 2]

    # Clone
    clones = clone_population(selected)

    # Mutate
    mutated_clones = [mutate(clone) for clone in clones]

    # Combine + keep best
    population.extend(mutated_clones)
    population.sort(key=fitness, reverse=True)
    population = population[:POPULATION_SIZE]

    best = population[0]

    print(f"Generation {generation + 1}")
    print("Population    :", population)
    print("Best Number   :", best)
    print("Distance to 50:", abs(best - TARGET))
    print("-" * 50)

# ------------------------------------------------------
# Final Result
# ------------------------------------------------------

best_solution = population[0]

print("\nFinal Best Solution")
print("Best Number Found :", best_solution)
print("Distance to 50    :", abs(best_solution - TARGET))
print("Whole Population  :", sorted(population))