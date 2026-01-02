import turtle
from snake import Snake
from food import Food
from scoreboard import ScoreBoard

# Screen setup
screen = turtle.Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Snake Game - Press S to Start")
screen.tracer(0)

snake = Snake()
food = Food()
scoreboard = ScoreBoard()

delay = 120
game_started = False

# CONTROLS
screen.listen()
screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")

def start_game():
    global game_started
    if not game_started:
        game_started = True
        game_loop()


screen.onkey(start_game, "s")
screen.onkey(start_game, "S")

# GAME LOOP
def game_loop():
    global delay
    global game_started

    if not game_started:
        return

    screen.update()
    snake.move()

    # Food collision
    if snake.head.distance(food) < 15:
        food.refresh()
        snake.grow()
        scoreboard.increase()
        delay = max(60, int(delay * 0.95))

    # Self collision
    for seg in snake.segments[1:]:
        if snake.head.distance(seg) < 10:
            scoreboard.reset()
            snake.reset()
            delay = 120
            game_started = False
            return

    screen.ontimer(game_loop, delay)


screen.mainloop()
