import math

def distances_from_reference(values, reference):
    """Вернуть список расстояний abs(x - reference) с помощью map и lambda."""
    return list(map(lambda x: abs(x - reference), values))

def distances_loop(values, reference):
    """Вернуть список расстояний с помощью обычного цикла for для проверки."""
    result = []
    for item in values:
        result.append(abs(item - reference))
    return result

def is_lists_close(first, second):
    """Проверить поэлементное равенство списков чисел с допуском 1e-9."""
    return len(first) == len(second) and all(
        math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-9)
        for a, b in zip(first, second)
    )

def main():
    """Проверить совпадение обоих способов и сохранность исходных данных."""
    test_cases = [
        ([1, 3, 8], 3),
        ([], 5),
        ([7], 7),
        ([-4, -1, 0, 4], -1),
        ([1.5, 2.75, 4.0], 2.5),
    ]
    for data, ref in test_cases:
        snapshot = list(data)
        res_lambda = distances_from_reference(data, ref)
        res_loop = distances_loop(data, ref)
        assert is_lists_close(res_lambda, res_loop)
        assert data == snapshot  # исходный список не изменён
        print(f"data={data}, ref={ref} -> {res_lambda} (совпадает: True)")

if __name__ == "__main__":
    main()
