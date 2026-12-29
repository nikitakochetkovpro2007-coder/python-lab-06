import sys

def read_record():
    """Запросить поля измерения датчика и вернуть словарь либо None при ошибке."""
    sensor = input("Идентификатор датчика: ").strip()
    room = input("Помещение: ").strip()
    try:
        temperature = int(input("Температура (-100..100): "))
    except ValueError:
        print("Ошибка: температура должна быть целым числом")
        return None
    if not sensor or not room or not -100 <= temperature <= 100:
        print("Ошибка: проверьте заполнение полей и диапазон температуры (-100..100)")
        return None
    return {"sensor": sensor, "room": room, "temperature": temperature}

def sort_records(records):
    """Вернуть новый список записей, отсортированный лексикографически по sensor."""
    return sorted(records, key=lambda item: item["sensor"])

def select_records(records, room_query):
    """Вернуть новый список записей для указанного помещения без учёта регистра."""
    target = room_query.strip().casefold()
    return [
        item for item in records
        if item["room"].casefold() == target
    ]

def display_records(records):
    """Вывести список измерений или сообщение о пустом результате."""
    if not records:
        print("Записи не найдены")
        return
    for idx, item in enumerate(records, start=1):
        print(
            f"{idx}: Датчик {item['sensor']} | "
            f"Помещение: {item['room']} | Температура: {item['temperature']} °C"
        )

def display_help():
    """Вывести справку по доступным командам."""
    print("add - добавить измерение")
    print("list - вывести измерения по идентификаторам датчиков")
    print("select ПОМЕЩЕНИЕ - вывести измерения в указанном помещении")
    print("help - вывести справку")
    print("exit - завершить программу")

def run_direct_tests():
    """Выполнить прямые проверки чистых функций sort_records и select_records."""
    sample = [
        {"sensor": "S-02", "room": "Зал А", "temperature": 22},
        {"sensor": "S-01", "room": "Лаборатория 1", "temperature": 19},
        {"sensor": "S-01", "room": "Зал А", "temperature": 24},
    ]
    sorted_sample = sort_records(sample)
    assert [r["sensor"] for r in sorted_sample] == ["S-01", "S-01", "S-02"]
    assert [r["sensor"] for r in sample] == ["S-02", "S-01", "S-01"]  # исходный не изменён

    selected = select_records(sorted_sample, "зал а")
    assert len(selected) == 2 and selected[0]["temperature"] == 24
    assert select_records(sorted_sample, "Склад") == []

def main():
    """Управлять списком измерений и обработкой команд пользователя."""
    run_direct_tests()
    records = []
    display_help()
    while True:
        raw = input("Команда: ").strip()
        if not raw:
            continue
        parts = raw.split(maxsplit=1)
        command = parts[0].casefold()

        match command:
            case "exit" if len(parts) == 1:
                return 0
            case "add" if len(parts) == 1:
                rec = read_record()
                if rec is not None:
                    records.append(rec)
                    records = sort_records(records)
                    print("Измерение добавлено")
            case "list" if len(parts) == 1:
                display_records(records)
            case "select":
                if len(parts) < 2 or not parts[1].strip():
                    print("Ошибка: укажите помещение после команды select")
                    continue
                matched = select_records(records, parts[1])
                display_records(matched)
            case "help" if len(parts) == 1:
                display_help()
            case _:
                print("Неизвестная команда или неверное число аргументов")

if __name__ == "__main__":
    sys.exit(main())
