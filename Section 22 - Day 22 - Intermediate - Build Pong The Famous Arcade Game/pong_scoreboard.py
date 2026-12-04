from turtle import Turtle

class PongScoreboard(Turtle):

    def __init__(
            self,
            pen_color,
            window_height,
            window_width,
            position_x
        ):
        super().__init__()

        self.pen_color = pen_color
        self.window_height = window_height
        self.window_width = window_width
        self.position_x = position_x
        self.font_size = 24
        self.text_screen_offset = self.font_size + 20

        self.hideturtle()
        self.penup()
        self.pencolor(self.pen_color)

        self.update_score(0)

    def update_score(self, score):
        self.clear()
        self.goto(
            self.position_x,
            int(self.window_height / 2) - self.text_screen_offset
        )
        self.write(
            f"Score: {score}",
            align="center",
            font=("Arial", self.font_size, "normal")
        )

    def game_over(self, message):
        self.penup()
        self.goto(0, 0)
        self.pendown()
        self.write(
            message,
            align="center",
            font=("Arial", 36, "bold")
        )