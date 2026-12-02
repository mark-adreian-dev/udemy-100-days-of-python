from random import randint
dice_images = ["❶", "❷", "❸", "❹", "❺", "❻"]
dice_num = randint(1, 6)
print(dice_images[dice_num])


# Reproducing bug
dice_images = ["❶", "❷", "❸", "❹", "❺", "❻"]
"""
    Randint returns a random integer from a specified
    range including both endpoints which makes "randint(1, 6)"
    generate integers from 1 to 6.
     
    Now the ice_image has 6 items in the array and is accessible 
    by indexes starting from 0 - 5.
    
    Now with all of that given information when the dice_num value is 
    set to 6 from randint(1, 6) accessing items in the dice_image fails
    because it only expect indexes from 0 - 5.
"""
dice_num = 6
print(dice_images[dice_num])

"""
Solution:
could be to change the randint range to (0, 5) or (1, 6) and then subtract 1 from the dice_num when accessing the dice_images list.
"""