start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))

print("Numbers are:")

for number in range(start, end + 1):

    if number % 7 == 0 and number % 5 != 0:
        print(number)