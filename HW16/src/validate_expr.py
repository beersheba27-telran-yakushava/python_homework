from HW16.src.validate_parentheses import validate_parentheses
from HW16.src.tokenize_expr import tokenize_expr

OPERANDS = {"NUMBER", "PYTHON_NAME"}
PARENTHESIS = {"OPEN_PARENTHESIS", "CLOSE_PARENTHESIS"}

def validate_expr(expr: str) -> tuple[str, list[str], list[str]] | None:
    """
    'expr' - string with arithmetic Python expression (no function calls inside an expression)
    may contain - operands, operators, parrentheses, spaces
    operands - either number ( like 10, -20, 10.2, -25.4, etc.)
      or Python name (like count, flag, mode123, etc. )
    returns - if expression is a valid one, tuple with following:
    - an initial expression but with neither spaces nor parrenthesses
    - list of operands in the expression order (before getting operands spaces and parrentheses should be removed)
    - list of operators in the expression order (the first and the las elements are empty strings)
    Validation should be performed in two steps:
    1. By iterating all characters of an input string there should be validated 
    balancing of the parrentheses, each opened parrenthesis '(' should have the closed on ')'
    2. Validating expression against regex taking into consideration the following
     - only allowed operands (number  or Python name)
     - only allowed operators (+,-,*,/, //, **, %)
     - open parrenthesses may reside only before operand
     - close parrenthesses may reside only after operand
     - sign '-' should be linked part of operand with no a space
     - an operator may reside only between two operands
    """
    if not validate_parentheses(expr): return None
    try: tokens = tokenize_expr(expr)
    except ValueError: return None

    operands: list[str] = []
    operators: list[str] = [""]
    normalized_parts: list[str] = []
    index = 0

    while index < len(tokens):
        kind, token = tokens[index]
        prev_kind = tokens[index - 1][0] if index > 0 else None
        next_kind = tokens[index + 1][0] if index < len(tokens) - 1 else None
        index += 1

        match kind:
            case "OPEN_PARENTHESIS":
                if next_kind not in {*OPERANDS, "OPEN_PARENTHESIS"}:
                    return None
            case "CLOSE_PARENTHESIS":
                if prev_kind not in {*OPERANDS, "CLOSE_PARENTHESIS"}:
                    return None
            case "OPERATOR":
                if not ({prev_kind, next_kind} <= {*OPERANDS, *PARENTHESIS}):
                    return None
                normalized_parts.append(token)
                operators.append(token)
            case "NUMBER" | "PYTHON_NAME":
                if next_kind in OPERANDS:
                    return None
                normalized_parts.append(token)
                operands.append(token)
            case _:
                return None

    operators.append("")
    return "".join(normalized_parts), operands, operators
