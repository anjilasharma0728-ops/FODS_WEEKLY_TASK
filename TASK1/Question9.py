total = 0

while True:

    print("\n----- MENU -----")
    print("1. Add Item Price")
    print("2. Apply 10% Discount")
    print("3. View Total and Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        price = float(input("Enter item price: £"))
        total = total + price

    elif choice == "2":
        total = total * 0.90
        print("10% discount applied.")

    elif choice == "3":
        print("Final Total = £", total)
        break

    else:
        print("Invalid Choice.")