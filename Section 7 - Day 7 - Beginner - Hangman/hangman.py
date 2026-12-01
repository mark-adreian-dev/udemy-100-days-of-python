import random
from hangman_art import stages, logo
from hangman_words import word_list

lives = 6

chosen_word = random.choice(word_list)
placeholder = "_" * len(chosen_word)
display = list(placeholder)

print(logo)
print(chosen_word)


while "_" in display and lives > 0:
    print(f"LIVES LEFT: {lives}")
    print(f"Guess the word: {"".join(display)}")
    guess = input("Guess a letter: ").lower()

    if guess in display:
        print(f"You've already guessed {guess}")

    for position in range(len(chosen_word)):
        letter = chosen_word[position]
        if letter == guess:
       
            display[position] = letter

    if guess not in chosen_word:
        print("*" * 40)
        print(f"You guessed {guess}, that's not in the word. You lose a life.")
        lives -= 1
    else: 
        print("*" * 40)
        print(f"You guessed {guess}, that's in the word!")

    
    print(stages[lives])

print("*" * 40)
print("*" * 40)
if "_" not in display and lives > 0:
    print(f"You win! The word was {chosen_word}")
else:
    print(f"You lose! The word was {chosen_word}")
print("*" * 40)
print("*" * 40)