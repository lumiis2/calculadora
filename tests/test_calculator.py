import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

import pytest

from calculator import (
    add,
    subtract,
    multiply,
    divide,
    power,
    sqrt,
    )

def test_add() -> None:
    assert add(2, 3) == 5
    assert add(-1, 1) == 0

def test_subtract() -> None:
    assert subtract(10, 4) == 6
    assert subtract(5, 10) == -5

def test_multiply() -> None:
    assert multiply(3, 4) == 12
    assert multiply(-2, 5) == -10

def test_divide() -> None:
    assert divide(10, 2) == 5
    assert divide(7, 2) == 3.5

def test_power() -> None:
    assert power(2, 3) == 8
    assert power(5, 0) == 1

def test_sqrt() -> None:
    assert sqrt(25) == 5
    assert sqrt(0) == 0

def test_divide_by_zero() -> None:
    with pytest.raises(ValueError, match="Division by zero"):
        divide(10, 0)

def test_sqrt_negative_number() -> None:
    with pytest.raises(ValueError, match="square root of a negative"):
        sqrt(-9)
