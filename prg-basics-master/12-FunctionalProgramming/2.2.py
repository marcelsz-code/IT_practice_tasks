names = [
    'James',
    'Emily',
    'William',
    'Olivia',
    'Benjamin',
    'Sophia',
    'Henry'
]

# Sort the list by the length of each name using an anonymous function
sorted_names = sorted(names, key=lambda name: len(name))

print('Sorted list:')
for name in sorted_names:
    print(name)
