from turtle import Turtle

FONT = ("Courier", 12, "bold")

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.ht()
        self.penup()
        self.teleport(-250,280)
        self.level = 0
        self.level_up()

    def level_up(self):
        self.level += 1
        self.clear()
        self.write(f'Level: {self.level}', align = 'center', font = FONT)

    def game_over(self):
        self.teleport(0, 0)
        self.write(f'GAME OVER', align='center', font=FONT)
