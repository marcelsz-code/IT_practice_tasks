def to_1d_array(array_2d):
    result = []
    for row in array_2d:
        for item in row:
            result.append(item)
    return result

arr1 = [
    [2, 3],
    [1, 5]
]

arr2 = [
    [5, 0, 3, 7, 5],
    [9, 0, 9, 1, 2]
]

arr3 = [
    [2, 1],
    [3, 5],
    [7, 4],
    [2, 6]
]

print("1D array 1:", to_1d_array(arr1))
print("1D array 2:", to_1d_array(arr2))
print("1D array 3:", to_1d_array(arr3))
