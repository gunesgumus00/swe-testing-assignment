import pytest
from core.logic import add, subtract, multiply, divide

def test_add_positive_numbers():
    assert add(5, 3) == 8

def test_add_negative_numbers():
    assert add(-5, -3) == -8

def test_subtract_numbers():
    assert subtract(10, 4) == 6

def test_subtract_large_numbers():
    assert subtract(1000000, 999999) == 1

def test_multiply_numbers():
    assert multiply(6, 7) == 42

def test_multiply_decimal_numbers():
    assert pytest.approx(multiply(2.5, 4.0)) == 10.0

def test_divide_numbers():
    assert divide(10, 2) == 5

def test_divide_by_zero():
    with pytest.raises(ValueError, match="Division by zero"):
        divide(10, 0)