def validate_parentheses(expr: str) -> bool:
    balance = 0
    index = 0

    while index < len(expr) and balance >= 0:
        if expr[index] == "(": balance += 1
        elif expr[index] == ")": balance -= 1
        index += 1

    return balance == 0
