import queue

number = int(input('Enter a natural number: '))
stack = queue.LifoQueue()

print('Natural number:', number)

if number == 0:
    stack.put(0)
else:
    while number > 0:
        remainder = number % 2
        stack.put(remainder)
        number //= 2

print('Binary number: ', end='')
while not stack.empty():
    print(stack.get(), end='')
print()
