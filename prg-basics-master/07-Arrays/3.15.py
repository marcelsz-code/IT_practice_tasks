numbers = (10, 20, 30, 40, 50)

print("Tuple:", end=" ")
print(*numbers,)

print("Reverse order:", end=" ")
for i in range(len(numbers) - 1, -1, -1):
    if i > 0:
        print(numbers[i], end=",")
    else:
        print(numbers[i])
