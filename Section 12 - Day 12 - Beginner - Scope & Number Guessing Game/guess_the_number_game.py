from art import logo
import random

DIFFICULTIES = ["easy", "hard"]

def choose_difficulty():
    game_mode = input("Choose difficulty: easy or hard? ").lower()
    if game_mode not in DIFFICULTIES:
        print("Chosen difficulty is invalid, Please try to choose between easy and hard")
        return choose_difficulty()

    return game_mode

def guess_number_game():
    lives = 0
    guess_range = 0
    print(logo)
    print("Welcome to Number Guessing Game")
    difficulty = choose_difficulty()

    if difficulty == DIFFICULTIES[0]:
        lives = 10
        guess_range = 100
    if difficulty == DIFFICULTIES[1]:
        lives = 5
        guess_range = 200


    number_to_guess = random.randint(1, guess_range)
    print(f"I'm thinking of a number between 1 and {guess_range}.")
    is_number_guessed = False

    while not is_number_guessed and lives != 0:
        print(f"You have {lives} attempts remaining to guess the number.")
        user_guess = int(input("Make a guess: "))
        if user_guess < number_to_guess:
            print("Your guess is too low.")
            lives -= 1
        elif user_guess > number_to_guess:
            print("Your guess is too high.")
            lives -= 1
        else:
            is_number_guessed = True

    if is_number_guessed == True:
        print(f"You guessed the number {number_to_guess}.")
    else:
        print("You've run out of guesses, you lose.")

guess_number_game()









