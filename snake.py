import turtle

MOVE_DISTANCE = 20
BOUNDARY = 280

class Snake:
    def __init__(self):
        self.segments = []
        self.direction = "right"
        self.create_snake()
        self.head = self.segments[0]

    def create_snake(self):
        positions = [(0, 0), (-20, 0), (-40, 0)]
        for pos in positions:
            self.add_segment(pos)

    def add_segment(self, position):
        seg = turtle.Turtle("square")
        seg.color("white")
        seg.penup()
        seg.goto(position)
        self.segments.append(seg)

    def grow(self):
        self.add_segment(self.segments[-1].position())

    def move(self):
        for i in range(len(self.segments) - 1, 0, -1):
            self.segments[i].goto(
                self.segments[i - 1].xcor(),
                self.segments[i - 1].ycor()
            )

        if self.direction == "up":
            self.head.sety(self.head.ycor() + MOVE_DISTANCE)
        elif self.direction == "down":
            self.head.sety(self.head.ycor() - MOVE_DISTANCE)
        elif self.direction == "left":
            self.head.setx(self.head.xcor() - MOVE_DISTANCE)
        elif self.direction == "right":
            self.head.setx(self.head.xcor() + MOVE_DISTANCE)

        self.wrap_around()

    def wrap_around(self):
        if self.head.xcor() > BOUNDARY:
            self.head.setx(-BOUNDARY)
        if self.head.xcor() < -BOUNDARY:
            self.head.setx(BOUNDARY)
        if self.head.ycor() > BOUNDARY:
            self.head.sety(-BOUNDARY)
        if self.head.ycor() < -BOUNDARY:
            self.head.sety(BOUNDARY)

    def reset(self):
        for seg in self.segments:
            seg.goto(1000, 1000)
        self.segments.clear()
        self.create_snake()
        self.head = self.segments[0]
        self.direction = "right"

    # Controls
    def up(self):
        if self.direction != "down":
            self.direction = "up"

    def down(self):
        if self.direction != "up":
            self.direction = "down"

    def left(self):
        if self.direction != "right":
            self.direction = "left"

    def right(self):
        if self.direction != "left":
            self.direction = "right"
