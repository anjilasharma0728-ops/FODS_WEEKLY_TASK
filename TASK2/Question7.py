def count_vowels(text):

    vowels = {"a":0, "e":0, "i":0, "o":0, "u":0}

    text = text.lower()

    for letter in text:
        if letter in vowels:
            vowels[letter] += 1

    return vowels

sentence = input("Enter a sentence: ")

print(count_vowels(sentence))