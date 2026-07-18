import random

number = random.randint(1, 10)

attempts = 3

while attempts > 0:

    guess = int(input("Guess a number (1-10): "))

    if guess == number:
        print("Congratulations! You won!")
        break

    elif guess > number:
        print("Too High.")

    else:
        print("Too Low.")

    attempts -= 1

if attempts == 0:
    print("Game Over!")
    print("The correct number was", number)