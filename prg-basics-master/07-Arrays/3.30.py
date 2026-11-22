table = [
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0]
]

for i in range(len(table)):
    for j in range(len(table[i])):
        table[i][j] = (i + 1) * (j + 1)

for row in table:
    print(*row)
