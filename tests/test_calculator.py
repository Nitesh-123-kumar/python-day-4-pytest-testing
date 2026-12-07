
import math
import pytest

from app.calculator import add, subtract, multiply, divide


# Test addition
def test_add():
    assert add(10, 5) == 15


def test_add_negative_numbers():
    assert add(-10, -5) == -15


def test_add_zero():
    assert add(10, 0) == 10


# Test subtraction
def test_subtract():
    assert subtract(10, 5) == 5


def test_subtract_negative_result():
    assert subtract(5, 10) == -5


# Test multiplication
def test_multiply():
    assert multiply(5, 4) == 20


def test_multiply_by_zero():
    assert multiply(10, 0) == 0


def test_multiply_negative_numbers():
    assert multiply(-5, 4) == -20


# Test division
def test_divide():
    assert divide(20, 5) == 4


def test_divide_decimal():
    assert divide(5, 2) == 2.5


def test_divide_negative_numbers():
    assert divide(-20, 5) == -4


def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        divide(10, 0)


# Test invalid inputs
@pytest.mark.parametrize("operation", [add, subtract, multiply, divide])
@pytest.mark.parametrize("bad_value", ["hello", None, True, False, [], {}])
def test_invalid_input(operation, bad_value):
    with pytest.raises(TypeError):
        operation(bad_value, 10)


# Test invalid second input
@pytest.mark.parametrize("operation", [add, subtract, multiply, divide])
def test_invalid_second_input(operation):
    with pytest.raises(TypeError):
        operation(10, "hello")


# Test infinite and NaN values
@pytest.mark.parametrize("bad_value", [math.inf, -math.inf, math.nan])
@pytest.mark.parametrize("operation", [add, subtract, multiply, divide])
def test_non_finite_input(operation, bad_value):
    with pytest.raises(ValueError):
        operation(bad_value, 10)


# Test very large numbers
def test_large_number_addition():
    assert add(10**100, 10**100) == 2 * 10**100


# Test floating-point calculations
def test_decimal_addition():
    assert math.isclose(add(0.1, 0.2), 0.3)
