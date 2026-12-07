VERSION = "0.1.0"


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
    print(f"Консольный калькулятор v{VERSION}")


if __name__ == "__main__":
    main()