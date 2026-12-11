import turtle # импорт библиотеки черепашки
from random import randint
colors = ["red", "blue", "green", "yellow", "cyan", "magenta"]


screen = turtle.Screen()
screen.bgcolor("black")
screen.setup(1000, 1000)

tur = turtle.Turtle()
tur.speed(10)



for i in range(100):
    tur.penup()
    tur.sety(randint(-400, 400))
    tur.setx(randint(-400, 400))
    tur.color(colors[randint(0, len(colors) - 1)])
    tur.width(randint(1, 10))
    tur.pendown()
    r = randint(0, 100)
    tur.circle(r)

screen.exitonclick()


"""
for i in range(100):
    tur.forward(100)
    tur.right(144)"""