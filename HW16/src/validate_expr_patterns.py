import keyword
import re

_KEYWORDS = "|".join(re.escape(word) for word in keyword.kwlist)
PYTHON_NAME_TOKEN_PATTERN = re.compile(rf"-?(?!(?:{_KEYWORDS})(?!\w))[^\W\d]\w*")

NUMBER_TOKEN_PATTERN = re.compile(r"-?[0-9]+(?:\.[0-9]+)?")
OPERATOR_TOKEN_PATTERN = re.compile(r"\*\*|//|[+\-*/%]")
OPEN_PARENTHESIS_PATTERN = re.compile(r"\(")
CLOSE_PARENTHESIS_PATTERN = re.compile(r"\)")
