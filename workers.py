import sys

def get_worker(reference_year):
    """Запросить корректную запись или вернуть None при ошибке ввода."""
    name = input("Фамилия и инициалы: ").strip()
    post = input("Должность: ").strip()
    try:
        year = int(input("Год приёма: "))
    except ValueError:
        print("Ошибка: год должен быть целым числом")
        return None
    if not name or not post or not 1 <= year <= reference_year:
        print("Ошибка: заполните поля и проверьте год приёма")
        return None
    return {"name": name, "post": post, "year": year}

def sort_workers(staff):
    """Вернуть новый список записей по имени без учёта регистра."""
    return sorted(staff, key=lambda worker: worker["name"].casefold())

def select_workers(staff, period, reference_year):
    """Вернуть записи со стажем строго больше period, не меняя staff."""
    return [
        worker for worker in staff
        if reference_year - worker["year"] > period
    ]

def display_workers(staff):
    """Вывести записи или сообщение о пустом списке; вернуть None."""
    if not staff:
        print("Список работников пуст")
        return
    for number, worker in enumerate(staff, start=1):
        print(
            f"{number}: {worker['name']} | "
            f"{worker['post']} | {worker['year']}"
        )

def display_help():
    """Вывести список команд."""
    print("add - добавить работника")
    print("list - вывести записи по алфавиту")
    print("select N - выбрать работников со стажем строго больше N")
    print("help - вывести справку")
    print("exit - завершить программу")

def main():
    """Организовать ввод команд и хранение списка работников."""
    try:
        reference_year = int(input("Отчётный год: "))
    except ValueError:
        print("Ошибка: год должен быть целым числом")
        return 1
    if not 1 <= reference_year <= 9999:
        print("Ошибка: год должен быть от 1 до 9999")
        return 1
    workers = []
    display_help()
    while True:
        parts = input("Команда: ").strip().split()
        if parts:
            parts[0] = parts[0].casefold()
        match parts:
            case []:
                continue
            case ["exit"]:
                return 0
            case ["add"]:
                worker = get_worker(reference_year)
                if worker is not None:
                    workers.append(worker)
                    workers = sort_workers(workers)
            case ["list"]:
                display_workers(workers)
            case ["select", period_text]:
                try:
                    period = int(period_text)
                except ValueError:
                    print("Ошибка: стаж должен быть целым числом")
                    continue
                if period < 0:
                    print("Ошибка: стаж не может быть отрицательным")
                    continue
                selected = select_workers(workers, period, reference_year)
                if selected:
                    display_workers(selected)
                else:
                    print("Работники с таким стажем не найдены")
            case ["help"]:
                display_help()
            case _:
                print("Неизвестная команда или неверное число аргументов")

if __name__ == "__main__":
    sys.exit(main())
