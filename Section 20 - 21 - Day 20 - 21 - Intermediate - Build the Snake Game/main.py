from turtle import Screen
from snake import Snake
from snake_food import SnakeFood
from snake_scoreboard import SnakeScoreboard

screen = Screen()
screen.setup(width=1000, height=1000)

window_height = screen.window_height()
window_width = screen.window_width()

screen.bgcolor("black")
screen.tracer(0)
screen.listen()

snake = Snake(
    color="blue", 
    border_color="white",
    segment_inital_count=3,
    snake_segment_size=1,
    window_width=window_width,
    window_height=window_height
)

food = SnakeFood(
    food_color="blue", 
    border_color="white",
    window_width=window_width,
    window_height=window_height,
)

scoreboard = SnakeScoreboard(
    pen_color="white",
    window_width=window_width,
    window_height=window_height
)

screen.onkey(key="w", fun=snake.set_heading_north)
screen.onkey(key="d", fun=snake.set_heading_east)
screen.onkey(key="a", fun=snake.set_heading_west)
screen.onkey(key="s", fun=snake.set_heading_south)

score = 0
speed = 50
def snake_game():
    global score, speed
    print(snake.is_collided_to_wall())

    if snake.is_collided_to_wall():
        scoreboard.game_over("You hit a wall")

    elif snake.is_collided_to_itself():
        scoreboard.game_over("You bite your self")

    else:
        snake.move()
 
        if food.distance(snake.snake_head) <= 20:
            food.refresh()
            snake.add_segment()
            score += 1
            scoreboard.update_score(score=score)

            if score % 10 == 0 and speed != 15:
                speed -= 5

        screen.update()
        screen.ontimer(snake_game, speed)


snake_game()
screen.exitonclick()