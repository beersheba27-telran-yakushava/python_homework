import pytest

from HW15.src.is_ipv4 import is_ipv4


@pytest.mark.parametrize(
    ("ip_address", "expected"),
    [
        ("0.0.0.0", True),
        ("1.10.125.200", True),
        ("255.255.255.255", True),
        ("256.0.0.1", False),
        ("1.2.3", False),
        ("1.2.3.4x", False),
        ("01.2.3.4", False),
    ],
)
def test_is_ipv4(ip_address: str, expected: bool) -> None:
    assert is_ipv4(ip_address) is expected
