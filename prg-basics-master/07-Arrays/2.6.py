matrix = [
    [0, 0, 0],
    [0, 0, 0],
    [0, 0, 0]
]

# Zamiana wartości na głównej przekątnej na 1
for i in range(len(matrix)):
    matrix[i][i] = 1

# Wypisanie zmodyfikowanej macierzy
for row in matrix:
    for value in row:
        print(value, end=" ")
    print()  # przejście do nowej linii po każdym wierszu
