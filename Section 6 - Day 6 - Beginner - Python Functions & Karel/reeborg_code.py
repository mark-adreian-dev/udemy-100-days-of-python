# Reeborg Code Hurldle 1 and 2
def turn_right():
    turn_left() 
    turn_left() 
    turn_left() 

def jump():
    move()
    turn_left()
    move()
    turn_right()
    move()
    turn_right()
    move()
    turn_left()

while not at_goal():
    jump()

# Reeborg Code Hurldle 3 and 4
def turn_right():
    turn_left() 
    turn_left() 
    turn_left() 

def jump():
    turn_left()
    move()
    turn_right()
    move()
    turn_right()
    move()
    turn_left()

while not at_goal():
    if front_is_clear():
        move()
    elif wall_in_front():
        jump()


# Reeborg Code Hurldle 4
def turn_right():
    turn_left() 
    turn_left() 
    turn_left() 
    move()
    
while not at_goal():
    if right_is_clear():
        turn_right()
    elif front_is_clear() and right_is_clear():
        turn_right()
    elif wall_in_front() and wall_on_right():
        turn_left()
    else:
        move()