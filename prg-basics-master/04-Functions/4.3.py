###
# Calculates the area of a triangle based on the lengths
# of the triangle's sides
import math
def triangle_area(a,b,c):
    s = 1/2*(a+b+c)
    A = math.sqrt(s*(s-a)*(s-b)*(s-c))
    return A
side_a = float(input("Enter a side length: "))
side_b = float(input("Enter a side length: "))
side_c = float(input("Enter a side length: "))
triangle_area2 = triangle_area(side_a,side_b,side_c)

print(f'The area of a triangle with sides {side_a}, {side_b} and {side_c} is {triangle_area2}')
