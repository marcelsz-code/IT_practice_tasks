#f("101101") returns True
#f("1311a10100") returns False


def binary_number(number):
    if not number:
        return False
    for char in number:
        if char not in ('0', '1'):
            return False
    return True
print(binary_number('100010'))
print(binary_number('13111a101000'))