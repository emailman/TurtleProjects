"""
Project 15 - Gravity Funnel

Looking straight down into a funnel with a hole in the middle.
Click Drop Ball to roll a ball down the chute. The chute is flat, so the
ball rolls at the same speed until it reaches the top of the circle.
Then it spirals down toward the hole, going faster and faster,
until it falls in and disappears.

Two things make the ball spiral:
Gravity pulls the ball toward the hole. The funnel gets steeper near the
hole, so the pull gets stronger there.
Friction slows the ball a tiny bit, so it can't stay in the same
circle. It slides closer to the hole, where gravity speeds it up again!

Try changing START_SPEED, GRAVITY, and FRICTION to see what happens!
"""

from turtle import *

# milliseconds between steps of the animation
DELAY = 20
# 1000 milliseconds in a second, so 50 steps
STEPS_PER_SECOND = 1000 / DELAY

# Ball settings (try changing these!)
START_SPEED = 200  # how fast the ball rolls in the chute, in pixels/sec
GRAVITY = 267      # the pull at the edge of the funnel, in pixels/sec²
FRICTION = 0.06    # the part of its speed the ball loses each second

# The animation moves the ball in steps, not seconds,
# so change these to "per step".
# GRAVITY changes the speed every second, so divide by 50 twice.
START_SPEED_PER_STEP = START_SPEED / STEPS_PER_SECOND
GRAVITY_PER_STEP = GRAVITY / STEPS_PER_SECOND / STEPS_PER_SECOND
FRICTION_PER_STEP = FRICTION / STEPS_PER_SECOND

# The funnel: where its middle is, and how big it is, in pixels
MIDDLE_X = 0
MIDDLE_Y = 40
FUNNEL_RADIUS = 140
HOLE_RADIUS = 20
BALL_RADIUS = 6

# The chute: it goes from off the left side of the screen to the top
# center of the funnel. The ball rolls along the middle of it.
CHUTE_LEFT = -208
CHUTE_RIGHT = MIDDLE_X
CHUTE_TOP = MIDDLE_Y + FUNNEL_RADIUS  # touches the top of the funnel
CHUTE_BOTTOM = CHUTE_TOP - 18
CHUTE_Y = CHUTE_TOP - 9               # halfway between the walls

# The button: where its edges are
BUTTON_LEFT = -65
BUTTON_RIGHT = 65
BUTTON_BOTTOM = -165
BUTTON_TOP = -125

# How far the ball moves each step.
# velocity_x: plus is right, minus is left.
# velocity_y: plus is up, minus is down.
velocity_x = 0
velocity_y = 0

# True while a ball is rolling, in the chute or in the funnel
rolling = False

# True only while the ball is in the chute
in_chute = False

# Set up the screen.
# The screen goes from -200 to 200 left to right,
# and -200 to 200 bottom to top.
screen = Screen()
screen.setup(width=400, height=400)
screen.screensize(canvwidth=360, canvheight=360)
screen.bgcolor('lightblue')
screen.title('Gravity Funnel')
screen.tracer(0)  # only draw when we say so, so the ball rolls smoothly

# Set up the turtle that draws the funnel and the button
painter = Turtle()
painter.hideturtle()
painter.penup()

# Set up the ball. It stays hidden until the button is clicked.
ball = Turtle(shape='circle', visible=False)
ball.penup()
ball.color('black', 'red')

# The circle shape is 20 wide (a radius of 10),
# so stretch it by BALL_RADIUS / 10
ball.shapesize(BALL_RADIUS / 10)


def draw_funnel():
    """Draw the silver funnel with a black hole in the middle."""
    painter.goto(MIDDLE_X, MIDDLE_Y)

    # dot() needs how wide the dot is, which is 2 times the radius.
    # A slightly bigger black dot behind the silver one makes an outline.
    painter.dot(FUNNEL_RADIUS * 2 + 4, 'black')
    painter.dot(FUNNEL_RADIUS * 2, 'silver')
    painter.dot(HOLE_RADIUS * 2, 'black')


