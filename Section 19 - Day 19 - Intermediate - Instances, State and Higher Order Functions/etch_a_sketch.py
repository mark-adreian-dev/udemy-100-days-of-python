from turtle import Turtle, Screen

turtle = Turtle()
screen = Screen()
screen.listen()

turtle.speed("fastest")

TURTLE_PACE = 20
TURTLE_TURN_PACE = 10

def move_forward(): 
    turtle.forward(TURTLE_PACE)

def move_backwards():
    turtle.backward(TURTLE_PACE)

def move_clockwise():
    turtle.right(TURTLE_TURN_PACE)

def move_counter_clockwise():
    turtle.left(TURTLE_TURN_PACE)

def clear_screen():
    turtle.penup()
    turtle.clear()
    turtle.home()
    turtle.pendown()

screen.onkey(key="w", fun=move_forward)
screen.onkey(key="s", fun=move_backwards)
screen.onkey(key="a", fun=move_counter_clockwise)
screen.onkey(key="d", fun=move_clockwise)
screen.onkey(key="c", fun=clear_screen)
screen.exitonclick()