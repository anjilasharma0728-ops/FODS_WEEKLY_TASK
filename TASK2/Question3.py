def palindrome(text):
    text = text.lower()

    if text == text[::-1]:
        print("It is a palindrome.")
    else:
        print("It is not a palindrome.")

word = input("Enter a word: ")
palindrome(word)