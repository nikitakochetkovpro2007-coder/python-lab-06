import math
import sys

def median(*values):
    """Вернуть медиану конечных чисел или None для пустого набора."""
    if not values:
        return None
    for value in values:
        if type(value) not in (int, float):
            raise TypeError("Ожидаются int или float, кроме bool")
        if isinstance(value, float) and not math.isfinite(value):
            raise ValueError("Ожидаются конечные числа")
    ordered = sorted(values)
    middle = len(ordered) // 2
    if len(ordered) % 2:
        return ordered[middle]
    return ordered[middle - 1] / 2 + ordered[middle] / 2

def main():
    """Ввести числа одной строкой и вывести медиану."""
    try:
        values = [float(part) for part in input("Числа через пробел: ").split()]
        result = median(*values)
    except (TypeError, ValueError, OverflowError) as error:
        print(f"Ошибка: {error}")
        return 1
    if result is None:
        print("Нет данных")
    else:
        print(f"Медиана: {result}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
