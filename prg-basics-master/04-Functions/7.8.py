def f(amount_to_pay):
    coins_5 = amount_to_pay // 5
    remaining = amount_to_pay % 5
    coins_2 = remaining // 2
    coins_1 = remaining % 2
    return coins_5 + coins_2 + coins_1
print(f(100))
