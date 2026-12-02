"""
Project 12
"""

from turtle import *
import math

screen = Screen()
screen.setup(1500, 400)
# move (0, 0) to where (-600, -150) used to be: near the bottom-left corner
# left, bottom, right, top
screen.setworldcoordinates(-140, -40, 1340, 340)
screen.tracer(0)  # turn off updates

# draw a large circle
large_circle = Turtle('circle')
large_circle.shapesize(10)
large_circle.color('orange')
large_circle.fillcolor('')  # no fill, so you can see through it
large_circle.penup()
large_circle.goto(0, 100)  # where the middle of the circle was

# a small circle at the bottom of the large circle
small_circle = Turtle('circle')
small_circle.penup()
small_circle.goto(0, 0)  # the bottom of the large circle (100 below its middle)
small_circle.pendown()  # draw its path as it rolls

# A hidden helper turtle that works out where the small circle goes next.
# It jumps to the middle of the large circle and goes out to the edge,
# so the small circle doesn't draw lines to the middle and back.
spoke = Turtle()
spoke.hideturtle()
spoke.penup()
spoke.setheading(270)  # point down, from the middle of the large circle to the small circle

# how far the large circle moves each time
STEP = 5
# how many degrees the large circle turns when it rolls one STEP
# (rolling all the way around, 360 degrees, moves it one circumference: 2 x pi x 100)
TURN = STEP / (2 * math.pi * 100) * 360

# x-axis: draw a line from the left edge (-140) to the right edge (1340)
x_axis = Turtle()
x_axis.penup()
x_axis.goto(-140, 0)
x_axis.pendown()
x_axis.goto(1320, 0)

# y-axis: draw a line from the bottom edge (-40) to the top edge (340)
y_axis = Turtle()
y_axis.left(90)  # point up, the way the line goes
y_axis.penup()
y_axis.goto(0, -40)
y_axis.pendown()
y_axis.goto(0, 320)

screen.update()


def move_circle():
    """Roll the circle a little to the right, until it reaches the right edge."""
    if large_circle.xcor() < 1240:  # right edge (1340) minus the radius (100)
        large_circle.forward(STEP)

        # Find the next spot on the edge of the large circle:
        # jump to the middle of the large circle, turn clockwise
        # (rolling right turns clockwise), then go out 100 to the edge.
        spoke.goto(large_circle.position())
        spoke.right(TURN)
        spoke.forward(100)

        # The small circle moves there, drawing its path
        small_circle.goto(spoke.position())

        screen.update()
        # Call move_circle again in 20 milliseconds
        screen.ontimer(move_circle, 20)


move_circle()

screen.mainloop()
