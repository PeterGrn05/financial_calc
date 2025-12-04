import pytest
from calculator import (
    calculate_simple_interest,
    calculate_compound_interest,
    calculate_tax,
)


# calculate_simple_interest tests
def test_simple_interest():
    assert calculate_simple_interest(1000, 5, 2) == 100.0
    assert calculate_simple_interest(2000, 3, 1) == 60.0


def test_simple_interest_zero():
    assert calculate_simple_interest(0, 5, 2) == 0
    assert calculate_simple_interest(1000, 0, 5) == 0
    assert calculate_simple_interest(1000, 5, 0) == 0


def test_simple_interest_negative():
    with pytest.raises(ValueError):
        calculate_simple_interest(-100, 5, 2)
    with pytest.raises(ValueError):
        calculate_simple_interest(100, -5, 2)
    with pytest.raises(ValueError):
        calculate_simple_interest(100, 5, -2)


# calculate_compound_interest tests
def test_compound_interest():
    assert calculate_compound_interest(1000, 10, 1, 1) == 1100.0
    assert round(calculate_compound_interest(1500, 5, 2, 4), 2) == 1656.73


def test_compound_interest_zero():
    assert calculate_compound_interest(0, 10, 1) == 0
    assert calculate_compound_interest(1000, 0, 5) == 1000
    assert calculate_compound_interest(1000, 5, 0) == 1000


def test_compound_interest_negative():
    with pytest.raises(ValueError):
        calculate_compound_interest(-1000, 10, 1)
    with pytest.raises(ValueError):
        calculate_compound_interest(1000, -10, 1)
    with pytest.raises(ValueError):
        calculate_compound_interest(1000, 10, -1)


def test_compound_interest_invalid_n():
    with pytest.raises(ValueError):
        calculate_compound_interest(1000, 10, 1, 0)
    with pytest.raises(ValueError):
        calculate_compound_interest(1000, 10, 1, -5)
    with pytest.raises(ValueError):
        calculate_compound_interest(1000, 10, 1, 2.5)


# calculate_tax tests
def test_calculate_tax():
    assert calculate_tax(1000, 10) == 100
    assert calculate_tax(500, 20) == 100


def test_calculate_tax_zero():
    assert calculate_tax(0, 10) == 0
    assert calculate_tax(1000, 0) == 0


def test_calculate_tax_invalid_rate():
    with pytest.raises(ValueError):
        calculate_tax(1000, -5)
    with pytest.raises(ValueError):
        calculate_tax(1000, 150)


def test_calculate_tax_negative_amount():
    with pytest.raises(ValueError):
        calculate_tax(-100, 10)