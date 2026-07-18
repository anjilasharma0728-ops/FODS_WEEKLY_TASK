import math

radius = float(input("Enter the radius: "))

diameter = 2 * radius
circumference = 2 * math.pi * radius
surface_area = 4 * math.pi * radius * radius
volume = (4/3) * math.pi * radius**3
log_volume = math.log(volume)

print("\nResults")

print("Diameter =", diameter)
print("Circumference =", circumference)
print("Surface Area =", surface_area)
print("Volume =", volume)
print("Natural Log of Volume =", log_volume)