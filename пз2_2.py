def parallel_resistance(r1, r2, r3, r4):
    """Повертає загальний опір при паралельному з'єднанні:
    1/R = 1/R1 + 1/R2 + 1/R3 + 1/R4."""
    res = 1 / (1 / r1 + 1 / r2 + 1 / r3 + 1 / r4)
    return res


def main():
    # Введення опорів чотирьох резисторів, Ом
    R1 = float(input("R1 = "))
    R2 = float(input("R2 = "))
    R3 = float(input("R3 = "))
    R4 = float(input("R4 = "))

    # Виклик функції для обчислення загального опору
    R = parallel_resistance(R1, R2, R3, R4)

    # Виведення результату з точністю до двох знаків після коми
    print(f"Загальний опір: {R:.2f} Ом")


main()
