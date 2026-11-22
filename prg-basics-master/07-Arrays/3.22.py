import random

def rand_elem(array):
    random_index = random.randint(0, len(array) - 1)
    return array[random_index]

numbers = [15, 38, 7, 23, 14, 92, 4]

print("Random element 1:", rand_elem(numbers))
print("Random element 2:", rand_elem(numbers))
print("Random element 3:", rand_elem(numbers))