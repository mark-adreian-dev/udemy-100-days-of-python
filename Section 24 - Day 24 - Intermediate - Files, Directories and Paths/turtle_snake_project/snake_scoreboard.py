from turtle import Turtle

class SnakeScoreboard(Turtle):

    def __init__(
            self, 
            pen_color,
            window_height,
            window_width
        ):
        super().__init__()

        self.score = 0
        self.highscore = self.read_highscore()
        self.pen_color = pen_color
        self.window_height = window_height
        self.window_width = window_width
        self.font_size = 24
        self.text_screen_offset = self.font_size + 20
        self.hideturtle()
        self.penup()
        self.pencolor(self.pen_color)
        
    
        self.goto(0, int(self.window_height / 2) - self.text_screen_offset)
        self.write(f"Score: {self.score} | Highscore: {self.highscore}", align="center", font=("Arial", 24, "normal"))

    def update_score(self, score):
        self.score = score
        self.clear()
        self.write(f"Score: {self.score} | Highscore: {self.highscore}", align="center", font=("Arial", 24, "normal"))

    # def game_over(self, message):
    #     self.clear()
    #     self.write(f"Score: {self.score}", align="center", font=("Arial", 24, "normal"))

    #     self.penup()
    #     self.goto(0, 0)
    #     self.write(f"{message}, Game Over!", align="center", font=("Arial", 24, "normal"))
        
    def reset_scoreboard(self):
        if self.score > self.highscore:
            self.highscore = self.score
            self.save_highscore(self.score)

        self.score = 0
        self.update_score(score=self.score)

    def read_highscore(self):
        with open("./score.txt", "r") as file:
            highscore = int(file.read())
            return highscore

    def save_highscore(self, highscore):
        with open("./score.txt", "w") as file:
            file.write(str(highscore))
    
