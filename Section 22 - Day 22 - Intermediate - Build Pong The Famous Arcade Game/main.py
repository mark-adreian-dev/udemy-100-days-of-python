from turtle import Screen
from pong_paddle import PongPaddle
from pong_divider import PongDivider
from pong_ball import PongBall
from pong_scoreboard import PongScoreboard

screen = Screen()
screen.setup(width=1500, height=600)

window_height = screen.window_height()
window_width = screen.window_width()
window_offset = 30

screen.bgcolor("black")
screen.tracer(0)
screen.listen()

player_paddle = PongPaddle(
    color="white", 
    position_x=(-window_width / 2) + window_offset,
    window_height=window_height,
    window_width=window_width
)

computer_paddle = PongPaddle(
    color="white", 
    position_x=(window_width / 2) - window_offset,
    window_height=window_height,
    window_width=window_width
)

ball = PongBall(
    color="red", 
    window_height=window_height,
    window_width=window_width
)

player_scoreboard = PongScoreboard(
    pen_color="white",
    window_height=window_height,
    window_width=window_width,
    position_x=-100
)

computer_scoreboard = PongScoreboard(
    pen_color="white",
    window_height=window_height,
    window_width=window_width,
    position_x=100
)

divider = PongDivider(window_height=window_height)
divider.draw_divider(20)

screen.onkeypress(key="w", fun=player_paddle.move_up)
screen.onkeypress(key="s", fun=player_paddle.move_down)

computer_score = 0
player_score = 0
winning_score = 10
game_is_on = True

def update_score():
    global computer_score, player_score, game_is_on

    if ball.is_ball_passed_through_paddle_on_left():
        computer_score += 1
        computer_scoreboard.update_score(computer_score)
        ball.reset_position()

    elif ball.is_ball_passed_through_paddle_on_right():
        player_score += 1
        player_scoreboard.update_score(player_score)
        ball.reset_position()

    # Check for winner
    if player_score == winning_score:
        game_is_on = False
        player_scoreboard.game_over("YOU WIN!")

    elif computer_score == winning_score:
        game_is_on = False
        computer_scoreboard.game_over("YOU LOSE!")

def pong_game():
    if game_is_on:
        ball.move()
        ball.check_wall_collision()

        update_score()

        if not game_is_on:
            screen.update()
            return

        computer_paddle.follow_ball(ball)

        # Player paddle collision
        if (
            ball.x_move < 0
            and ball.xcor() < player_paddle.xcor() + 20
            and ball.xcor() > player_paddle.xcor() - 20
            and abs(ball.ycor() - player_paddle.ycor()) < 60
        ):
            ball.bounce_x()
            ball.increase_speed()

        # Computer paddle collision
        if (
            ball.x_move > 0
            and ball.xcor() > computer_paddle.xcor() - 20
            and ball.xcor() < computer_paddle.xcor() + 20
            and abs(ball.ycor() - computer_paddle.ycor()) < 60
        ):
            ball.bounce_x()
            ball.increase_speed()

        screen.update()
        screen.ontimer(pong_game, 20)

pong_game()
screen.exitonclick()