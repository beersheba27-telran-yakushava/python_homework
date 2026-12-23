import pytest

from HW17.src.get_breaking_point import (
    MAX_BRAKING_POINT,
    MIN_BRAKING_POINT,
    access_point,
    get_breaking_point,
)

def test_get_breaking_point() -> None:
    breaking_point = get_breaking_point()

    assert MIN_BRAKING_POINT <= breaking_point <= MAX_BRAKING_POINT

    with pytest.raises(ValueError, match="point is out of access"):
        access_point(breaking_point)

    if breaking_point > MIN_BRAKING_POINT:
        access_point(breaking_point - 1)
