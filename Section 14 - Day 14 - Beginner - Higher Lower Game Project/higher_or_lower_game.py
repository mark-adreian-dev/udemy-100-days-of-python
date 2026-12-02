from art import logo, vs
from game_data import data
import random

def generated_data():
    random_data = random.choice(data)
    return random_data

def get_user_choice():
    user_choice = input("Who has more followers? Type 'A' or 'B':").lower()
    if user_choice != 'a' and user_choice != 'b':
        print("Invalid choice please try again.")
        return  get_user_choice()

    return user_choice

is_playing = True
score = 0
while is_playing:

    compare = generated_data()
    against = generated_data()

    compare_follower_count = compare['follower_count']
    against_follower_count = against['follower_count']

    print(logo)
    print(f"Compare A: {compare['name']}, {compare['description']}")

    print(vs)
    print(f"Against B: {against['name']}, {against['description']}")
    choice = get_user_choice()


    if choice == 'a':
        if compare_follower_count > against_follower_count:
            score += 1
            print("*" * 100)
        else:
            is_playing = False
    if choice == 'b':
        if against_follower_count > compare_follower_count:
            score += 1
            print("*" * 100)
        else:
            is_playing = False


print("\n" * 100)
print(logo)
print(f"Sorry, that's wrong. Final score: {score}")