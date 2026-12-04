from turtle import Turtle

class SnakeSegment(Turtle):
    def __init__(self, color, segment_size, border_color):
        super().__init__()

        self.penup()
        self.hideturtle()
        self.speed(10)
        self.shape("square")

        self.shapesize(
            stretch_wid=segment_size,
            stretch_len=segment_size,
            outline=1
        )

        self.color(color)
        self.pencolor(border_color)