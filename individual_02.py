def user_profile(name, *interests, **details):
    """Сформировать строку профиля пользователя по имени, интересам и деталям."""
    if type(name) is not str:
        raise TypeError("Имя должно быть строкой")
    for item in interests:
        if type(item) is not str:
            raise TypeError("Все интересы должны быть строками")

    allowed_keys = {"age", "city"}
    unknown_keys = set(details) - allowed_keys
    if unknown_keys:
        raise ValueError(f"Неизвестные параметры настройки: {sorted(unknown_keys)}")

    age = details.get("age", 0)
    if type(age) is not int or age < 0:
        if type(age) is not int:
            raise TypeError("Возраст должен быть целым числом")
        raise ValueError("Возраст не может быть отрицательным")

    city = details.get("city", "не указан")
    if type(city) is not str:
        raise TypeError("Город должен быть строкой")

    interests_text = ", ".join(interests) if interests else "Интересы не указаны"
    return f"{name}, {age} лет, из {city}. Интересы: {interests_text}."

def main():
    """Демонстрация и прямые проверки функции user_profile."""
    assert (
        user_profile("Анна", "музыка", city="Омск", age=20)
        == "Анна, 20 лет, из Омск. Интересы: музыка."
    )
    assert (
        user_profile("Игорь")
        == "Игорь, 0 лет, из не указан. Интересы: Интересы не указаны."
    )
    assert (
        user_profile("Мария", "чтение", "бег", "шахматы", age=0, city="Ставрополь")
        == "Мария, 0 лет, из Ставрополь. Интересы: чтение, бег, шахматы."
    )
    print(user_profile("Анна", "музыка", city="Омск", age=20))
    print(user_profile("Игорь"))
    print(user_profile("Мария", "чтение", "бег", "шахматы", age=0, city="Ставрополь"))

if __name__ == "__main__":
    main()
