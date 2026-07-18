'''
This program asks the user to enter
15 numbers, sorts them and displays
different slices of the list.
'''

numbers = []

print("Enter 15 numbers:")

for i in range(15):
    num = int(input("Enter number: "))
    numbers.append(num)

# Sort the list
numbers.sort()

print("\nSorted List:")
print(numbers)

print("\nIndex 2 to 5:")
print(numbers[2:5])

print("\nIndex 5 to 10:")
print(numbers[5:10])

print("\nIndex 10 to 15:")
print(numbers[10:15])