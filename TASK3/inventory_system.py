'''
Question 8 - Inventory Management System

This program allows the user to:
1. Add a product
2. Search for a product
3. Update stock quantity

Product information is stored in products.csv.
'''

import csv
import os

file_name = "products.csv"


class Product:

    def __init__(self, product_id, name, stock):
        self.product_id = product_id
        self.name = name
        self.stock = stock


class Warehouse:

    def add_product(self):

        try:
            product_id = input("Enter Product ID: ")
            name = input("Enter Product Name: ")
            stock = input("Enter Stock Quantity: ")

            product = Product(product_id, name, stock)

            with open(file_name, "a", newline="") as file:
                writer = csv.writer(file)
                writer.writerow([product.product_id, product.name, product.stock])

            print("Product added successfully.")

        except Exception:
            print("Error adding product.")

    def search_product(self):

        try:
            product_id = input("Enter Product ID to search: ")

            found = False

            with open(file_name, "r") as file:

                reader = csv.reader(file)

                for row in reader:

                    if row[0] == product_id:

                        print("\nProduct Found")
                        print("Product ID :", row[0])
                        print("Name       :", row[1])
                        print("Stock      :", row[2])

                        found = True
                        break

                if not found:
                    print("Product not found.")

        except FileNotFoundError:
            print("products.csv not found.")

    def update_stock(self):

        try:

            product_id = input("Enter Product ID: ")
            new_stock = input("Enter New Stock Quantity: ")

            rows = []
            found = False

            with open(file_name, "r") as file:

                reader = csv.reader(file)

                for row in reader:

                    if row[0] == product_id:
                        row[2] = new_stock
                        found = True

                    rows.append(row)

            with open(file_name, "w", newline="") as file:

                writer = csv.writer(file)
                writer.writerows(rows)

            if found:
                print("Stock updated successfully.")
            else:
                print("Product not found.")

        except FileNotFoundError:
            print("products.csv not found.")


warehouse = Warehouse()

while True:

    print("\n===== Inventory Menu =====")
    print("1. Add Product")
    print("2. Search Product")
    print("3. Update Stock")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        warehouse.add_product()

    elif choice == "2":
        warehouse.search_product()

    elif choice == "3":
        warehouse.update_stock()

    elif choice == "4":
        print("Program Ended.")
        break

    else:
        print("Invalid choice.")