# ISBN-10 / ISBN-13 Validator
# - input may contain hyphens/spaces
# - ISBN-10 uses 'X' or 'x' for check digit 10
# - ISBN-13 uses EAN-13 check method

def clean_isbn(s: str) -> str:
    # Remove spaces and hyphens and uppercase letters
    return "".join(ch for ch in s if ch.isalnum()).upper()  

def is_valid_isbn10(isbn10: str) -> bool:
    """ Validate ISBN-10. Algorithm: sum_{i=1..10} (digit_i * (11-i)) OR more commonly: 
    weighted sum: 10*d1 + 9*d2 + ... + 2*d9 + 1*d10 must be divisible by 11. 
    Accepts 'X' as value 10 in the last position. 
    """
    s = clean_isbn(isbn10)
    if len(s) != 10:
        return False
    total = 0
    for i, ch in enumerate(s):
        if i == 9 and ch == "X":
            val = 10
        elif ch.isdigit():
            val = int(ch)
        else:
            return False
        weight = 10 - i
        total += val * weight
    return total % 11 == 0

def is_valid_isbn13(isbn13: str) -> bool:
    """ Validate ISBN-13 (same as EAN-13). 
    Algorithm: sum digits with weights 1,3,1,3,...; 
    check digit makes total % 10 == 0. 
    """
    s = clean_isbn(isbn13)
    if len(s) != 13 or not s.isdigit():
        return False
    total = 0
    for i, ch in enumerate(s):
        val = int(ch)
        weight = 1 if i % 2 == 0 else 3
        total += val * weight
    return total % 10 == 0

def isbn10_check_digit(core9: str) -> str:
    # Given first 9 digits (string), return the ISBN-10 check digit as '0'-'9' or 'X'
    s = "".join(core9.split())
    if len(s) != 9 or not s.isdigit():
        raise ValueError("core9 must be 9 digits")
    total = 0
    for i, ch in enumerate(s):
        val = int(ch)
        weight = 10 - i
        total += val * weight
    # we need check digit d such that (total + d*1) % 11 == 0
    remainder = total % 11
    check_val = (11 - remainder) % 11
    return "X" if check_val == 10 else str(check_val)

def isbn13_check_digit(core12: str) -> str:
    # Given first 12 digits, return the ISBN-13 check digit as '0'-'9'
    s = "".join(core12.split())
    if len(s) != 12 or not s.isdigit():
        raise ValueError("core12 must be 12 digits")
    total = 0
    for i, ch in enumerate(s):
        val = int(ch)
        weight = 1 if i % 2 == 0 else 3
        total += val * weight
    remainder = total % 10
    check_val = (10 - remainder) % 10
    return str(check_val)

def convert_isbn10_to_isbn13(isbn10: str) -> str:
    """ Convert a valid ISBN-10 to ISBN-13 by prefixing '978' and recalculating check digit. 
    Returns 13-digit ISBN string. 
    """
    s = clean_isbn(isbn10)
    if not is_valid_isbn10(s):
        raise ValueError("Invalid ISBN-10; cannot convert.")
    core9 = s[:9]
    core12 = "978" + core9
    check = isbn13_check_digit(core12)
    return core12 + check

def try_convert_isbn13_to_isbn10(isbn13: str) -> str:
    """ Convert ISBN-13 to ISBN-10 only if it starts with '978' (the only convertible prefix). 
    Returns ISBN-10 string or raises ValueError
    """
    s = clean_isbn(isbn13)
    if not is_valid_isbn13(s):
        raise ValueError("Invalid ISBN-13; cannot convert.")
    if not s.startswith("978"):
        raise ValueError("ISBN-13 does not start with 978; no ISBN-10 equivalent.")
    core9 = s[3:12]
    check = isbn10_check_digit(core9)
    return core9 + check

print("                   ISBN - 10/13 Validator                   ") 
print("------------------------------------------------------------")

user = input("\nEnter ISBN-10 or ISBN-13 (hyphens allowed): ").strip()
s = clean_isbn(user)

if len(s) == 10:
    valid10 = is_valid_isbn10(s)
    print(f"ISBN-10 detected. Valid: {valid10}")
    if valid10:
        try:
            isbn13 = convert_isbn10_to_isbn13(s)
            print(f"Equivalent ISBN-13: {isbn13}")
        except Exception:
            pass

elif len(s) == 13:
    valid13 = is_valid_isbn13(s)
    print(f"ISBN-13 detected. Valid: {valid13}")
    if valid13:
        try:
            isbn10 = try_convert_isbn13_to_isbn10(s)
            print(f"Convertible ISBN-10: {isbn10}")
        except ValueError:
            print("No ISBN-10 equivalent (non-978 prefix).")

else:
    print("Input is not 10 or 13 characters after removing hyphens/spaces.")
