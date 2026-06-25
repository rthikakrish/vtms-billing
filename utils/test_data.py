import string
import time


def unique_suffix() -> str:
    return str(int(time.time()))[-6:]


def unique_alpha(length: int = 4) -> str:
    number = int(time.time())
    letters = string.ascii_uppercase
    result = ""
    while number:
        result = letters[number % 26] + result
        number //= 26
    return result[-length:].rjust(length, "A")
