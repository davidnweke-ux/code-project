import turtle
import math
import time
import random

# Set up the screen
screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Animated Heart ❤️")

t = turtle.Turtle()
t.speed(0)
t.width(2)
t.hideturtle()  # Hide the turtle for cleaner look

def draw_heart(color, scale=10):
    t.color(color)
    t.begin_fill()
    for i in range(200):
        x = 16 * math.sin(math.radians(i)) ** 3
        y = 13 * math.cos(math.radians(i)) - 5 * math.cos(math.radians(2 * i)) - 2 * math.cos(math.radians(3 * i)) - math.cos(math.radians(4 * i))
        t.goto(x * scale, y * scale)
    t.end_fill()

# Draw multiple hearts with different colors
colors = ["red", "pink", "hotpink", "crimson"]
for i, color in enumerate(colors):
    t.penup()
    t.goto(0, -50 + i * 20)  # Offset each heart slightly
    t.pendown()
    draw_heart(color, scale=8 - i)  # Smaller hearts for layering effect

# Add the text
t.penup()
t.goto(0, -250)
t.color("white")
t.write("LOVE YOU FOREVER", align="center", font=("Arial", 24, "bold"))

# Add some sparkle effect
t.speed(10)
for _ in range(20):
    t.penup()
    x = random.randint(-200, 200)
    y = random.randint(-200, 200)
    t.goto(x, y)
    t.color("yellow")
    t.dot(3)
    time.sleep(0.1)

turtle.done()
