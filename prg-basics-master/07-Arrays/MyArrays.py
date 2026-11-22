def _bubble_sort(arr):
    # kopia tablicy, aby sortowanie nie zmieniło kolejności w oryginale
    sorted_arr = [x for x in arr]
    n = len(sorted_arr)
    for i in range(n):
        for j in range(n - i - 1):
            if sorted_arr[j] > sorted_arr[j + 1]:
                sorted_arr[j], sorted_arr[j + 1] = sorted_arr[j + 1], sorted_arr[j]
    return sorted_arr

#Drugi co do wielkości element w tablicy
def second_largest(arr):
    sorted_arr = _bubble_sort(arr)
    return sorted_arr[len(sorted_arr) - 2]

#Różnica między największą a najmniejszą wartością
def difference_min_max(arr):
    min_val = arr[0]
    max_val = arr[0]
    for num in arr:
        if num < min_val:
            min_val = num
        if num > max_val:
            max_val = num
    return max_val - min_val

#Mediana liczb w tablicy
def median(arr):
    sorted_arr = _bubble_sort(arr)
    n = len(sorted_arr)
    mid = n // 2
    if n % 2 == 1:
        return sorted_arr[mid]
    return (sorted_arr[mid - 1] + sorted_arr[mid]) / 2

#Dwuelementowa tablica z najmniejszą i największą wartością
def min_max(arr):
    min_val = arr[0]
    max_val = arr[0]
    for num in arr:
        if num < min_val:
            min_val = num
        if num > max_val:
            max_val = num
    return [min_val, max_val]

#Elementy tablicy jako napis oddzielony znakiem minus
def to_string(arr):
    result = ""
    for i in range(len(arr)):
        result += str(arr[i])
        if i < len(arr) - 1:
            result += "-"
    return result
