import turtle
import random

class Food(turtle.Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("red")
        self.penup()
        self.speed(0)
        self.refresh()

    def refresh(self):
        self.goto(
            random.randint(-260, 260),
            random.randint(-260, 260)
        )
