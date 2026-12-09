
import random

# Input traffic density
north = int(input("Enter no of vehicles in North: "))
south = int(input("Enter no of vehicles in South: "))
east = int(input("Enter no of vehicles in East: "))
west = int(input("Enter no of vehicles in West: "))

traffic = [north, south, east, west]

# Signal parameters
total_cycle = 120
min_green = 10
max_green = 60

# PCA parameters
population_size = 16
generations = 100
mutation_rate = 0.8

# Create valid signal timing
def create_solution():
    timing = [min_green] * 4
    remaining = total_cycle - sum(timing)

    while remaining > 0:
        i = random.randrange(4)

        if timing[i] < max_green:
            timing[i] += 1
            remaining -= 1

    return timing


# Fitness function
def fitness(timing):
    total_vehicles = sum(traffic)

    if total_vehicles == 0:
        return 0

    waiting = 0

    for i in range(4):
        red_time = total_cycle - timing[i]
        waiting += traffic[i] * red_time / 2

    return waiting / total_vehicles


# Initialize cellular population
grid = [
    [create_solution() for _ in range(4)]
    for _ in range(4)
]


# Get neighboring cells
def neighbors(r, c):
    return [
        ((r-1) % 4, c),
        ((r+1) % 4, c),
        (r, (c-1) % 4),
        (r, (c+1) % 4)
    ]


# PCA optimization
print("\nStarting PCA...\n")

best_solution = None
best_fitness = float("inf")

for generation in range(generations):

    new_grid = [
        [None for _ in range(4)]
        for _ in range(4)
    ]

    for r in range(4):
        for c in range(4):

            candidates = [grid[r][c]]

            for nr, nc in neighbors(r, c):
                candidates.append(grid[nr][nc])

            parent = min(candidates, key=fitness)
            child = parent.copy()

            # Mutation
            if random.random() < mutation_rate:
                i, j = random.sample(range(4), 2)

                if child[i] > min_green and child[j] < max_green:
                    child[i] -= 1
                    child[j] += 1

            if fitness(child) < fitness(grid[r][c]):
                new_grid[r][c] = child
            else:
                new_grid[r][c] = grid[r][c].copy()

    grid = new_grid

    for row in grid:
        for solution in row:
            if fitness(solution) < best_fitness:
                best_fitness = fitness(solution)
                best_solution = solution.copy()


# Display optimized timings
print("OPTIMIZED TRAFFIC SIGNAL TIMING")

directions = ["North", "South", "East", "West"]

for i in range(4):
    print(
        directions[i],
        ":", best_solution[i], "seconds"
    )

print("\nTotal Green Time:",
      sum(best_solution), "seconds")

print("PCA Optimization Completed!")
