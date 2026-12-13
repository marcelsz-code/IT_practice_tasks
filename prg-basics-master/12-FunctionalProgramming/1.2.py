# takes two numbers from keyboard
n1 = int(input('Enter first integer number: '))
n2 = int(input('Enter second integer number: '))

# define an anonymous function
mean = lambda x, y: (x + y) / 2

# calculates arithmetic mean and print result
result = mean(n1, n2)
print(f"The arithmetic mean of the numbers {n1} and {n2} is {result}")
