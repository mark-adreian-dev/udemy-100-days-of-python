import random

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

print(r"""
    ____             __      ____                           _____      _                          
   / __ \____  _____/ /__   / __ \____ _____  ___  _____   / ___/_____(_)_____________  __________
  / /_/ / __ \/ ___/ //_/  / /_/ / __ `/ __ \/ _ \/ ___/   \__ \/ ___/ / ___/ ___/ __ \/ ___/ ___/
 / _, _/ /_/ / /__/ ,<    / ____/ /_/ / /_/ /  __/ /      ___/ / /__/ (__  |__  ) /_/ / /  (__  ) 
/_/ |_|\____/\___/_/|_|  /_/    \__,_/ .___/\___/_/      /____/\___/_/____/____/\____/_/  /____/  
                                    /_/                                                           
""")

hand_shapes = [rock, paper, scissors]
user_shape_choice = int(input("What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors: "))
computer_shape_choice = random.randint(0, len(hand_shapes) - 1)


if user_shape_choice >= 3 or user_shape_choice < 0:
    print("You entered an invalid number. You lose!")

else:
    print(f"You chose: {hand_shapes[user_shape_choice]}")
    print(f"Computer chose: {hand_shapes[computer_shape_choice]}")

    if user_shape_choice == computer_shape_choice:
        print("Draw!")

    elif (user_shape_choice == 0 and computer_shape_choice == 2) or \
         (user_shape_choice == 1 and computer_shape_choice == 0) or \
         (user_shape_choice == 2 and computer_shape_choice == 1):
        print("You win!")

    else:
        print("Computer wins!")