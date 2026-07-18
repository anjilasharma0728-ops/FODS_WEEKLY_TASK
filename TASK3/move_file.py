'''
Move data from one file
to another.
'''

import os

current_folder = os.path.dirname(__file__)

source = input("Enter source filename: ")
destination = input("Enter destination filename: ")

source_path = os.path.join(current_folder, source)
destination_path = os.path.join(current_folder, destination)

with open(source_path, "r") as file:
    data = file.read()

with open(destination_path, "w") as file:
    file.write(data)

print("File copied successfully.")