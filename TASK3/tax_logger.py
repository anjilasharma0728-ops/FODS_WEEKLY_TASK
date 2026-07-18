'''
This program calculates tax
and saves the results to tax_log.txt.
'''

from datetime import datetime

total_tax = 0

file = open("tax_log.txt", "a")

while True:

    price = input("Enter price (or finished): ")

    if price.lower() == "finished":
        break

    price = float(price)

    tax = price * 0.15
    final_price = price + tax

    total_tax += tax

    file.write(f"{datetime.now()} | Price={price} Tax={tax} Final={final_price}\n")

file.close()

print("Total Tax Processed =", total_tax)