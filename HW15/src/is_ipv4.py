import re

from HW15.src.is_ip_octet import ip_octet_pattern


def ipv4_pattern() -> str:
    """
    returns pattern-regex for checking match of IPv4 address
    four IP octets separated by dot
    0.0.0.0
    1.10.125.200
    255.255.255.0
    100.199.0.0
    """
    octet = ip_octet_pattern()
    return rf"{octet}(?:\.{octet}){{3}}"


def is_ipv4(ip_address: str) -> bool:
    return re.fullmatch(ipv4_pattern(), ip_address) is not None
