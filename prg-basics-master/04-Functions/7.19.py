def f(number):
    digits = str(number)
    total_sum = 0
    for char in digits:
       if digits.count(char) >1:
           total_sum += int(char)
    return total_sum
if __name__ == '__main__':
    print(f(1027))
    print(f(230335))
    print(f(513553007))