from turtle import Turtle

STARTING_POSITION = (0, -285)
MOVE_DISTANCE = 30
FINISH_LINE_Y = 280

class Player(Turtle):
    def __init__(self):
        super().__init__(shape = 'turtle')
        self.penup()
        self.color('DarkOliveGreen')
        self.start_position()

    def go_up(self):
        if self.ycor() < 270:
            if self.heading() != 90:
                self.seth(90)
            self.fd(MOVE_DISTANCE)

    def go_down(self):
        if self.ycor() > -270:
            if self.heading() != 270:
                self.seth(270)
            self.fd(MOVE_DISTANCE)

    def go_left(self):
        if self.xcor() > -270:
            if self.heading() != 180:
                self.seth(180)
            self.fd(MOVE_DISTANCE)

    def go_right(self):
        if self.xcor() < 270:
            if self.heading() != 0:
                self.seth(0)
            self.fd(MOVE_DISTANCE)

    def start_position(self):
        self.goto(STARTING_POSITION)
        self.seth(90)