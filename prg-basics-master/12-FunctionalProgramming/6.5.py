numbers = list(range(1, 21))

# Filter numbers divisible by both 2 and 3 using filter() and a lambda function
div = list(filter(lambda x: x % 3 == 0 and x % 2 == 0, numbers))

print(div)
