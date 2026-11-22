def transpose_matrix(m):
    rows = len(m)
    cols = len(m[0])
    transposed = [[0 for r in range(rows)] for c in range(cols)]
    for i in range(rows):
        for j in range(cols):
            transposed[j][i] = m[i][j]
    return transposed

def print_matrix(matrix):
    for row in matrix:
        print(*row)
    print()

m1 = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

m2 = [
    [1, 2, 3, 4, 5],
    [6, 7, 8, 9, 0]
]

m3 = [
    [5, 6, 7, 8]
]

print_matrix(transpose_matrix(m1))
print_matrix(transpose_matrix(m2))
print_matrix(transpose_matrix(m3))
