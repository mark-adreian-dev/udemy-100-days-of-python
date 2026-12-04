from turtle import Turtle

class PongDivider(Turtle):
    def __init__(self, window_height):
        super().__init__()

        self.window_height = window_height

   
        self.pencolor("white")
        self.pensize(10)
        self.setheading(90)
        self.penup()
        self.shape("square")
        self.goto(0, -window_height / 2)
        self.pendown()
    

    def draw_divider(self, pace):
        for _ in range(int(self.window_height / pace)):
            self.forward(pace)
            self.penup()
            self.forward(pace + 10)
            self.pendown()
