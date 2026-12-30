import pytest

from tinycalc import remainder


def test_remainder_of_positive_numbers():
    assert remainder(7, 3) == 1


def test_remainder_of_negative_dividend_is_non_negative():
    assert remainder(-7, 3) == 2


def test_remainder_of_exact_multiple_is_zero():
    assert remainder(6, 3) == 0


def test_remainder_by_zero_raises_value_error():
    with pytest.raises(ValueError, match="b must not be zero"):
        remainder(1, 0)
