import pytest
from HW16.src.validate_expr import validate_expr

@pytest.mark.parametrize(
    ("expr", "expected"),
    [
        (
            "(a+20* (10 - c12) // 1000) ** 3 *-10",
            (
                "a+20*10-c12//1000**3*-10",
                ["a", "20", "10", "c12", "1000", "3", "-10"],
                ["", "+", "*", "-", "//", "**", "*", ""],
            ),
        ),
        ("(-abc)", ("-abc", ["-abc"], ["", ""])),
        (" 10.25 //-3 ", ("10.25//-3", ["10.25", "-3"], ["", "//", ""])),
    ],
)
def test_validate_expr_valid(
    expr: str, expected: tuple[str, list[str], list[str]]
) -> None:
    assert validate_expr(expr) == expected

@pytest.mark.parametrize(
    "expr",
    [
        "(a+20* (10 - c12) // 1000) ** 3 *- 10",
        "(a+20* ((10 - c12) // 1000) ** 3 *- 10",
        "((a+20* )(10 - c12) // 1000) ** 3 *-10",
        "(a+20* (10 -- c12) // 1000) ** 3 *-10",
        "(-a bc)",
        "10..25 //-3",
        "10.25 0 //-3",
    ],
)
def test_validate_expr_invalid(expr: str) -> None:
    assert validate_expr(expr) is None
