def count_substring(text, sub):
    """Рекурсивно вернуть число неперекрывающихся вхождений sub в text."""
    if type(text) is not str or type(sub) is not str:
        raise TypeError("Ожидаются строковые аргументы")
    if not sub or len(text) > 100:
        raise ValueError("Подстрока должна быть непустой, а длина текста <= 100")

    if len(text) < len(sub):
        return 0
    if text.startswith(sub):
        return 1 + count_substring(text[len(sub):], sub)
    return count_substring(text[1:], sub)

def main():
    """Проверить count_substring на граничных и обычных тестах."""
    assert count_substring("banana", "ana") == 1
    assert count_substring("aaaa", "aa") == 2
    assert count_substring("", "a") == 0
    assert count_substring("python", "java") == 0
    assert count_substring("ababa", "aba") == 1
    print("count_substring('banana', 'ana') =", count_substring("banana", "ana"))
    print("count_substring('aaaa', 'aa') =", count_substring("aaaa", "aa"))

if __name__ == "__main__":
    main()
