from turtle import Turtle

class Player(Turtle):
    def __init__(self, window_height,):
        super().__init__()

        self.hideturtle()
        self.shape("turtle")
        self.penup()
        self.setheading(90)
       
        self.showturtle()
        self.speed("fastest")
        self.pace = 30
        self.window_height = window_height
        self.window_offset = 50

        self.reset_player_position()


    def reset_player_position(self):
        self.goto(0, (-self.window_height / 2) + self.window_offset)

    def is_player_reach_finish_line(self):
        head_postion_y = self.ycor()
        collided_on_top = (self.window_height / 2) - (self.window_offset * 5)

        if head_postion_y >= collided_on_top:
            return True
        else:
            return False

    def move_forward(self):
        position_y = self.ycor()
        position_x = self.xcor()
        self.goto(position_x, position_y + self.pace)

    def move_backward(self):
        position_y = self.ycor()
        position_x = self.xcor()
        self.goto(position_x, position_y - self.pace)
        