

import random
import matplotlib.pyplot as plt

random.seed(42)

# Customer data: (Annual Income, Spending Score)
customers = [
    (20, 80), (25, 75), (30, 85), (35, 70), (40, 80),
    (70, 20), (75, 25), (80, 15), (85, 30), (90, 20)
]

K = 2
POPULATION_SIZE = 20
GENERATIONS = 50

# Calculate squared Euclidean distance
def distance(p1, p2):
    return (p1[0] - p2[0])**2 + (p1[1] - p2[1])**2

# Fitness function
def fitness(centers):
    return sum(
        min(distance(customer, center) for center in centers)
        for customer in customers
    )

# Initialize population
population = [
    random.sample(customers, K)
    for _ in range(POPULATION_SIZE)
]

# Genetic Algorithm
for generation in range(GENERATIONS):

    # Selection
    population.sort(key=fitness)
    new_population = [population[0]]

    while len(new_population) < POPULATION_SIZE:

        parent1 = random.choice(population[:10])
        parent2 = random.choice(population[:10])

        # Crossover
        child = [
            parent1[i] if random.random() < 0.5 else parent2[i]
            for i in range(K)
        ]

        # Mutation
        if random.random() < 0.2:
            index = random.randint(0, K - 1)
            child[index] = random.choice(customers)

        new_population.append(child)

    population = new_population

# Find best cluster centers
best = min(population, key=fitness)

# Assign customers to clusters
clusters = [[] for _ in range(K)]

for customer in customers:
    index = min(
        range(K),
        key=lambda i: distance(customer, best[i])
    )
    clusters[index].append(customer)

# Display results
print("Customer Segmentation Results")

for i in range(K):
    print("\nCluster", i + 1)
    print("Center:", best[i])
    print("Customers:", clusters[i])

print("\nMinimum Clustering Error:", fitness(best))

# Plot the clusters
for i, cluster in enumerate(clusters):
    x = [point[0] for point in cluster]
    y = [point[1] for point in cluster]
    plt.scatter(x, y, s=75, label=f"Cluster {i + 1}")

# Plot cluster centers
cx = [center[0] for center in best]
cy = [center[1] for center in best]
plt.scatter(cx, cy, marker="X", s=220,
            label="Cluster Centers")

# Label customers
for i, (x, y) in enumerate(customers, start=1):
    plt.annotate(f"C{i}", (x, y), xytext=(5, 5),
                 textcoords="offset points")

plt.title("Customer Segmentation Using Genetic Algorithm")
plt.xlabel("Annual Income")
plt.ylabel("Spending Score")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()