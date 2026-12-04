import turtle as t
import colorgram as cg
import random

colors = cg.extract("resources/damien_hirst_spot_painting.jpg", 30) 

color_list = []

for color in colors:
    color_list.append((color.rgb.r, color.rgb.g, color.rgb.b))

turtle = t.Turtle()
screen = t.Screen()

canvas_height = screen.canvheight
canvas_width = screen.canvwidth

t.colormode(255)

turtle.speed(100)
turtle.penup()
turtle.goto(-canvas_width, canvas_height)

DOT_SIZE = 10
DISTANCE = 20

row_iteration = (canvas_width * 3) / (DOT_SIZE + DISTANCE)
column_iteration = (canvas_height * 3) / (DOT_SIZE + DISTANCE)

for iteration in range(1, int(column_iteration)):
    for _ in range(1, int(row_iteration)):
        random_color = random.choice(color_list)
        turtle.dot(DOT_SIZE, random_color)
        turtle.forward(DISTANCE)

    turtle.goto(-canvas_width, canvas_height - (iteration * DISTANCE))
    
screen.exitonclick()

