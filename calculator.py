"""Simple calculator utilities."""


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return a / b


def calculate(a, operator, b):
    operations = {
        "+": add,
        "-": subtract,
        "*": multiply,
        "/": divide,
    }
    try:
        return operations[operator](a, b)
    except KeyError as exc:
        raise ValueError(f"Unsupported operator: {operator}") from exc
