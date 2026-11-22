numbers = [1.5, 3.2, 7.8, 2.0, 5.4, 9.1, 4.6]
threshold = float(input("Enter a number: "))

count = 0
for num in numbers:
    if num > threshold:
        count += 1

print("Array:", *numbers)
print(f"Number of elements greater than {threshold}: {count}")
