"""
Project 11 - My House

Draws a house built from turtle shapes.
Click the door to open it, click again to close it.
Click a window to turn on the lights, click again to turn them off.
"""

from turtle import *

BLACK = ('black', 'black')
YELLOW = ('yellow', 'yellow')
RED = ('red', 'red')

screen = Screen()
screen.setup(500, 500)
screen.title("My House")
screen.bgcolor("tan")
screen.tracer(0)  # only redraw the screen when we say so

# main level of the house
first_level = Turtle('square')
first_level.color('brown')
first_level.shapesize(6, 16)

# door
door = Turtle('square')
door.color('red')
door.shapesize(4, 2)
door.penup()
door.setposition(0, -20)

# left window
window_left = Turtle('square')
window_left.color('black')
window_left.shapesize(2, 2)
window_left.penup()
window_left.setposition(-100, 0)

# right window
window_right = window_left.clone()
window_right.setposition(100, 0)

# roof
roof = Turtle('triangle')
roof.color('sienna')
roof.shapesize(16, 8)
roof.penup()
roof.setheading(90)
roof.setposition(0, 108)


def door_open_close(x, y):
    """Open or close the door"""
    if door.color() == RED:
        # door is closed, so open it,
        # checking if the lights are on or off
        if window_left.color() == BLACK:
            door.color('black')
        else:
            door.color('yellow')
    else:
        # door is open, so close it
        door.color('red')
    screen.update()


def lights_on_off(x, y):
    """Turn on or off the lights by changing the window color"""
    if window_left.color() == BLACK:
        # Turn on the lights
        # Change window color
        window_left.color('yellow')
        window_right.color('yellow')
        # Change door color if the door is open
        if door.color() == BLACK:
            door.color('yellow')
    else:
        # Turn off the lights
        window_left.color('black')
        window_right.color('black')
        # Change door color if door is open
        if door.color() == ('yellow', 'yellow'):
            door.color('black')

    screen.update()


# click to open or close the door
door.onclick(door_open_close)

# click either window to turn on the lights
window_left.onclick(lights_on_off)
window_right.onclick(lights_on_off)

# instructions at the bottom of the screen
writer = Turtle()
writer.hideturtle()
writer.penup()

writer.setposition(0, -140)
writer.write("Click the door to open or close it", align='center',
             font=('Arial', 14, 'normal'))

writer.setposition(0, -190)
writer.write("Click either window to turn the lights on or off",
             align='center', font=('Arial', 14, 'normal'))

screen.update()

done()
