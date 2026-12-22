"""Week 2 - Program 3: Guess the Number Game.

Uses a while loop and the random module to let a player guess a secret
number between 1 and 100, giving 'too high' or 'too low' feedback while
counting valid attempts.
"""

import random


def play_guessing_game(low: int = 1, high: int = 100) -> None:
    """Run an interactive number guessing game within [low, high]."""
    secret_number = random.randint(low, high)
    attempts = 0

    print("=== Guess the Number Game ===")
    print(f"I have picked a number between {low} and {high}.")

    while True:
        raw_guess = input("Enter your guess: ").strip()

        try:
            guess = int(raw_guess)
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue

        if guess < low or guess > high:
            print(f"Please stay within the range {low} to {high}.")
            continue

        attempts += 1

        if guess > secret_number:
            print("Too high! Try a smaller number.")
        elif guess < secret_number:
            print("Too low! Try a larger number.")
        else:
            word = "try" if attempts == 1 else "tries"
            print(
                f"Correct! You guessed {secret_number} "
                f"in {attempts} {word}."
            )
            break


def main() -> None:
    """Start the number guessing game."""
    play_guessing_game()


if __name__ == "__main__":
    main()
