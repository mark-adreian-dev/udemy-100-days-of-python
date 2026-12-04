from turtle import Turtle

class PongPaddle(Turtle):

    def __init__(
            self, 
            color, 
            position_x,
            window_height,
            window_width
    ):
        super().__init__()

        self.window_height = window_height
        self.window_width = window_width

        self.penup()
        self.setheading(90)
        self.shapesize(
            stretch_len=5,
            stretch_wid=1
        )
        
        self.goto(position_x, 0)
        self.color(color)
        self.shape("square")
        self.paddle_offset = 60

    def move_up(self):
        if self.is_collided_to_top():
            return
        self.setheading(90)
        self.forward(50)

    def move_down(self):
        if self.is_collided_to_bottom():
            return
        self.setheading(270)
        self.forward(50)

    def is_collided_to_top(self):
        head_postion_y = self.ycor()
        collided_on_top = (self.window_height / 2) - self.paddle_offset
        if head_postion_y >= collided_on_top:
            return True
        else:
            return False

    def is_collided_to_bottom(self):
            head_postion_y = self.ycor()
            collided_on_bottom = -(self.window_height / 2) + self.paddle_offset
    
            if head_postion_y <= collided_on_bottom:
                return True
            else:
                return False

    def follow_ball(self, ball):
        paddle_speed = 6

        paddle_height = 20 * self.shapesize()[0]
        max_y = (self.window_height / 2) - (paddle_height / 2)

        if ball.ycor() > self.ycor() and self.ycor() < max_y:
            self.sety(self.ycor() + paddle_speed)

        elif ball.ycor() < self.ycor() and self.ycor() > -max_y:
            self.sety(self.ycor() - paddle_speed)
        
        
