def bubblesort(array):
    n = len(array)
    for i in range(n- 1):
        for j in range(n - i - 2):
            if array[j] > array[j + 1]:
                array[j], array[j + 1] = array[j + 1], array[j]
    return array

arr1 = [64, 34, 25, 12, 22, 11, 90]
arr2 = [5, 1, 4, 2, 8]
arr3 = [-10, 0, -25, 14, 3, 7]

print("Sorted 1:", bubblesort(arr1))
print("Sorted 2:", bubblesort(arr2))
print("Sorted 3:", bubblesort(arr3))
