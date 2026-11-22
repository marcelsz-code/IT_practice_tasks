numbers = [15, 8, 31, 47, 2, 19]

total = 0
for num in numbers:
    total += num

mean = total / len(numbers)

print("Array:", *numbers)
print(f"Arithmetic mean: {mean:.2f}")
