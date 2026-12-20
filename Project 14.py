"""
Project 14 - Random Circles

A square area with two buttons under it.
Click Make Circle to draw a circle with a random size, color,
and location inside the square.
Click a circle to erase just that circle.
Click Erase All to erase all the circles.

Each circle fits all the way inside the square: the bigger the circle,
the farther its middle has to stay from the walls.

Each circle is its own turtle with a circle shape, kept in a list.
That way one circle can be erased by hiding its turtle.
"""

from turtle import *
from random import randint

# The square area (try changing these!)
SQUARE_LEFT = -130
SQUARE_RIGHT = 130
SQUARE_BOTTOM = -80
SQUARE_TOP = 180

# The smallest and biggest circle size (the radius, in pixels)
SMALLEST = 10
BIGGEST = 50

# The buttons: where their tops and bottoms are,
# and how wide they are
BUTTON_TOP = -110
BUTTON_BOTTOM = -150
BUTTON_WIDTH = 130

# The left edge of each button
CIRCLE_LEFT = -140
ERASE_LEFT = 10

# Set up the screen.
# The screen goes from -200 to 200 left to right,
# and -200 to 200 bottom to top.
screen = Screen()
screen.setup(width=400, height=400)
screen.screensize(canvwidth=360, canvheight=360)
screen.bgcolor('lightgray')
screen.title('Random Circles')

# Use colors made of red, green, and blue numbers from 0 to 255
screen.colormode(255)

# Set up the turtle that draws the square and the buttons
painter = Turtle()
painter.hideturtle()
painter.penup()
painter.speed(0)

# A list of the circle turtles on the screen, oldest first
circles = []


def draw_rectangle(left_, bottom, right_, top, fill_color):
    """Draw a filled rectangle with a black outline."""
    painter.goto(left_, bottom)
    painter.color('black', fill_color)
    painter.pensize(3)
    painter.pendown()
    painter.begin_fill()
    painter.goto(right_, bottom)
    painter.goto(right_, top)
    painter.goto(left_, top)
    painter.goto(left_, bottom)
    painter.end_fill()
    painter.penup()


def draw_button(left_, label, fill_color):
    """Draw a button with a label in the middle."""
    right_ = left_ + BUTTON_WIDTH
    draw_rectangle(left_, BUTTON_BOTTOM, right_, BUTTON_TOP, fill_color)

    # Write the label in the middle of the button
    middle_x = left_ + BUTTON_WIDTH / 2
    painter.goto(middle_x, BUTTON_BOTTOM + 11)
    painter.write(label, align='center', font=('Arial', 14, 'bold'))


def draw_circle():
    """Draw one circle with a random size, color, and location."""
    radius = randint(SMALLEST, BIGGEST)

    # Keep the middle of the circle at least one radius away from
    # each wall, so the whole circle fits inside the square.
    # Add 2 more so the circle doesn't cover the wall's black line.
    x = randint(SQUARE_LEFT + radius + 2, SQUARE_RIGHT - radius - 2)
    y = randint(SQUARE_BOTTOM + radius + 2, SQUARE_TOP - radius - 2)

    # A random color: random amounts of red, green, and blue
    red = randint(0, 255)
    green = randint(0, 255)
    blue = randint(0, 255)

    # Make a new turtle for this circle. It starts hidden, so it
    # doesn't show up in the middle before it moves to its spot.
    circle_ = Turtle(shape='circle', visible=False)
    circle_.penup()
    circle_.color((red, green, blue))

    # The circle shape is 20 wide (a radius of 10),
    # so stretch it by radius / 10
    circle_.shapesize(radius / 10)

    circle_.goto(x, y)
    circle_.showturtle()

    # Add it to the end of the list
    circles.append(circle_)


def erase_one_circle(x, y):
    """Erase the circle that was clicked on, if there is one.

    x and y are where the mouse was clicked.
    """
    # Look at the newest circle first, because new circles are
    # drawn on top of old ones
    for circle_ in reversed(circles):

        # The click is inside the circle if it's closer to the
        # circle's middle than the radius. shapesize() gives back
        # 3 numbers; the first one is the stretch (radius / 10).
        radius = circle_.shapesize()[0] * 10
        if circle_.distance(x, y) < radius:
            circle_.hideturtle()
            circles.remove(circle_)
            return  # stop, so only one circle gets erased


def erase_circles():
    """Erase every circle, but keep the square and buttons."""
    for circle_ in circles:
        circle_.hideturtle()

    # Empty the list
    circles.clear()


def screen_clicked(x, y):
    """Run whenever someone clicks on the screen.

    x and y are where they clicked.
    """
    # Was the click between the top and bottom of the buttons?
    if BUTTON_BOTTOM < y < BUTTON_TOP:

        # Was it inside the Make Circle button?
        if CIRCLE_LEFT < x < CIRCLE_LEFT + BUTTON_WIDTH:
            draw_circle()

        # Was it inside the Erase All button?
        if ERASE_LEFT < x < ERASE_LEFT + BUTTON_WIDTH:
            erase_circles()

    # Was the click inside the square?
    if SQUARE_LEFT < x < SQUARE_RIGHT and SQUARE_BOTTOM < y < SQUARE_TOP:
        erase_one_circle(x, y)


# Draw the white square area
draw_rectangle(SQUARE_LEFT, SQUARE_BOTTOM, SQUARE_RIGHT, SQUARE_TOP,
               'white')

# Draw the two buttons
draw_button(CIRCLE_LEFT, 'Make Circle', 'lightgreen')
draw_button(ERASE_LEFT, 'Erase All', 'salmon')

# Write the directions at the bottom of the screen, under the buttons
painter.goto(0, BUTTON_BOTTOM - 35)
painter.write('Click Circle to Erase It', align='center',
              font=('Arial', 14, 'bold'))

# Wait for clicks
screen.onclick(screen_clicked)

done()
