import pytest
from src.calc import Calculator


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (2, 3, 5),
        (-4, 9, 5),
        (0.1, 0.2, 0.3),
    ],
)
def test_add(a, b, expected):
    assert Calculator().add(a, b) == pytest.approx(expected)


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (10, 4, 6),
        (2, 7, -5),
        (5.5, 2.2, 3.3),
    ],
)
def test_sub(a, b, expected):
    assert Calculator().sub(a, b) == pytest.approx(expected)


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (3, 5, 15),
        (-2, 4, -8),
        (0.5, 0.4, 0.2),
    ],
)
def test_mul(a, b, expected):
    assert Calculator().mul(a, b) == pytest.approx(expected)


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (8, 2, 4.0),
        (7.5, 2.5, 3.0),
    ],
)
def test_div(a, b, expected):
    assert Calculator().div(a, b) == pytest.approx(expected)


def test_div_by_zero():
    with pytest.raises(ZeroDivisionError):
        Calculator().div(5, 0)
