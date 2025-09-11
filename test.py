import turtle
from turtle import *
t = Turtle()
t.shape('turtle')
for i in range(60):
    print(i)
    def square(x):
        t.right(1.25)
        t.forward(x)
        t.left(90)
    square(200)
    t.speed(100)