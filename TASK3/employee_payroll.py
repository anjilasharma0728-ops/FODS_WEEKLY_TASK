'''
Employee Payroll System.
'''

import csv
import os

current_folder = os.path.dirname(__file__)
file_path = os.path.join(current_folder, "payroll.csv")

class Employee:

    def __init__(self, emp_id, name, department, position, salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.position = position
        self.salary = salary

number = int(input("How many employees? "))

with open(file_path, "w", newline="") as file:

    writer = csv.writer(file)
    writer.writerow(["ID", "Name", "Department", "Position", "Salary"])

    for i in range(number):

        print("\nEmployee", i + 1)

        emp = Employee(
            input("ID: "),
            input("Name: "),
            input("Department: "),
            input("Position: "),
            input("Salary: ")
        )

        writer.writerow([
            emp.emp_id,
            emp.name,
            emp.department,
            emp.position,
            emp.salary
        ])

try:

    search = input("\nEnter Employee ID to search: ")

    with open(file_path, "r") as file:

        reader = csv.reader(file)

        next(reader)

        found = False

        for row in reader:

            if row[0] == search:
                print("\nEmployee Found")
                print("ID:", row[0])
                print("Name:", row[1])
                print("Department:", row[2])
                print("Position:", row[3])
                print("Salary:", row[4])
                found = True
                break

        if not found:
            print("Employee not found.")

except FileNotFoundError:
    print("Payroll file not found.")