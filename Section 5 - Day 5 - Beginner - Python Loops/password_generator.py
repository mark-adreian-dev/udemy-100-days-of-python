import random
from random import shuffle

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

print(r"""
    ____                                          __   ______                           __            
   / __ \____ ____________      ______  _________/ /  / ____/__  ____  ___  _________ _/ /_____  _____
  / /_/ / __ `/ ___/ ___/ | /| / / __ \/ ___/ __  /  / / __/ _ \/ __ \/ _ \/ ___/ __ `/ __/ __ \/ ___/
 / ____/ /_/ (__  |__  )| |/ |/ / /_/ / /  / /_/ /  / /_/ /  __/ / / /  __/ /  / /_/ / /_/ /_/ / /    
/_/    \__,_/____/____/ |__/|__/\____/_/   \__,_/   \____/\___/_/ /_/\___/_/   \__,_/\__/\____/_/     
                                                                                                      
""")

print("Welcome to the PyPassword Generator!")
nr_letters = int(input("How many letters would you like in your password? "))
nr_symbols = int(input(f"How many symbols would you like? "))
nr_numbers = int(input(f"How many numbers would you like? "))


characters = []

for i in range(0, nr_letters):
    random_index = random.randint(0, len(letters) -1)
    characters.append(letters[random_index])

for i in range(0, nr_symbols):
    random_index = random.randint(0, len(symbols) -1)
    characters.append(symbols[random_index])

for i in range(0, nr_numbers):
    random_index = random.randint(0, len(numbers) -1)
    characters.append(numbers[random_index])


password = ""
random.shuffle(characters)
for i in range(0, len(characters)):
    password += characters[i]

print(f"Here is your password: '{password}'")