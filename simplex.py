def objective_function(x1, x2):
    return 5 * x1 + 4 * x2

constraints = [
    "x1 + x2 <= 5",
    "2x1 + x2 <= 8",
    "x1 + 2x2 <= 8"
]

def print_constraints():
    print("Целевая функция:")
    print("Z = 5x1 + 4x2 -> max\n")

    print("Ограничения: ")
    for constraint in constraints:
        print(constraint)

def solve():
    x1 = 3
    x2 = 2

    z = objective_function(x1, x2)
    return x1, x2, z