numbers = (50, 20, 40, 50, 30, 50)
value = 50

count = 0
for num in numbers:
    if num == value:
        count += 1

print("Tuple:", end=" ")
print(*numbers, sep=",")
print("Value:", value)
print("Number of occurrences:", count)
