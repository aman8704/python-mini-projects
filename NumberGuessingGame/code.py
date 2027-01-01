# Number Guessing Game
import random

EASY_ATTEMPTS = 10
HARD_ATTEMPTS = 5


def check_answer(guess, number):
    if guess > number:
        print("Too high!")
        return False
    elif guess < number:
        print("Too low!")
        return False
    else:
        print("Correct! You guessed the number.")
        return True


def play_game(attempts, number):
    while attempts > 0:
        print(f"\nYou have {attempts} attempts remaining.")
        guess = int(input("Enter your guess: "))

        if check_answer(guess, number):
            return
        attempts -= 1

    print("You've run out of attempts.")
    print(f"The correct number was {number}.")

print("Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 100.")

number = random.randint(1, 100)

level = input("Choose difficulty ('Easy' or 'Hard'): ").lower()

if level == "easy":
    play_game(EASY_ATTEMPTS, number)
elif level == "hard":
    play_game(HARD_ATTEMPTS, number)
else:
    print("Invalid choice! Please restart and choose Easy or Hard.")
