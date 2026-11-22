numbers = [2, 3, 2, 5, 8, 1, 9, 8]

print("Array:", *numbers)
print("Unique elements:", end=" ")

for num in numbers:
    count = 0
    for other in numbers:
        if num == other:
            count += 1
    if count == 1:
        print(num, end=" ")
print()
