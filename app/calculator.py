
import math


def validate_number(value, name="value"):
    """Validate that the input is a finite integer or float."""

    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be an integer or float")

    if not math.isfinite(value):
        raise ValueError(f"{name} must be a finite number")

    return value


def add(a, b):
    a = validate_number(a, "a")
    b = validate_number(b, "b")
    return a + b


def subtract(a, b):
    a = validate_number(a, "a")
    b = validate_number(b, "b")
    return a - b


def multiply(a, b):
    a = validate_number(a, "a")
    b = validate_number(b, "b")
    return a * b


def divide(a, b):
    a = validate_number(a, "a")
    b = validate_number(b, "b")

    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")

    return a / b
