
import random
import math

# Take input from user
n = int(input("Enter number of customers: "))
v = int(input("Enter number of vehicles: "))
capacity = int(input("Enter vehicle capacity: "))

customers = [(0, 0, 0)]  # Depot

for i in range(n):
    print("\nCustomer", i + 1)

    x = float(input("Enter X coordinate: "))
    y = float(input("Enter Y coordinate: "))
    demand = int(input("Enter delivery demand: "))

    customers.append((x, y, demand))

# Distance calculation
def distance(a, b):
    x1, y1, _ = customers[a]
    x2, y2, _ = customers[b]

    return math.sqrt(
        (x1 - x2)**2 + (y1 - y2)**2
    )


# Expression chromosome
# Priority = distance + demand_weight * demand
def priority(customer, current, gene):
    dist = distance(customer, current)
    demand = customers[customer][2]

    return gene[0] * dist + gene[1] * demand


# Create routes
def create_routes(gene):
    unvisited = set(range(1, len(customers)))
    routes = []

    for vehicle in range(v):
        route = [0]
        load = 0
        current = 0

        while unvisited:
            possible = [
                c for c in unvisited
                if load + customers[c][2] <= capacity
            ]

            if not possible:
                break

            next_customer = min(
                possible,
                key=lambda c: priority(c, current, gene)
            )

            route.append(next_customer)
            load += customers[next_customer][2]
            unvisited.remove(next_customer)
            current = next_customer

        route.append(0)
        routes.append(route)

    return routes, len(unvisited)


# Fitness calculation
def fitness(gene):
    routes, unserved = create_routes(gene)

    total_distance = 0

    for route in routes:
        for i in range(len(route) - 1):
            total_distance += distance(
                route[i], route[i + 1]
            )

    # Penalize customers who are not served
    return total_distance + unserved * 10000


# Initialize population
population_size = 50
generations = 100

population = [
    [random.uniform(0, 5), random.uniform(0, 5)]
    for _ in range(population_size)
]

# Evolution process
for generation in range(generations):

    population.sort(key=fitness)

    new_population = population[:5]

    while len(new_population) < population_size:

        parent = random.choice(population[:20])

        child = parent.copy()

        # Mutation
        if random.random() < 0.3:
            child[0] += random.uniform(-0.5, 0.5)
            child[1] += random.uniform(-0.5, 0.5)

        child = [max(0, gene) for gene in child]

        new_population.append(child)

    population = new_population

    if generation % 10 == 0:
        print(
            "Generation:", generation,
            "Fitness:", round(fitness(population[0]), 2)
        )


# Display best solution
best_gene = min(population, key=fitness)

best_routes, unserved = create_routes(best_gene)

print("\nOPTIMAL VEHICLE ROUTES")

for i, route in enumerate(best_routes):

    print("\nVehicle", i + 1, ":", end=" ")

    print(" -> ".join(map(str, route)))

    load = sum(
        customers[c][2] for c in route
    )

    route_distance = sum(
        distance(route[j], route[j+1])
        for j in range(len(route)-1)
    )

    print("Total Load:", load)
    print("Distance:", round(route_distance, 2))

print("\nTotal Distance:", round(
    sum(
        sum(distance(r[j], r[j+1])
            for j in range(len(r)-1))
        for r in best_routes
    ), 2
))

print("Unserved Customers:", unserved)
print("Best Expression Coefficients:", best_gene)
