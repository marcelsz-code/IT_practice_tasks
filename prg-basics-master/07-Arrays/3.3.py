numbers = [8, 2, 5, 1, 9]
powers = []

for num in numbers:
    powers.append(num ** 2)

print("Array:", *numbers)
print("2nd power:", *powers)
