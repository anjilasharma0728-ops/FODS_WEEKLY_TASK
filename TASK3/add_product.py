'''
This program adds new products
to inventory.csv.
'''

import csv
import os

file_name = "inventory.csv"

try:

    while True:

        product_id = input("Enter Product ID: ")
        product_name = input("Enter Product Name: ")
        category = input("Enter Category: ")
        price = input("Enter Price: ")
        stock = input("Enter Stock Quantity: ")

        if os.path.exists(file_name) and os.path.getsize(file_name) > 0:
            with open(file_name, "rb+") as file:
                file.seek(-1, os.SEEK_END)
                if file.read(1) != b"\n":
                    file.write(b"\n")

        with open(file_name, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([product_id, product_name, category, price, stock])

        print("Product added successfully.")

        choice = input("Do you want to add another product? (yes/no): ")

        if choice.lower() != "yes":
            break

except Exception:
    print("An error occurred while saving the product.")