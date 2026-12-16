import re

def mobile_israel_pattern() -> str:
    """
    returns pattern-regex for checking match of Israel mobile phone number
    Israel international code +972- (may or may not exist) 
    Operator code: if there is international code from '50' to '59' inclusive 
    if there is no international code from '050' to '059'
    After operator code there may or may not exists dash
    7 any digits
    examples valid Israel phone numbers
    +972-55-1234567
    059-7334455
    +972-551234567
    0597334455
    """
    international = r'\+972-5[0-9]-?[0-9]{7}'
    local = r'05[0-9]-?[0-9]{7}'
    return rf'(?:{international}|{local})'

def is_mobile_israel(phone_number: str) -> bool:
    return re.fullmatch(mobile_israel_pattern(), phone_number) is not None
