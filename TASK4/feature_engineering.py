'''
This program reads sales_data.csv,
creates new columns, and displays
the updated data.
'''

import pandas as pd
import os

# Get the folder where this Python file is stored
folder = os.path.dirname(__file__)
file_name = os.path.join(folder, "sales_data.csv")

# Read the CSV file
data = pd.read_csv(file_name)

# Create a new column for Tax Amount
data["Tax_Amount"] = data["Total_Sales"] * 0.15

# Create Sales Category
category = []

for sales in data["Total_Sales"]:

    if sales < 500:
        category.append("Low Volume")

    elif sales < 2000:
        category.append("Standard")

    elif sales < 5000:
        category.append("High Performance")

    else:
        category.append("Executive Tier")

# Add the new column
data["Sales_Category"] = category

# Display the updated data
print(data)

# Save the updated data to a new CSV file
output_file = os.path.join(folder, "updated_sales_data.csv")
data.to_csv(output_file, index=False)

print("\nUpdated file saved as 'updated_sales_data.csv'")