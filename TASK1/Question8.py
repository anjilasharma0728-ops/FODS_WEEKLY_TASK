number = input("Enter a 5-digit positive number: ")

if len(number) == 5 and number.isdigit():

    if number == number[::-1]:
        print("It is a Palindrome.")
    else:
        print("It is NOT a Palindrome.")

else:
    print("Invalid input. Please enter exactly 5 digits.")