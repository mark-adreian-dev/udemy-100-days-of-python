import turtle as t
import random

turtle = t.Turtle()
screen = t.Screen()

t.colormode(1.0)

TURTLE_PACE = 300

canvas_width = screen.canvwidth
canvas_height = screen.canvheight

turtle.shape("turtle")
turtle.hideturtle()
turtle.penup()
turtle.goto(-50, 100)
turtle.pendown()
turtle.width(10)
turtle.speed(TURTLE_PACE)
directions = [0, 90, 180, 270]

def random_color():
    r = random.randint(0, 1)
    g = random.randint(0, 1)
    b = random.randint(0, 1)  
    return (r, g, b)

while True:
    turtle.color(random_color())
    random_direction = random.choice(directions)
    turtle.setheading(random_direction)
    turtle.forward(20)

screen.exitonclick()


 