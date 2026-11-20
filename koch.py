import turtle

def koch_curve(t, length, depth):
    if depth == 0:
        t.forward(length)
        return
    length /= 3
    koch_curve(t, length, depth - 1)
    t.left(60)
    koch_curve(t, length, depth - 1)
    t.right(120)
    koch_curve(t, length, depth - 1)
    t.left(60)
    koch_curve(t, length, depth - 1)

a = input("What depth do you want? ")
while True:
    try:
        a = int(a)
        if 0 <= a <= 8:
            break
        a = input("Out of range. Please enter a positive whole number between 0 and 8. ")
    except ValueError:
        a = input("Invalid input. Please enter a whole number. ")

screen = turtle.Screen()
screen.bgcolor("white")
screen.tracer(0)

t = turtle.Turtle()
t.hideturtle()
t.speed(0)
t.color("steelblue")
t.pensize(1)

length = 800
start_x = -length / 2
start_y = (length * (3 ** 0.5)) / 6

t.penup()
t.goto(start_x, start_y)
t.pendown()

for i in range(3):
    koch_curve(t, length, a)
    t.right(120)

screen.update()
screen.exitonclick()