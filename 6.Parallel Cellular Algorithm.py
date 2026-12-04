




import random

# Grayscale image
img = [
    [20, 30, 40, 50, 60],
    [25, 35, 45, 55, 65],
    [100, 110, 120, 130, 140],
    [150, 160, 170, 180, 190],
    [200, 210, 220, 230, 240]
]

pixels = [p for row in img for p in row]

# Fitness function
def fitness(t, mode):
    c1 = [p for p in pixels if p <= t]
    c2 = [p for p in pixels if p > t]

    if not c1 or not c2:
        return 999999 if mode == "min" else 0

    m1 = sum(c1) / len(c1)
    m2 = sum(c2) / len(c2)

    if mode == "min":
        v1 = sum((p-m1)**2 for p in c1) / len(c1)
        v2 = sum((p-m2)**2 for p in c2) / len(c2)
        return (len(c1)*v1 + len(c2)*v2) / len(pixels)

    else:
        w1 = len(c1) / len(pixels)
        w2 = len(c2) / len(pixels)
        return w1 * w2 * (m1-m2)**2


# Cellular Automata Optimization
def optimize(mode):

    cells = [[random.randint(1, 254) for j in range(5)]
             for i in range(5)]

    for iteration in range(100):

        new_cells = [row[:] for row in cells]

        for i in range(5):
            for j in range(5):

                neighbors = []

                for di, dj in [(-1,0), (1,0), (0,-1), (0,1)]:
                    ni, nj = i+di, j+dj

                    if 0 <= ni < 5 and 0 <= nj < 5:
                        neighbors.append(cells[ni][nj])

                candidates = [cells[i][j]] + neighbors
                candidates.append(random.randint(1, 254))

                if mode == "min":
                    new_cells[i][j] = min(
                        candidates, key=lambda x: fitness(x, mode))
                else:
                    new_cells[i][j] = max(
                        candidates, key=lambda x: fitness(x, mode))

        cells = new_cells

    # Find global best threshold
    all_cells = [x for row in cells for x in row]

    if mode == "min":
        return min(all_cells, key=lambda x: fitness(x, mode))
    else:
        return max(all_cells, key=lambda x: fitness(x, mode))


# Run minimization and maximization
min_threshold = optimize("min")
max_threshold = optimize("max")

# Display minimization
print("MINIMIZATION")
print("Optimal Threshold:", min_threshold)
print("Fitness Value:", fitness(min_threshold, "min"))
print("Segmented Image:")

for row in img:
    print([255 if p > min_threshold else 0 for p in row])

# Display maximization
print("\nMAXIMIZATION")
print("Optimal Threshold:", max_threshold)
print("Fitness Value:", fitness(max_threshold, "max"))
print("Segmented Image:")

for row in img:
    print([255 if p > max_threshold else 0 for p in row])
