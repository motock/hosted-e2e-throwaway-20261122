import pytest

from tinycalc import cube


def test_cube_positive():
    assert cube(2) == 8


def test_cube_negative():
    assert cube(-3) == -27


def test_cube_zero():
    assert cube(0) == 0


def test_cube_none_raises_typeerror():
    with pytest.raises(TypeError):
        cube(None)
