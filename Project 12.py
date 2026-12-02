"""
Project 12
Draw a cycloid by showing the path a dot on a circle
makes as the circle rolls on the ground
"""

from turtle import *
import math

# the radius of the large circle
LARGE_RADIUS = 100

# how far the large circle moves each time
STEP = 5

# how many degrees the large circle turns when it rolls one STEP
# (rolling all the way around, 360 degrees,
# moves it one circumference: 2 x pi x LARGE_RADIUS)
TURN = STEP / (2 * math.pi * LARGE_RADIUS) * 360

screen = Screen()
screen.setup(1500, 400)
screen.title('Cycloid')
# move (0, 0) to where (-600, -150) used to be: near the bottom-left corner
# left, bottom, right, top
screen.setworldcoordinates(-140, -40, 1340, 340)
screen.tracer(0)  # turn off updates

# draw a large circle
large_circle = Turtle('circle')
# the circle shape is 20 across, so this makes it 2 x LARGE_RADIUS
large_circle.shapesize(LARGE_RADIUS / 10)
large_circle.color('orange')
large_circle.fillcolor('')  # no fill, so you can see through it
large_circle.penup()
# start with the bottom of the circle at the origin
large_circle.goto(0, LARGE_RADIUS)

# a small circle at the bottom of the large circle,
# starting at the origin
small_circle = Turtle('circle')
small_circle.pensize(2)
small_circle.pencolor('red')

# A hidden helper turtle that works out where the small circle goes next.
# It jumps to the middle of the large circle, then goes out to the edge.
spoke = Turtle()
spoke.hideturtle()
spoke.penup()
# point down, from the middle of the large circle to the small circle
spoke.setheading(270)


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
    """
    Move the large circle a step to the right,
    until it reaches the right edge.
    """

    # right edge minus the radius
    if large_circle.xcor() < 1340 - LARGE_RADIUS:
        large_circle.forward(STEP)

        # Find the next spot on the edge of the large circle
        # for the small circle.
        # Jump to the middle of the large circle, turn clockwise
        # (rolling right turns clockwise),
        # then go out LARGE_RADIUS to the edge.
        large_circle_center = large_circle.xcor(), large_circle.ycor()
        spoke.goto(large_circle_center)
        spoke.right(TURN)
        spoke.forward(LARGE_RADIUS)

        # The small circle moves there, drawing its path
        spoke_center = spoke.xcor(), spoke.ycor()
        small_circle.goto(spoke_center)

        screen.update()

        # Call move_circle again in 20 milliseconds
        screen.ontimer(move_circle, 20)


move_circle()

screen.mainloop()
