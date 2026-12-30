import pytest

from tinycalc import halve


def test_halve_halves_a_positive_number():
    assert halve(8) == 4


def test_halve_halves_a_negative_number():
    assert halve(-3) == -1.5


def test_halve_of_zero_is_zero():
    assert halve(0) == 0


def test_halve_rejects_none():
    with pytest.raises(TypeError):
        halve(None)
