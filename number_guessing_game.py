"""Number Guessing Game
Guess the randomly generated number within limited attempts.
"""

import random

def main():
    print("---- Number Guessing Game ----")
    low, high = 1, 100
    number = random.randint(low, high)
    attempts = 0
    max_attempts = 7
    print(f"Guess a number between {low} and {high}. You have {max_attempts} attempts.")
    while attempts < max_attempts:
        try:
            guess = int(input("Your guess: "))
        except ValueError:
            print("Enter a valid integer.")
            continue
        attempts += 1
        if guess == number:
            print(f"Correct! You guessed in {attempts} attempts.")
            break
        elif guess < number:
            print("Too low.")
        else:
            print("Too high.")
    else:
        print(f"Sorry, the number was {number}. Better luck next time!")

if __name__ == '__main__':
    main()
