'''
This program reads a CSV file using Pandas
and displays scatter plots using Matplotlib.
'''

import pandas as pd
import matplotlib.pyplot as plt
import os

folder = os.path.dirname(__file__)
file_name = os.path.join(folder, "sales_data.csv")

# Read the CSV file
data = pd.read_csv(file_name)

# Scatter Plot 1
# Quantity vs Unit Price

plt.figure(figsize=(6,4))
plt.scatter(data["Quantity"], data["Unit_Price"])
plt.title("Quantity vs Unit Price")
plt.xlabel("Quantity")
plt.ylabel("Unit Price")
plt.grid(True)
plt.show()

# Scatter Plot 2
# Discount vs Total Sales

plt.figure(figsize=(6,4))
plt.scatter(data["Discount"], data["Total_Sales"])
plt.title("Discount vs Total Sales")
plt.xlabel("Discount")
plt.ylabel("Total Sales")
plt.grid(True)
plt.show()

# Scatter Plot 3
# Rating vs Total Sales

plt.figure(figsize=(6,4))
plt.scatter(data["Rating"], data["Total_Sales"])
plt.title("Rating vs Total Sales")
plt.xlabel("Rating")
plt.ylabel("Total Sales")
plt.grid(True)
plt.show()

# Scatter Plot 4
# Store Location vs Revenue

plt.figure(figsize=(6,4))
plt.scatter(data["Store_Location"], data["Revenue"])
plt.title("Store Location vs Revenue")
plt.xlabel("Store Location")
plt.ylabel("Revenue")
plt.grid(True)
plt.show()