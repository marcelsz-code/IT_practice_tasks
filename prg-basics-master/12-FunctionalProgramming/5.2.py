from functools import reduce

numbers = [2, 4, 6, 3, 7, 5]

# Extract even numbers using filter() and a lambda function
even_numbers = list(filter(lambda n: n % 2 == 0, numbers))

# Calculate the sum of even numbers using reduce() and a lambda function
result = reduce(lambda x, y: x + y, even_numbers)

print(f'Even numbers: {even_numbers}')
print(f'Sum of even numbers: {result}')
