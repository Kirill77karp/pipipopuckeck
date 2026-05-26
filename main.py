from simplex import objective_function, print_constraints, solve

def main():
    print("=== Симплекс-задача ===\n")
    print_constraints()

    x1, x2, z = solve()

    print(f"\nОптимальное решение: ")
    print(f"x1 = {x1}")
    print(f"x2 = {x2}")
    print(f"Zmax = {z}")

main()