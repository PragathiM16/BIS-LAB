



import random
import tkinter as tk
import math

random.seed(42)

# Objective function
def fitness(x):
    return x**2 + 5 * math.sin(3*x)

# Initialize wolves
wolves = [random.uniform(-10, 10) for i in range(10)]

iterations = 50

best_history = []
average_history = []

# Store best solution
best_position = min(wolves, key=fitness)
best_score = fitness(best_position)

# GWO algorithm
for t in range(iterations):

    ranked = sorted(wolves, key=fitness)

    alpha = ranked[0]
    beta = ranked[1]
    delta = ranked[2]

    a = 2 - 2*t/iterations

    new_wolves = []

    for wolf in wolves:

        positions = []

        for leader in [alpha, beta, delta]:

            A = 2*a*random.random() - a
            C = 2*random.random()

            D = abs(C*leader - wolf)

            positions.append(leader - A*D)

        new_wolf = sum(positions)/3
        new_wolf = max(-10, min(10, new_wolf))

        new_wolves.append(new_wolf)

    wolves = new_wolves

    # Evaluate new population
    scores = [fitness(x) for x in wolves]

    # Preserve global best
    current_index = scores.index(min(scores))

    if scores[current_index] < best_score:
        best_score = scores[current_index]
        best_position = wolves[current_index]

    best_history.append(best_score)
    average_history.append(sum(scores)/len(scores))

# FINAL DATA ANALYSIS
print("\n====== GWO DATA ANALYSIS ======")

print("Objective Function: x^2 + 5*sin(3*x)")
print("Number of Wolves:", len(wolves))
print("Total Iterations:", iterations)

print("\n====== FINAL WOLF DATA ======")

for i, wolf in enumerate(wolves):
    print("Wolf", i+1,
          "| Position:", round(wolf, 5),
          "| Fitness:", round(fitness(wolf), 5))

print("\n====== BEST SOLUTION ======")

print("Best Position:", round(best_position, 6))
print("Best Fitness:", round(best_score, 6))
print("Average Fitness:",
      round(sum(fitness(x) for x in wolves)/len(wolves), 6))

# GRAPHICAL OUTPUT
root = tk.Tk()
root.title("GWO Data Analysis")
root.geometry("850x750")
root.configure(bg="white")

tk.Label(root, text="GREY WOLF OPTIMIZER",
         font=("Arial", 18, "bold"),
         bg="white").pack(pady=10)

result = (
    "Best Position: " + str(round(best_position, 6)) +
    "\nBest Fitness: " + str(round(best_score, 6)) +
    "\nNumber of Wolves: 10"
)

tk.Label(root, text=result,
         font=("Arial", 12, "bold"),
         bg="white").pack(pady=10)

# Graph drawing function
def draw_graph(canvas, values, title, xlabel, ylabel, color):

    width = 750
    height = 240

    left, right, top, bottom = 65, 20, 35, 45
    pw = width-left-right
    ph = height-top-bottom

    low = min(values)
    high = max(values)

    if high == low:
        high = low + 1

    margin = (high-low)*0.1
    low -= margin
    high += margin

    canvas.create_text(width/2, 15, text=title,
                       font=("Arial", 13, "bold"))

    # Grid
    for i in range(6):
        y = top+i*ph/5
        value = high-(high-low)*i/5

        canvas.create_line(left, y, width-right, y,
                           fill="lightgray")
        canvas.create_text(left-30, y,
                           text=round(value, 2))

    # Axes
    canvas.create_line(left, top, left, height-bottom)
    canvas.create_line(left, height-bottom,
                       width-right, height-bottom)

    # X-axis labels
    for i in range(6):
        x = left+i*pw/5
        label = round((len(values)-1)*i/5)+1
        canvas.create_text(x, height-bottom+15,
                           text=str(label))

    canvas.create_text(width/2, height-8, text=xlabel)
    canvas.create_text(15, height/2, text=ylabel, angle=90)

    # Plot line
    points = []

    for i, value in enumerate(values):
        x = left+i*pw/(len(values)-1)
        y = height-bottom-(value-low)/(high-low)*ph
        points.extend([x, y])

    canvas.create_line(*points, fill=color, width=2)

# Graph 1: Convergence
canvas1 = tk.Canvas(root, width=750, height=240,
                    bg="white", highlightthickness=0)
canvas1.pack()

draw_graph(canvas1, best_history,
           "GWO Convergence Graph",
           "Iteration Number", "Best Fitness", "blue")

# Graph 2: Final wolf fitness
canvas2 = tk.Canvas(root, width=750, height=240,
                    bg="white", highlightthickness=0)
canvas2.pack()

draw_graph(canvas2, [fitness(x) for x in wolves],
           "Final Wolf Fitness",
           "Wolf Number", "Fitness Value", "green")

root.mainloop()
