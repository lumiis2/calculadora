import math

def add(a: float, b: float) -> float:
    """
    Return the sum of two numbers.

    Args:
        a: First number.
        b: Second number.

    Returns:
        The sum of a and b.
    """
    return a + b

def subtract(a: float, b: float) -> float:
    """
    Return the difference between two numbers.

    Args:
        a: First number.
        b: Second number.

    Returns:
        The result of a - b.
    """
    return a - b

def multiply(a: float, b: float) -> float:
    """
    Return the product of two numbers.

    Args:
        a: First number.
        b: Second number.

    Returns:
        The result of a * b.
    """
    return a * b

def divide(a: float, b: float) -> float:
    """
    Divide one number by another.

    Args:
        a: Dividend.
        b: Divisor.

    Returns:
        The result of a / b.

    Raises:
        ValueError: If b is zero.
    """
    if b == 0:
        raise ValueError("Division by zero is not allowed.")

    return a / b

def power(a: float, b: float) -> float:
    """
    Raise a number to a given power.

    Args:
        a: Base value.
        b: Exponent value.

    Returns:
        The result of a raised to the power of b.
    """
    return a**b


def sqrt(a: float) -> float:
    """
    Calculate the square root of a number.

    Args:
        a: Input value.

    Returns:
        The square root of a.

    Raises:
        ValueError: If a is negative.
    """
    if a < 0:
        raise ValueError("Cannot calculate the square root of a negative number.")

    return math.sqrt(a)
