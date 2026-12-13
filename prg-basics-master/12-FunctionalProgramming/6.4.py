numbers = list(range(1, 21))

# Calculate the third power of each number using map() and a lambda function
cubes = list(map(lambda x: x ** 3, numbers))

print(cubes)
