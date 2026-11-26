from datetime import datetime


def main():
    name = input("Як вас звати? ").strip()

    if not name:
        name = "друже"

    print(f"Привіт, {name}! Радий вас бачити.")

    now = datetime.now()
    print(f"Поточний час: {now.strftime('%H:%M:%S')}")
    print(f"Сьогоднішня дата: {now.strftime('%d.%m.%Y')}")


if __name__ == "__main__":
    main()
    