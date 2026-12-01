"""Group Project Part 2"""
# Brandon Smith, Benjamin Joseph, Michael Hoppes
# CS362
# Fall 2025
# Implement 3 defined functions and associated test files


def conv_num(num_str):
    """ Receives a string, converts the string to a number and returns the
    result. Valid strings are integer, float, or hexadecimal format. Invalid
    objects and invalid characters return None. Only valid hexadecimal 
    characters and digits without whitespace are supported. Output returned 
    is the same data type as the input number. 
    For example '123.4' will return 123.4 as float datatype.  
    """

    decimal_count = 0
    digits_after_decimal = 0
    is_negative = False
    is_hex = False
    converted_num = 0

    # check for data types other than string
    if not isinstance(num_str, str):
        return None

    # check for empty string or string containing spaces
    if len(num_str) == 0 or " " in num_str:
        return None

    # check for negative number, set flag and slice if negative
    if num_str[0] == '-':
        is_negative = True
        num_str = num_str[1:]

    num_str = num_str.upper()
    
    # check for hexadecimal number and set flag
    if len(num_str) > 1:
        if num_str[0] == '0' and num_str[1] == 'X':
            is_hex = True

    # process hex number
    if is_hex:
        if len(num_str) < 3 or '.' in num_str:
            return None
        # remove prefix
        num_str = num_str[2:]

        for char in num_str:
            # base 16 conversion
            converted_num *= 16
            if char not in 'ABCDEFabcdef0123456789':
                return None
            if char.isdigit():
                digit = ord(char) - ord('0')
            else:
                digit = ord(char) - ord('A') + 10
            converted_num += digit

    # process float number
    elif '.' in num_str:
        for char in num_str:
            if decimal_count > 1:
                return None
            elif char.isdigit() and decimal_count == 0:
                digit = ord(char) - ord('0')
                converted_num = converted_num * 10 + digit
            elif char.isdigit() and decimal_count == 1:
                digits_after_decimal += 1
                digit = ord(char) - ord('0')
                converted_num = converted_num * 10 + digit
            elif char == '.':
                decimal_count += 1
            else:
                return None
        converted_num = converted_num / (10**digits_after_decimal)

    # process integer
    else:
        for char in num_str:
            if char.isdigit():
                digit = ord(char) - ord('0')
                converted_num = converted_num * 10 + digit
            else:
                return None

    # check negetative flag and return result
    if is_negative:
        return -1 * converted_num

    return converted_num


def my_datetime(num_sec):
    """
    This function takes in an integer value that represents the number of seconds
    since the epoch: January 1st, 1970. The function takes num_sec and converts
    it to a date and returns it as a string with the following format: MM-DD-YYYY
    """
    days = num_sec // 86400

    year = 1970
    month = 1
    day = 1
    while days > 0:
        if days > 365:
            if is_leap_year(year):
                days -= 366
            else:
                days -= 365
            year += 1
        elif days > 364:
            days -= 365
            year += 1
        elif days > 30 and month in [1, 3, 5, 7, 8, 10, 12]:
            days -= 31
            month += 1
        elif days > 29 and month in [4, 6, 9, 11]:
            days -= 30
            month += 1
        elif days > 28 and month == 2 and is_leap_year(year):
            days -= 29
            month += 1
        elif days > 27 and month == 2 and not is_leap_year(year):
            days -= 28
            month += 1
        elif days > 0:
            day += days
            days -= days

    return f"{month:02d}-{day:02d}-{year:04d}"

def is_leap_year(year):
    """
    Receives a calendar year and checks if the year is a leap year. 
    Returns a boolean of True if leap year and False if not.
    """
    if year % 4 == 0:
        if year % 100 == 0:
            if year % 400 == 0:
                return True
            return False
        else:
            return True

    return False

def conv_endian(num, endian='big'):
    """
    This function takes in an integer value as num and converts it to a hexadecimal number. The endian type is
    determined by the flag endian. The function will return the converted number as a string.
    """
    if not isinstance(num, int):
        return None

    if not (endian == 'big' or endian == 'little'):

        return None

    if num == 0:
        return '00'

    negative = num < 0
    if negative:
        num = abs(num)

    digits = '0123456789ABCDEF'
    string = ''

    while num > 0:
        string = digits[num % 16] + string
        num = num // 16

    if len(string) % 2 != 0:
        string = '0' + string

    bytes = []
    for i in range(0, len(string), 2):
        bytes.append(string[i] + string[i + 1])

    if endian == 'little':
        bytes.reverse()

    hex_num = ' '.join(bytes)

    if negative:
        hex_num = '-' + hex_num

    return hex_num

