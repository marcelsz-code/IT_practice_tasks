numbers = [-15, 8, -31, 47, -2, 19]

min_num = numbers[0]
max_num = numbers[0]

for num in numbers:
    if num < min_num:
        min_num = num
    if num > max_num:
        max_num = num

print("Minimum:", min_num)
print("Maximum:", max_num)
