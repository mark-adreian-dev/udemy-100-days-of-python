from turtle import Turtle
import random


class CrossingCar(Turtle):
    def __init__(self):
        super().__init__()

        self.penup()
        self.hideturtle()
        self.shape("square")
        self.shapesize(
            stretch_len=3,
            stretch_wid=1,
            outline=1
        )

        self.color(self.random_color())
        self.setheading(180)

    def spawn(self, position_x, position_y):
        self.goto(position_x, position_y)
        self.showturtle()

    def move(self, pacing=10):
        self.forward(pacing)

    def random_color(self):
        r = random.randint(0, 255)
        g = random.randint(0, 255)
        b = random.randint(0, 255)
        return (r, g, b)