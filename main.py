import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

# Screen setup
screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("white")
screen.title("Turtle Crossing Game")
screen.tracer(0)

# Create objects
player = Player()
car_manager = CarManager()
scoreboard = Scoreboard()

screen.listen()
screen.onkey(player.move_up, "Up")

game_is_on = True

def start_game():
    global game_is_on
    game_is_on = True

    while game_is_on:
        time.sleep(0.1)
        screen.update()

        car_manager.create_car()
        car_manager.move_cars()

        # Collision
        for car in car_manager.all_cars:
            if car.distance(player) < 20:
                game_is_on = False
                scoreboard.game_over()
                return   # ⛔ EXIT LOOP SAFELY

        # Level complete
        if player.is_at_finish_line():
            player.reset_player()
            car_manager.level_up()
            scoreboard.increase_level()

def restart_game():
    scoreboard.reset_score()
    player.reset_player()
    car_manager.reset_cars()
    start_game()

screen.onkey(restart_game, "r")
screen.onkey(restart_game, "R")

start_game()
screen.exitonclick()
