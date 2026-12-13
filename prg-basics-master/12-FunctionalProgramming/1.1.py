###
# Calculates arithmetic mean of two integer numbers
#
def mean(x, y):
    m = (x + y) / 2
    return m

# takes two numbers from keyboard
n1 = int(input('Enter first integer number: '))
n2 = int(input('Enter second integer number: '))

# calculates arithmetic mean and print result
result = mean(n1, n2)
print(f'The arithmetic mean of the numbers {n1} and {n2} is {result}')
