import time
from turtle import Screen
from pannel import Panel
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600, height=620)
screen.colormode(255)
screen.tracer(0)
screen.bgcolor('wheat')
screen.listen()
screen.title('Crossy Road')


panel = Panel()
player = Player()
car_manager = CarManager()
scoreboard = Scoreboard()

screen.onkeypress(player.go_up, "Up")
screen.onkeypress(player.go_down, "Down")
screen.onkeypress(player.go_right, "Right")
screen.onkeypress(player.go_left, "Left")

game_is_on = True
while game_is_on:
    time.sleep(0.001)
    screen.update()
    car_manager.start_car()
    car_manager.move_cars()

    # Detects if the player achieve the goal
    if player.ycor() >= 285:
        time.sleep(0.01)
        player.start_position()
        scoreboard.level_up()
        car_manager.level_up()

    #Detects collision with cars
    if car_manager.crash(player):
        game_is_on = False
        scoreboard.game_over()

screen.exitonclick()
