import pytest
from HW15.src.is_mobile_israel import is_mobile_israel

@pytest.mark.parametrize(
    ("phone_number", "expected"),
    [
        ("+972-50-1234567", True),
        ("+972-591234567", True),
        ("050-1234567", True),
        ("0591234567", True),
        ("+972-49-1234567", False),
        ("0601234567", False),
        ("+972-50-123456", False),
        ("0501234567x", False),
    ],
)
def test_is_mobile_israel(phone_number: str, expected: bool) -> None:
    assert is_mobile_israel(phone_number) is expected
