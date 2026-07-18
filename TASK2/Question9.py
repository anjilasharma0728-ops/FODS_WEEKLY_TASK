library = {}

for i in range(1, 4):

    print("\nEnter details of Book", i)

    title = input("Title: ")
    author = input("Author: ")
    isbn = input("ISBN: ")
    price = float(input("Price: "))

    library[title] = {
        "Author": author,
        "ISBN": isbn,
        "Price": price
    }

print("\nLibrary Records")
print("-" * 40)

for title, details in library.items():
    print("Title :", title)
    print("Author:", details["Author"])
    print("ISBN  :", details["ISBN"])
    print("Price : £", details["Price"])
    print("-" * 40)