import re

def ip_octet_pattern() -> str:
    """
    returns pattern-regex for checking match of IPv4 octet
    number from 0 to 255
    """
    return r'(?:25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9][0-9]?|0)'

def is_ip_octet(ip_octet: str) -> bool:
    return re.fullmatch(ip_octet_pattern(), ip_octet) is not None
