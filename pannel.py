from turtle import Turtle

class Panel(Turtle):
    def __init__(self):
        super().__init__(shape = 'square')
        self.color('gray70', 'gray70')
        self.ht()
        self.speed(0)

        #Draw highway
        self.teleport(350,240)
        self.begin_fill()
        self.goto(350, -240)
        self.goto(-350, -240)
        self.goto(-350, 240)
        self.goto(350, 240)
        self.end_fill()

        #Draw cordon_lines
        self.pencolor('DarkGoldenRod1')
        self.pensize(4)
        self.teleport(350, 241)
        self.goto(-350,241)
        self.teleport(350, -241)
        self.goto(-350, -241)

        #Draw lines
        self.teleport(-350, -240)
        self.pencolor('gray80')
        self.pensize(0.5)
        self.seth(0)
        for _ in range(15):
            self.teleport(-350, self.ycor() + 30)
            for __ in range(35):
                self.fd(10)
                self.penup()
                self.fd(10)
                self.pendown()

        #Draw Water
        self.color('PowderBlue', 'PowderBlue')
        self.pensize(1)
        self.teleport(350, 280)
        self.begin_fill()
        self.goto(350, 320)
        self.goto(-350, 320)
        self.goto(-350, 280)
        self.goto(350, 280)
        self.end_fill()

        self.pensize(5)
        self.pencolor('AliceBlue')
        self.pendown()
        self.teleport(350, 277)
        self.goto(-350, 277)
        self.teleport(-190, 289)
        self.goto(-150, 289)
        self.teleport(-110, 295)
        self.goto(-60, 295)
        self.teleport(130, 285)
        self.goto(180, 285)
        self.teleport(220, 292)
        self.goto(290, 292)





        # #Coin
        # self.penup()
        # self.color('yellow')
        # self.shape('circle')
        # self.teleport(0, 285)
        # self.shapesize(1.1, 1.1, 1)
        # self.stamp()
        # self.teleport(2, 266)
        # self.color('gold2')
        # self.write('✪', align = 'center', font = ('Arial', 28, 'normal'))
        # self.teleport(0, 285)




