def create_2d_arr(x, y):
    return [[0 for col in range(y)] for row in range(x)]

arr = create_2d_arr(3, 5)

for row in arr:
    print(*row)
