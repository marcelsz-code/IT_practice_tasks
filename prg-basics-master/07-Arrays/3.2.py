numbers = [15, 8, 31, 47, 2, 19]

print("existed array:", numbers)
print("reverse array:", end=" ")
for i in range(len(numbers) - 1, -1, -1): #odlicza indeksy od ostatniego (5) do zerowego
    print(numbers[i], end=" ")
print()
