def occurs(number, array):
    for item in array:
        if item == number:
            return True
    return False

numbers = [15, 38, 7, 23, 14]
user_number = int(input("Number: "))

print("Array:", *numbers)
if occurs(user_number, numbers):
    print(f"Result: number {user_number} appears in the array")
else:
    print(f"Result: number {user_number} does not appear in the array")
