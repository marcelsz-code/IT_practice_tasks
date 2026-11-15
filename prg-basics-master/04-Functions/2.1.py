###
# Program for testing built-in functions
#the largest number: 7,5,6,3,8,2
#the smallest number: 4,7,2,3,9,8
#length of the phrase: "computer science"
#letter read from the keyboard
#number representing the string "20303"
#binary string representing decimal number 304
#hexadecimal string representing decimal number 304
#integer representing the Unicode code of the € sign
#absolute value of -17

#the largest number: 7,5,6,3,8,2
max_number = max(7,5,6,3,8,2)
print('Max number of 7,5,6,3,8,2 is', max_number)

# the smallest number: 4,7,2,3,9,8
min_number = min(4,7,2,3,9,8)
print('Min number of 4,7,2,3,9,8 is', min_number)

# length of the phrase: "computer science"
str_length = len("computer science")
print('The number of characters in "computer science" is', str_length)

# letter read from the keyboard
letter = input("Enter a letter: ")
print('The letter read from the keyboard is', letter)

# number representing the string "20303"
number = int("20303")
print('The number representing "20303" is', number)

# binary string representing decimal number 304
binary_str = bin(304)
print('The binary string for 304 is', binary_str)

# hexadecimal string representing decimal number 304
hex_str = hex(304)
print('The hexadecimal string for 304 is', hex_str)

# integer representing the Unicode code of the € sign
unicode_code = ord('€')
print('The Unicode code of € is', unicode_code)

# absolute value of -17
abs_value = abs(-17)
print('The absolute value of -17 is', abs_value)


