
from turtle import Screen
from crossing_car import CrossingCar
from player import Player
from scoreboard import Scoreboard
import random

screen = Screen()
screen.setup(width=1000, height=1000)
screen.colormode(255)
screen.tracer(0)

window_height = screen.window_height()
window_width = screen.window_width()

scoreboard = Scoreboard(
    pen_color="black",
    window_width=window_width,
    window_height=window_height
)

player = Player(window_height=window_height)

screen.listen()
screen.onkeypress(key="w", fun=player.move_forward)
screen.onkeypress(key="s", fun=player.move_backward)

cars = []
game_is_on = True
level = 1
pacing = 30

def generate_spawn_location():
    y_spawn_point = random.randint(-300, 280)
    x_spawn_point = random.randint(500, 550)

    return x_spawn_point, y_spawn_point


def spawn_cars():
    
    spawn_point = generate_spawn_location()

    spawn_x, spawn_y = spawn_point

    # Check whether another car is too close
    can_spawn = all(
        abs(car.ycor() - spawn_y) >= 40
        or abs(car.xcor() - spawn_x) >= 100
        for car in cars
    )

    if can_spawn:
        car = CrossingCar()
        car.spawn(spawn_x, spawn_y)
        cars.append(car)

def check_collision():
    for car in cars:
        if (
            abs(player.xcor() - car.xcor()) < 40
            and abs(player.ycor() - car.ycor()) < 20
        ):
            return True

    return False

def cross_game():
    global level, game_is_on, pacing

    if not game_is_on:
        return

    # Generate cars occasionally
    spawn_cars()

    # Move existing cars
    for car in cars[:]:
        car.move(pacing=pacing)

        # Remove cars that leave the screen
        if car.xcor() < -window_width / 2 - 100:
            car.hideturtle()
            cars.remove(car)

    # Check player collision
    if check_collision():
        game_is_on = False
        scoreboard.game_over("GAME OVER")
        screen.update()
        return

    # Check whether player reaches the finish line
    if player.is_player_reach_finish_line():
        level += 1
        pacing += 5
        scoreboard.update_level(level=level)
        player.reset_player_position()

    screen.update()

    # Schedule the next game-loop iteration
    screen.ontimer(cross_game, 100)


cross_game()

screen.exitonclick()
