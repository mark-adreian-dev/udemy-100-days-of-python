
from turtle import Turtle
import random


class PongBall(Turtle):
    def __init__(self, color, window_height, window_width):
        super().__init__()

        self.window_height = window_height
        self.window_width = window_width

        self.shape("circle")
        self.color(color)
        self.penup()

        # Speed configuration
        self.base_speed = 1
        self.ball_speed = self.base_speed
        self.max_speed = 3
        self.speed_increment = 1

        # Initial direction
        self.x_move = -10
        self.y_move = random.uniform(-10, 10)

    def move(self):
        if (
            self.is_ball_passed_through_paddle_on_left()
            or self.is_ball_passed_through_paddle_on_right()
        ):
            self.reset_position()
        else:
            new_x = self.xcor() + (self.x_move * self.ball_speed)
            new_y = self.ycor() + (self.y_move * self.ball_speed)
            self.goto(new_x, new_y)

    def bounce_y(self):
        self.y_move *= -1

    def bounce_x(self):
        self.x_move *= -1

    def check_wall_collision(self):
        if self.ycor() >= self.window_height / 2 - 10:
            self.sety(self.window_height / 2 - 10)
            self.bounce_y()

        elif self.ycor() <= -self.window_height / 2 + 10:
            self.sety(-self.window_height / 2 + 10)
            self.bounce_y()

    def is_ball_passed_through_paddle_on_right(self):
        return self.xcor() >= self.window_width / 2 - 10

    def is_ball_passed_through_paddle_on_left(self):
        return self.xcor() <= -self.window_width / 2 + 10

    def reset_position(self):
        random_y = random.uniform(
            -self.window_height / 2 + 50,
            self.window_height / 2 - 50
        )
        self.goto(0, random_y)

        self.x_move = -10
        self.y_move = random.uniform(-10, 10)

        # Restore original speed
        self.reset_speed()

    def increase_speed(self):
        self.ball_speed = min(
            self.ball_speed + self.speed_increment,
            self.max_speed
        )

    def reset_speed(self):
        self.ball_speed = self.base_speed
