from turtle import Turtle, Screen
import random

screen = Screen()
screen.listen()
screen.setup(width=500, height=400)

canvas_height = screen.window_height()
canvas_width = screen.window_width()

TURTLES = ("red", "blue", "green", "yellow", "purple")

PLACEMENT_OFFSET = 20
RACE_START_POSITION = int(-canvas_width / 2) + PLACEMENT_OFFSET
RACE_FINISH_POSITION = int(canvas_width / 2) - (PLACEMENT_OFFSET * 2)
turtle_racers = []

def move_forward(turtle, pace): 
    turtle.forward(pace)

def place_turtle(turtle, y):
    turtle.penup()
    turtle.goto(x=RACE_START_POSITION, y=y)

def setup_turtles():
    position = PLACEMENT_OFFSET * len(TURTLES)
    for turtle_index in range(len(TURTLES)):
        turtle = Turtle()
        turtle.shape("turtle")
        turtle.color(TURTLES[turtle_index])

        place_turtle(turtle=turtle, y=position)
        position -= PLACEMENT_OFFSET * 2
        turtle_racers.append(turtle)

def take_bet():
    user_bet = screen.textinput(title="Make your bet", prompt=f"Which turtle will win in the race? Enter the color ({"/".join(TURTLES)}): ")
    if user_bet.lower() not in TURTLES:
        print("Invalid Input please try again")
        return take_bet();
    return user_bet

bet = take_bet()
setup_turtles()

race_is_on = True

while race_is_on:
    for racer_index in range(len(turtle_racers)):
        random_pace = random.randint(1, 10)
        move_forward(turtle_racers[racer_index], random_pace)

        if turtle_racers[racer_index].xcor() >= RACE_FINISH_POSITION:
            print(f"Turtle {TURTLES[racer_index]} wins the race!")
            if bet.lower() != TURTLES[racer_index]:
                print("You lose the bet!")
            else:
                print("You win!")

            race_is_on = False

screen.exitonclick()