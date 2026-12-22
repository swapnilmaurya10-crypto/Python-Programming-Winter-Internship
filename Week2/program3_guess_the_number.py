# Program 3: Guess the Number Game
# Uses a while loop and the random module to give high/low hints
# and count how many valid tries the player takes.

import random

secret_number = random.randint(1, 100)
tries = 0

print("Guess the Number (between 1 and 100)")
print("-" * 36)

while True:
    user_input = input("Enter your guess: ").strip()

    try:
        guess = int(user_input)
    except ValueError:
        print("Invalid input. Enter a whole number.")
        continue

    if guess < 1 or guess > 100:
        print("Please guess a number from 1 to 100.")
        continue

    tries += 1

    if guess > secret_number:
        print("Too high! Try again.")
    elif guess < secret_number:
        print("Too low! Try again.")
    else:
        word = "try" if tries == 1 else "tries"
        print(f"\nCorrect! The number was {secret_number}.")
        print(f"You guessed it in {tries} {word}.")
        break
