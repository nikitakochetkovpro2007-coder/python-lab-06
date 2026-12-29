import math
import sys

def rectangle_area(width, height):
    """Вернуть площадь прямоугольника с положительными сторонами."""
    return width * height

def triangle_area(base, height):
    """Вернуть площадь треугольника по основанию и высоте."""
    return base * height / 2

def circle_area(radius):
    """Вернуть площадь круга по положительному радиусу."""
    return math.pi * radius ** 2

def cylinder_areas(radius, height):
    """Вернуть кортеж площадей боковой и полной поверхности цилиндра."""
    side = 2 * math.pi * radius * height
    return side, side + 2 * circle_area(radius)

def main():
    """Запросить параметры фигуры и вывести площадь."""
    figure = input("Фигура: rectangle, triangle, circle, cylinder: ").strip()
    if figure not in {"rectangle", "triangle", "circle", "cylinder"}:
        print("Неизвестная фигура")
        return 1
    try:
        first = float(input("Радиус или первая сторона: "))
        second = None
        if figure != "circle":
            second = float(input("Высота или вторая сторона: "))
    except ValueError:
        print("Ошибка: введите числа")
        return 1
    dimensions = [first] if second is None else [first, second]
    if any(not math.isfinite(value) or value <= 0 for value in dimensions):
        print("Ошибка: размеры должны быть конечными и положительными")
        return 1
    match figure:
        case "rectangle":
            print(f"Площадь: {rectangle_area(first, second):.2f}")
        case "triangle":
            print(f"Площадь: {triangle_area(first, second):.2f}")
        case "circle":
            print(f"Площадь: {circle_area(first):.2f}")
        case "cylinder":
            side, full = cylinder_areas(first, second)
            print(f"Боковая: {side:.2f}; полная: {full:.2f}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
