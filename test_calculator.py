from calculator import add


def test_positive() -> None:
    assert add(2, 3) == 5


def test_negative() -> None:
    assert add(-2, -3) == -5


def test_zero() -> None:
    assert add(0, 5) == 5 