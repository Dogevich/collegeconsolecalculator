VERSION = "0.1.1"


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("На ноль делить нельзя")
    return a / b


def main():
    operations = {
        "1": ("сложение", add),
        "2": ("вычитание", subtract),
        "3": ("умножение", multiply),
        "4": ("деление", divide),
    }

    print(f"Консольный калькулятор v{VERSION}")

    while True:
        print("\n1 — сложение")
        print("2 — вычитание")
        print("3 — умножение")
        print("4 — деление")
        print("0 — выход")

        choice = input("Выберите действие: ")

        if choice == "0":
            print("До свидания!")
            break

        if choice not in operations:
            print("Неизвестная команда.")
            continue

        try:
            a = float(input("Первое число: "))
            b = float(input("Второе число: "))
            name, operation = operations[choice]
            print(f"Результат ({name}): {operation(a, b)}")
        except ValueError as error:
            print(f"Ошибка: {error}")


if __name__ == "__main__":
    main()