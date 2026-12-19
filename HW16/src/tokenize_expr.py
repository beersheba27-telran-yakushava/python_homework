import re
from HW16.src.validate_expr_patterns import (
    CLOSE_PARENTHESIS_PATTERN,
    NUMBER_TOKEN_PATTERN,
    OPEN_PARENTHESIS_PATTERN,
    OPERATOR_TOKEN_PATTERN,
    PYTHON_NAME_TOKEN_PATTERN,
)

TOKEN_SPECS = [
    ("PYTHON_NAME", PYTHON_NAME_TOKEN_PATTERN.pattern),
    ("NUMBER", NUMBER_TOKEN_PATTERN.pattern),
    ("OPERATOR", OPERATOR_TOKEN_PATTERN.pattern),
    ("OPEN_PARENTHESIS", OPEN_PARENTHESIS_PATTERN.pattern),
    ("CLOSE_PARENTHESIS", CLOSE_PARENTHESIS_PATTERN.pattern),
    ("SKIP", r"\s+"),
    ("MISMATCH", r"."),
]

TOKEN_REGEX = re.compile("|".join(f"(?P<{name}>{pattern})" for name, pattern in TOKEN_SPECS))

def tokenize_expr(expr: str) -> list[tuple[str, str]]:
    tokens: list[tuple[str, str]] = []

    for match in TOKEN_REGEX.finditer(expr):
        kind = match.lastgroup
        value = match.group()

        if kind == "SKIP": continue
        if kind == "MISMATCH":
            raise ValueError(f"Unexpected character {value!r} at position {match.start()}")
        if kind is None:
            raise ValueError(f"Unable to classify token {value!r}")

        tokens.append((kind, value))

    return tokens
