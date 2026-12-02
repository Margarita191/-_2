import math


def calc_f(a, b, c):
    """Обчислює значення f = ab + (b^a - sin c) / arctg a."""
    res = a * b + (b ** a - math.sin(c)) / math.atan(a)
    return res


def main():
    a = float(input("a = "))
    b = float(input("b = "))
    c = float(input("c = "))

    f = calc_f(a, b, c)

    print(f"f = {f:.3f}")


main()
