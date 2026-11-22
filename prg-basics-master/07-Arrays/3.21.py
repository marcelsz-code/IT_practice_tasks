arr1 = [4, 12, 5]
arr2 = [4, 36, 12, 28, 9, 44, 5]

is_subset = True
for item in arr1:
    if item not in arr2:
        is_subset = False
        break

print("Array 1:", arr1)
print("Array 2:", arr2)
print("Is array 1 a subset of array 2?:", is_subset)
