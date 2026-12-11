from turtle import Turtle
import random

COLORS = ["red", "orange", "blue", "yellow", "green", "purple"]
ROADS = [-225, -195, -165, -135, -105, -75, -45, -15, 15, 45, 75, 105, 135, 165, 195, 225]

class CarManager(Turtle):
    def __init__(self):
        super().__init__()
        self.ht()
        self.right_roads = [-225, -195, -165, -135, -105, -75, -45, -15, 15, 45, 75, 105, 135, 165, 195, 225]
        self.left_roads = []
        self.cars = []
        self.cars_on_display = []
        self.move_distance = 1
        self.move_increment = 1
        self.split_roads()
        for i in range(37):
            car = Turtle(shape='square')
            car.shapesize(1, 2, 1)
            car.penup()
            car.setx(450)
            car.color(random.choice(COLORS))
            self.cars.append(car)

    def split_roads(self):
        """Split roads in left and right"""
        for i in range(8):
            l_road = random.choice(self.right_roads)
            self.left_roads.append(l_road)
            self.right_roads.remove(l_road)

    def move_cars(self):
        for car in self.cars_on_display:
            if -341 < car.xcor() < 341:
                if car.ycor() in self.left_roads:
                    car.fd(self.move_distance + self.move_increment)
                else:
                    car.bk(self.move_distance + self.move_increment)
            else:
                self.cars.append(car)
                self.cars_on_display.remove(car)

    def start_car(self):
        road = random.choice(ROADS)

        if len(self.cars) > 0:
            self.cars[0].sety(road)
            self.color(random.choice(COLORS))

            if road in self.left_roads:
                self.cars[0].teleport(-330, road)

            else:
                self.cars[0].teleport(330, road)

            on_same_road = False

            for car_on_display in self.cars_on_display:
                if car_on_display.ycor() == self.cars[0].ycor() and car_on_display.distance(self.cars[0]) < 250:
                    self.cars[0].sety(random.choice(ROADS))
                    on_same_road = True

            if not on_same_road:
                self.cars_on_display.append(self.cars[0])
                self.cars.pop(0)

    def level_up(self):
        self.move_increment += 1

    def crash(self, player: object):
        for cars_on_display in self.cars_on_display:
            if cars_on_display.distance(player) < 25 and player.ycor() == cars_on_display.ycor():
                return True
        return False