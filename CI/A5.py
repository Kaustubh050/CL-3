import random

# ---------------------------------
# Distance Matrix
# ---------------------------------
distance = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]

cities = ['A', 'B', 'C', 'D']

num_cities = len(cities)

# ---------------------------------
# Initial Pheromone Matrix
# ---------------------------------
pheromone = [[1 for _ in range(num_cities)]
             for _ in range(num_cities)]

# Best solution
best_path = None
best_cost = float('inf')

# Number of ants
num_ants = 5

# Number of iterations
iterations = 5

# Evaporation rate
evaporation = 0.5

# ---------------------------------
# Ant Colony Optimization
# ---------------------------------
for iteration in range(iterations):

    print("\nIteration:", iteration + 1)

    all_paths = []

    for ant in range(num_ants):

        visited = [0]      # Start from city A
        unvisited = [1, 2, 3]
        cost = 0

        # -----------------------------
        # Build Path
        # -----------------------------
        while unvisited:

            current = visited[-1]

            # Select next city using pheromone probabilities
            weights = [pheromone[current][city]
                       for city in unvisited]

            next_city = random.choices(
                unvisited,
                weights=weights
            )[0]

            # Add distance
            cost += distance[current][next_city]

            # Move to next city
            visited.append(next_city)

            # Remove visited city
            unvisited.remove(next_city)

        # -----------------------------
        # Return to starting city
        # -----------------------------
        cost += distance[visited[-1]][0]

        visited.append(0)

        print("Path:",
              [cities[i] for i in visited],
              " Cost:", cost)

        all_paths.append((visited, cost))

        # Update best route
        if cost < best_cost:
            best_cost = cost
            best_path = visited

    # ---------------------------------
    # Pheromone Evaporation
    # ---------------------------------
    for i in range(num_cities):
        for j in range(num_cities):

            pheromone[i][j] *= (1 - evaporation)

    # ---------------------------------
    # Pheromone Update
    # ---------------------------------
    for path, cost in all_paths:

        for i in range(len(path) - 1):

            a = path[i]
            b = path[i + 1]

            pheromone[a][b] += 1 / cost

# ---------------------------------
# Final Result
# ---------------------------------
print("\nShortest Path:")

for i in best_path:
    print(cities[i], end=" ")

print("\nMinimum Distance:", best_cost)