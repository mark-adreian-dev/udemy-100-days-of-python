from turtle import Turtle, Screen
from turtle_colors import colors
import random


turtle = Turtle()
screen = Screen()

TURTLE_PACE = 100

canvas_width = screen.canvwidth
canvas_height = screen.canvheight

turtle.shape("turtle")
turtle.hideturtle()
turtle.penup()
turtle.goto(-50, 100)
turtle.pendown()
turtle.showturtle()

for corner_count in range(3, 11):
    FULL_TURN = 360
    turtle.color(random.choice(colors))
    angle = FULL_TURN / corner_count

    for _ in range(corner_count):
        turtle.forward(100)
        turtle.right(angle)

screen.exitonclick()


 