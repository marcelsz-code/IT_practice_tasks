import range_check
number = int(input('Enter a number: '))
x = 2
y = 15

in_range = range_check.check_range(number, x, y)
result = 'yes' if in_range else 'no'

print(f'Number {number} in the range <{x},{y}>: {result}')