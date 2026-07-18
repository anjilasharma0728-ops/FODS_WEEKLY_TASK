'''
Vehicle class example.
'''

class Vehicle:

    def __init__(self, vin, make, model, year, color):

        self.vin = vin
        self.make = make
        self.model = model
        self.year = year
        self.color = color

    def display(self):

        print("\nVehicle Details")
        
        print("VIN:", self.vin)
        print("Make:", self.make)
        print("Model:", self.model)
        print("Year:", self.year)
        print("Color:", self.color)

vin = input("VIN Number: ")
make = input("Make: ")
model = input("Model: ")
year = input("Manufacturing Year: ")
color = input("Color: ")

car = Vehicle(vin, make, model, year, color)

car.display()