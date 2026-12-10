import turtle

screen = turtle.Screen()
screen.bgcolor("black")
screen.setup(1000, 1000)

tur = turtle.Turtle()
tur.speed(3)
tur.color("white")
tur.width(3)

for i in range(100):
    tur.forward(100)
    tur.right(144)

screen.exitonclick()