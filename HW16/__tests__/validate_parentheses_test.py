import pytest
from HW16.src.validate_parentheses import validate_parentheses

@pytest.mark.parametrize(
    ("expr", "expected"),
    [
        ("", True),
        ("()", True),
        ("((a + 2) * (b - 3))", True),
        ("(", False),
        (")", False),
        ("(()", False),
        ("())", False),
    ],
)
def test_validate_parentheses(expr: str, expected: bool) -> None:
    assert validate_parentheses(expr) is expected
