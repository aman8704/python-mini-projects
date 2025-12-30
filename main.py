import turtle
import random

screen = turtle.Screen()
screen.setup(width=500, height=400)

colours = ["red", "orange", "yellow", "green", "blue", "purple"]
y_pos = [80, 50, 20, -10, -40, -70]
all_turtles = []

# Create turtles
for turtle_ind in range(6):
    new_turtle = turtle.Turtle(shape="turtle")
    new_turtle.color(colours[turtle_ind])
    new_turtle.penup()
    new_turtle.goto(x=-230, y=y_pos[turtle_ind])
    all_turtles.append(new_turtle)

# User input
user_guess = screen.textinput(
    title="Make a Guess",
    prompt="Which turtle will win the race?\n(red, orange, yellow, green, blue, purple)"
)

is_race_on = False

if user_guess:
    is_race_on = True

# Start race
while is_race_on:
    for turtle in all_turtles:
        if turtle.xcor() >= 230:
            is_race_on = False
            winning_col = turtle.pencolor()

            if winning_col == user_guess:
                print(f"Congratulations! {winning_col} turtle won!")
            else:
                print(f"You lost! {winning_col} turtle won!")

        rand_dist = random.randint(0, 10)
        turtle.forward(rand_dist)

screen.exitonclick()
