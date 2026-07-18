terms = int(input("Enter number of terms: "))

a = 0
b = 1
total = 0

print("Fibonacci Sequence:")

for i in range(terms):
    print(a, end=" ")
    total = total + a

    next_number = a + b
    a = b
    b = next_number

print("\nSum =", total)