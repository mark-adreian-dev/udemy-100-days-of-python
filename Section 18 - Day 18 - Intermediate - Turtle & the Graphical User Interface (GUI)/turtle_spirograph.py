import turtle as t
import math
import random

turtle = t.Turtle()
screen = t.Screen()

t.colormode(1.0)

TURTLE_PACE = 300
FULL_TURN = 360
GAP = 10

canvas_width = screen.canvwidth
canvas_height = screen.canvheight

screen.bgcolor("black")

turtle.shape("turtle")
turtle.hideturtle()

turtle.penup()
turtle.pendown()
turtle.width(1)
turtle.speed(TURTLE_PACE)
directions = [0, 90, 180, 270]

def random_color():
    r = random.randint(0, 1)
    g = random.randint(0, 1)
    b = random.randint(0, 1)  
    return (r, g, b)

for _ in range(0, math.ceil(FULL_TURN / GAP)):
    turtle.color(random_color())
    turtle.circle(100)
    heading = turtle.heading()
    turtle.setheading(heading + GAP)
    turtle.circle(100)


screen.exitonclick()


 