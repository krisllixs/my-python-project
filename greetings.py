import sys
from datetime import datetime
from pathlib import Path

# Шлях до файлу з іменами відносно розташування скрипта
DEFAULT_NAMES_FILE = Path(__file__).parent / "data" / "names.txt"


def greet(name):
    """Виводить персоналізоване привітання."""
    print(f"Привіт, {name}! Радий вас бачити.")


def read_names(path):
    """Повертає список імен з файлу (по одному в рядку), без порожніх рядків."""
    with open(path, encoding="utf-8") as file:
        return [line.strip() for line in file if line.strip()]


def show_time():
    """Показує поточні дату й час."""
    now = datetime.now()
    print(f"Поточний час: {now:%H:%M:%S}")
    print(f"Сьогоднішня дата: {now:%d.%m.%Y}")


def main():
    # 1. Привітання користувача
    name = input("Як вас звати? ").strip() or "друже"
    greet(name)

    # 2. Привітання імен з файлу
    path = Path(sys.argv[1]).expanduser() if len(sys.argv) > 1 else DEFAULT_NAMES_FILE
    if path.is_dir():  # якщо вказано папку, беремо names.txt з неї
        path = path / "names.txt"
    print(f"\nІмена з файлу {path}:")
    try:
        names = read_names(path)
    except FileNotFoundError:
        print(f"Файл '{path}' не знайдено.")
        sys.exit(1)

    if not names:
        print("Файл порожній.")
    for file_name in names:
        greet(file_name)

    # 3. Поточний час
    print()
    show_time()


if __name__ == "__main__":
    main()
#введіть справжнє ім'я користувача
