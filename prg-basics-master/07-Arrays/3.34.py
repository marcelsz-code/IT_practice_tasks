def identity_matrix(n):
    matrix = [[0 for col in range(n)] for row in range(n)]
    for i in range(n):
        matrix[i][i] = 1 #wstawia jedynki na głównej przekątnej
    return matrix

def print_matrix(matrix):
    for row in matrix:
        print(*row)
    print()

print_matrix(identity_matrix(3))
print_matrix(identity_matrix(5))
print_matrix(identity_matrix(8))