def draw_chute():
    """Draw the chute: a tan strip with a wall above and below it.

    The right end has no wall, so the ball can roll out.
    """
    # The tan strip. The pen is up, so it has no outline.
    painter.color('black', 'tan')
    painter.goto(CHUTE_LEFT, CHUTE_BOTTOM)
    painter.begin_fill()
    painter.goto(CHUTE_RIGHT, CHUTE_BOTTOM)
    painter.goto(CHUTE_RIGHT, CHUTE_TOP)
    painter.goto(CHUTE_LEFT, CHUTE_TOP)
    painter.goto(CHUTE_LEFT, CHUTE_BOTTOM)
    painter.end_fill()

    # The bottom wall
    painter.pensize(3)
    painter.pendown()
    painter.goto(CHUTE_RIGHT, CHUTE_BOTTOM)
    painter.penup()

    # The top wall
    painter.goto(CHUTE_LEFT, CHUTE_TOP)
    painter.pendown()
    painter.goto(CHUTE_RIGHT, CHUTE_TOP)
    painter.penup()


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


def draw_button(label, fill_color):
    """Draw the button with a label in the middle."""
    draw_rectangle(BUTTON_LEFT, BUTTON_BOTTOM, BUTTON_RIGHT, BUTTON_TOP,
                   fill_color)

    # Write the label in the middle of the button
    middle_x = (BUTTON_LEFT + BUTTON_RIGHT) / 2
    painter.goto(middle_x, BUTTON_BOTTOM + 9)
    painter.write(label, align='center', font=('Arial', 14, 'bold'))


def drop_ball():
    """Put the ball at the left end of the chute and start it rolling."""
    global velocity_x, velocity_y, rolling, in_chute
    ball.goto(CHUTE_LEFT, CHUTE_Y)

    # Start out moving straight right
    velocity_x = START_SPEED_PER_STEP
    velocity_y = 0

    ball.showturtle()
    rolling = True
    in_chute = True


def roll_in_chute():
    """Move the ball one step along the chute.

    Nothing changes velocity_x here, so the ball's speed stays the same.
    """
    global in_chute
    x = ball.xcor() + velocity_x

    # At the end of the chute, the ball is at the top center of the
    # funnel, and gravity takes over
    if x >= CHUTE_RIGHT:
        x = CHUTE_RIGHT
        in_chute = False

    ball.setx(x)


def roll_in_funnel():
    """Move the ball one step along its spiral."""
    global velocity_x, velocity_y, rolling

    # How far is the ball from the middle of the hole?
    from_middle = ball.distance(MIDDLE_X, MIDDLE_Y)

    # Gravity pulls harder when the ball is closer to the hole.
    # Half as far away means 4 times the pull!
    pull = GRAVITY_PER_STEP * (FUNNEL_RADIUS / from_middle) ** 2

    # Split the pull into a left-right part and an up-down part,
    # so that together they point at the hole
    pull_x = pull * (MIDDLE_X - ball.xcor()) / from_middle
    pull_y = pull * (MIDDLE_Y - ball.ycor()) / from_middle

    # Gravity changes the ball's velocity
    velocity_x = velocity_x + pull_x
    velocity_y = velocity_y + pull_y

    # Friction takes away a tiny part of the velocity
    velocity_x = velocity_x - velocity_x * FRICTION_PER_STEP
    velocity_y = velocity_y - velocity_y * FRICTION_PER_STEP

    # Move the ball
    ball.goto(ball.xcor() + velocity_x, ball.ycor() + velocity_y)

    # Did the ball fall in the hole?
    from_middle = ball.distance(MIDDLE_X, MIDDLE_Y)
    if from_middle < HOLE_RADIUS:
        ball.hideturtle()
        rolling = False

    # Did the ball fly out of the funnel?
    # (This can happen if START_SPEED is too fast.)
    if from_middle > FUNNEL_RADIUS + BALL_RADIUS:
        ball.hideturtle()
        rolling = False


def animate():
    """Move the ball if it's rolling.
    This runs over and over, every 20 milliseconds."""
    if rolling:
        if in_chute:
            roll_in_chute()
        else:
            roll_in_funnel()

    screen.update()

    # run animate() again in 20 milliseconds
    screen.ontimer(animate, DELAY)


def screen_clicked(x, y):
    """Run whenever someone clicks on the screen.

    x and y are where they clicked.
    """
    # Was the click inside the button?
    if BUTTON_LEFT < x < BUTTON_RIGHT and BUTTON_BOTTOM < y < BUTTON_TOP:

        # Only one ball at a time
        if not rolling:
            drop_ball()


draw_funnel()
draw_chute()
draw_button('Drop Ball', 'lightgreen')

# Wait for clicks
screen.onclick(screen_clicked)

animate()
done()
