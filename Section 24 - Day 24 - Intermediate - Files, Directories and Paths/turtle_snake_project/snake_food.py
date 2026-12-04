from turtle import Turtle
import random

class SnakeFood(Turtle):

    def __init__(
            self, 
            food_color, 
            border_color,
            window_height,
            window_width
        ):
        super().__init__()
        self.food_color = food_color
        self.border_color = border_color
        self.dimension = 1
        self.penup()  
        self.color(food_color)
        self.pencolor(self.border_color)
        self.shape("circle")
        self.shapesize(
            stretch_wid=self.dimension,
            stretch_len=self.dimension,
            outline=self.dimension
        )

        self.window_height = window_height
        self.window_width = window_width
        

        self.refresh()

    def refresh(self):
        wall_offset = 20
        window_width = int(self.window_width / 2) - wall_offset
        window_height = int(self.window_height / 2) - wall_offset
        random_x = random.randrange(-window_width, window_width + 1, self.dimension)
        random_y = random.randrange(-window_height, window_height + 1, self.dimension)
        self.goto(random_x, random_y)
       


