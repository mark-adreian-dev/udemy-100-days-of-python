from turtle import Turtle


class Scoreboard(Turtle):

    def __init__(
            self, 
            pen_color,
            window_height,
            window_width
        ):
        super().__init__()
        self.pen_color = pen_color
        self.window_height = window_height
        self.window_width = window_width
        self.font_size = 24
        self.text_screen_offset = self.font_size + 20
        self.hideturtle()
        self.penup()
        self.pencolor(self.pen_color)
        
    
        self.goto(0, int(self.window_height / 2) - self.text_screen_offset)
        self.write("Level: 1", align="center", font=("Arial", 24, "normal"))

    def update_level(self, level):
        self.clear()
        self.write(f"Level: {level}", align="center", font=("Arial", 24, "normal"))

    def game_over(self, message):
        self.penup()
        self.goto(0, 0)
        self.pendown()
        self.write(f"{message}, Game Over!", align="center", font=("Arial", 24, "normal"))
        
    

