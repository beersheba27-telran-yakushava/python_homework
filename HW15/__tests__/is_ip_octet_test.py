import pytest
from HW15.src.is_ip_octet import is_ip_octet

@pytest.mark.parametrize(
    ("ip_octet", "expected"),
    [
        ("0", True),
        ("127", True),
        ("255", True),
        ("256", False),
        ("abc", False),
    ],
)
def test_is_ip_octet(ip_octet: str, expected: bool) -> None:
    assert is_ip_octet(ip_octet) is expected
