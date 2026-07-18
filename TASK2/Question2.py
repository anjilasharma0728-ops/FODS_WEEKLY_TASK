import math

def area_circle(radius):
    return math.pi * radius * radius

def perimeter_square(side):
    return 4 * side

def area_triangle(base, height):
    return 0.5 * base * height

def volume_cube(side):
    return side ** 3

# Main Program
radius = float(input("Enter radius of circle: "))
print("Area of Circle =", area_circle(radius))

side = float(input("\nEnter side of square: "))
print("Perimeter of Square =", perimeter_square(side))

base = float(input("\nEnter base of triangle: "))
height = float(input("Enter height of triangle: "))
print("Area of Triangle =", area_triangle(base, height))

cube_side = float(input("\nEnter side of cube: "))
print("Volume of Cube =", volume_cube(cube_side))