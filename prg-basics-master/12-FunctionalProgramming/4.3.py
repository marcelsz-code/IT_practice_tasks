grades = [3.0, 5.0, 2.0, 3.5, 4.0, 4.0, 3.5, 2.0, 4.0, 2.0]

# Filter out negative grades (2.0) using filter() and a lambda function
valid_grades = list(filter(lambda g: g != 2.0, grades))

# Calculate the arithmetic mean
mean = sum(valid_grades) / len(valid_grades) #/7

print(f'Arithmetic mean for grades <> 2.0 is {mean:.2f}')
