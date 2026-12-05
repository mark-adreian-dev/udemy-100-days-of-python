from turtle import Turtle

class StateMarker(Turtle):

    def __init__(self):
        super().__init__()

        self.hideturtle()
        self.penup()
        self.pensize(5)

    def mark_state(self, state_name, x, y):
        self.goto(x, y)
        self.pendown()
        self.write(f"{state_name}", align="center", font=("Arial", 8, "bold"))
        self.penup()

    def game_over(self):
        self.home()
        self.pendown()
        self.write("Game Over.", align="center", font=("Arial", 8, "bold"))
        