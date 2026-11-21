def f(product_code):
    first_three_sum = int(product_code[0]) + int(product_code[1]) + int(product_code[2])
    control_digit = int(product_code[3])
    return first_three_sum % 7 == control_digit

if __name__ == "__main__":
    print(f("1082"))  # True
    print(f("2035"))  # True
    print(f("1114"))  # False
    print(f("7071"))  # False 
