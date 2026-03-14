import turtle
import turtle

sc = turtle.Screen()
sc.bgcolor("black")
sc.colormode(255)

t = turtle.Turtle()
t.speed(0)      
t.width(1)

for i in range(400):
    r = (i * 2) % 255
    g = (i * 3) % 255
    b = (i * 5) % 255
    t.pencolor(r, g, b)

    t.forward(i * 0.5)
    t.right(860) 
t.hideturtle()
turtle.done()