'''
This program reads inventory.csv
and displays the contents in a table.
'''

import csv
import os

file_path = os.path.join(os.path.dirname(__file__), "inventory.csv")

try:
    with open(file_path, "r") as file:
        reader = csv.reader(file)

        print("{:<12} {:<20} {:<15} {:<10} {:<10}".format(
            "Product ID", "Product Name", "Category", "Price", "Stock"))

        print("-" * 70)

        next(reader)

        for row in reader:
            print("{:<12} {:<20} {:<15} {:<10} {:<10}".format(
                row[0], row[1], row[2], row[3], row[4]))

except FileNotFoundError:
    print("inventory.csv file not found.")