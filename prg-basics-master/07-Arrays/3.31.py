array = [
    [-38, 19],
    [5, 40],
    [-7, 11],
    [29, 16]
]

min_val = array[0][0]
min_row, min_col = 0, 0

max_val = array[0][0]
max_row, max_col = 0, 0

for i in range(len(array)):
    for j in range(len(array[i])):
        if array[i][j] < min_val:
            min_val = array[i][j]
            min_row, min_col = i, j
        if array[i][j] > max_val:
            max_val = array[i][j]
            max_row, max_col = i, j

print(f"Smallest value: {min_val} (row {min_row}, column {min_col})")
print(f"Largest value: {max_val} (row {max_row}, column {max_col})")
