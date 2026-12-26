"""
Project 15 - Gravity Funnel

Looking straight down into a funnel with a hole in the middle.
Ten balls wait in a tray at the bottom. Click Drop Ball to move the ball
at the left end of the tray. It goes up the riser and along the chute,
and the other balls move over to fill its spot.

The ball moves at the same speed until it reaches the top of the circle.
Then it spirals down toward the hole, going faster and faster, until it
falls in. One second later, it magically appears at the right end of the
tray!

The ball draws its path in the funnel, in its own color. The path is
erased when the ball falls in the hole. Click the Track button to turn the
path on or off.

Two things make the ball spiral:
Gravity pulls the ball toward the hole. The funnel gets steeper near the
hole, so the pull gets stronger there.
Friction slows the ball a tiny bit, so it can't stay in the same
circle. It slides closer to the hole, where gravity speeds it up again!

Try changing START_SPEED, GRAVITY, and FRICTION to see what happens!
"""

from turtle import *
from random import shuffle

# milliseconds between steps of the animation
DELAY = 20
# 1000 milliseconds in a second, so 50 steps
STEPS_PER_SECOND = 1000 / DELAY

# milliseconds before a ball that fell in the hole is back in the tray
RETURN_DELAY = 1000

# Ball settings (try changing these!)
START_SPEED = 200  # speed in the riser and the chute, in pixels/sec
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

# The tray: where its edges are, and how far apart the balls are.
# It has 10 spots that are 18 wide, so it's 180 wide.
BALL_SPACING = 18
TRAY_LEFT = -192
TRAY_RIGHT = -12
TRAY_BOTTOM = -182
TRAY_TOP = -160
TRAY_Y = -171  # halfway between the bottom and the top

# The riser: it goes straight up from the first spot in the tray
# to the chute. The ball goes up the middle of it.
RISER_LEFT = TRAY_LEFT
RISER_RIGHT = TRAY_LEFT + BALL_SPACING

# The chute: it goes from the top of the riser to the top center
# of the funnel. The ball rolls along the middle of it.
CHUTE_RIGHT = MIDDLE_X
CHUTE_TOP = MIDDLE_Y + FUNNEL_RADIUS  # touches the top of the funnel
CHUTE_BOTTOM = CHUTE_TOP - 18
CHUTE_Y = CHUTE_TOP - 9               # halfway between the walls

# The buttons: where their edges are.
# They're side by side, so they have the same bottom and top.
# Each one is 130 wide, and they're both 6 away from the middle of the screen.
BUTTON_BOTTOM = -148
BUTTON_TOP = -112
DROP_LEFT = -136
DROP_RIGHT = -6
TRACK_LEFT = 6
TRACK_RIGHT = 136

# The colors of the balls. They get mixed up when the program starts.
BALL_COLORS = ['red', 'orange', 'yellow', 'limegreen', 'blue',
               'purple', 'hotpink', 'white', 'saddlebrown', 'cyan']

# How far the ball moves each step.
# velocity_x: plus is right, minus is left.
# velocity_y: plus is up, minus is down.
velocity_x = 0
velocity_y = 0

# Where the ball is now: 'tray', 'riser', 'chute', 'funnel', or 'hole'.
# ": str" tells PyCharm this can be any string, not just 'tray'.
ball_place: str = 'tray'

# Does the ball draw its path? The Track button changes this.
track_on = True

# Set up the screen.
# The screen goes from -200 to 200 left to right,
# and -200 to 200 bottom to top.
screen = Screen()
screen.setup(width=400, height=400)
screen.screensize(canvwidth=360, canvheight=360)
screen.bgcolor('lightblue')
screen.title('Gravity Funnel')
screen.tracer(0)  # only draw when we say so, so the ball rolls smoothly

# Set up the turtle that draws everything except the balls
painter = Turtle()
painter.hideturtle()
painter.penup()

# Set up the turtle that draws the ball's path. It follows the ball.
# It's a separate turtle so the balls can keep their black outlines.
track_pen = Turtle()
track_pen.hideturtle()
track_pen.penup()
track_pen.pensize(2)

# Mix up the colors, so they're in a different order every time
shuffle(BALL_COLORS)

# Make the balls, and keep them in a list. The first ball in the list is
# at the left end of the tray, and the last one is at the right end.
balls = []
for ball_color in BALL_COLORS:
    new_ball = Turtle(shape='circle', visible=False)
    new_ball.penup()
    new_ball.color('black', ball_color)

    # The circle shape is 20 wide (a radius of 10),
    # so stretch it by BALL_RADIUS / 10
    new_ball.shapesize(BALL_RADIUS / 10)

    balls.append(new_ball)

# The ball that rolls. drop_ball() changes this to the next ball.
ball = balls[0]


def draw_funnel():
    """Draw the silver funnel with a black hole in the middle."""
    painter.goto(MIDDLE_X, MIDDLE_Y)

    # dot() needs how wide the dot is, which is 2 times the radius.
    # A slightly bigger black dot behind the silver one makes an outline.
    painter.dot(FUNNEL_RADIUS * 2 + 4, 'black')
    painter.dot(FUNNEL_RADIUS * 2, 'silver')
    painter.dot(HOLE_RADIUS * 2, 'black')


def draw_strip(left_, bottom, right_, top):
    """Draw a filled tan rectangle with no outline."""
    # The pen is up, so there is no outline
    painter.color('black', 'tan')
    painter.goto(left_, bottom)
    painter.begin_fill()
    painter.goto(right_, bottom)
    painter.goto(right_, top)
    painter.goto(left_, top)
    painter.goto(left_, bottom)
    painter.end_fill()


def draw_riser_and_chute():
    """Draw the riser and the chute: tan strips with black walls.

    The ends have no walls, so the ball can roll in and out.
    """
    # The riser starts 3 below the top of the tray,
    # to make an opening in the tray's top wall
    draw_strip(RISER_LEFT, TRAY_TOP - 3, RISER_RIGHT, CHUTE_TOP)
    draw_strip(RISER_LEFT, CHUTE_BOTTOM, CHUTE_RIGHT, CHUTE_TOP)
    painter.pensize(3)

    # The outside wall: up the left side, then right along the top
    painter.goto(RISER_LEFT, TRAY_TOP - 3)
    painter.pendown()
    painter.goto(RISER_LEFT, CHUTE_TOP)
    painter.goto(CHUTE_RIGHT, CHUTE_TOP)
    painter.penup()

    # The inside wall: up the right side, then right along the bottom
    painter.goto(RISER_RIGHT, TRAY_TOP)
    painter.pendown()
    painter.goto(RISER_RIGHT, CHUTE_BOTTOM)
    painter.goto(CHUTE_RIGHT, CHUTE_BOTTOM)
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


def draw_button(left_, right_, label, fill_color):
    """Draw a button with a label in the middle."""
    draw_rectangle(left_, BUTTON_BOTTOM, right_, BUTTON_TOP, fill_color)

    # Write the label in the middle of the button
    middle_x = (left_ + right_) / 2
    painter.goto(middle_x, BUTTON_BOTTOM + 7)
    painter.write(label, align='center', font=('Arial', 14, 'bold'))


def draw_track_button():
    """Draw the Track button: green for on, or pink for off."""
    if track_on:
        draw_button(TRACK_LEFT, TRACK_RIGHT, 'Track: ON', 'lightgreen')
    else:
        draw_button(TRACK_LEFT, TRACK_RIGHT, 'Track: OFF', 'lightpink')


def start_track():
    """Start drawing a path from where the ball is, in the ball's color."""
    track_pen.penup()
    track_pen.goto(ball.xcor(), ball.ycor())
    track_pen.pencolor(ball.fillcolor())
    track_pen.pendown()


def switch_track():
    """Turn the path off if it's on, or on if it's off."""
    global track_on
    track_on = not track_on
    draw_track_button()

    # If a ball is in the funnel, change its path right now
    if ball_place == 'funnel':
        if track_on:
            start_track()
        else:
            track_pen.clear()


def line_up_balls():
    """Put every ball in the list in its spot in the tray."""
    # The middle of the first spot is half a spot from the tray's edge
    x = TRAY_LEFT + BALL_SPACING / 2

    for tray_ball in balls:
        tray_ball.goto(x, TRAY_Y)
        tray_ball.showturtle()

        # The next ball goes one spot to the right
        x = x + BALL_SPACING


def drop_ball():
    """Take the first ball out of the tray and start it up the riser."""
    global ball, ball_place, velocity_x, velocity_y

    # pop(0) takes the first ball out of the list
    ball = balls.pop(0)

    # Start out moving straight up
    velocity_x = 0
    velocity_y = START_SPEED_PER_STEP
    ball_place = 'riser'


def return_ball():
    """Put the ball back in the tray, at the right end."""
    global ball_place
    ball_place = 'tray'

    # append() adds the ball to the end of the list
    balls.append(ball)
    line_up_balls()


def finish_roll():
    """Hide the ball and erase its path.
    Then put the ball back in the tray 1 second later."""
    global ball_place
    ball_place = 'hole'
    ball.hideturtle()

    # Erase the ball's path
    track_pen.clear()

    # run return_ball() after the delay
    screen.ontimer(return_ball, RETURN_DELAY)


def move_up_riser():
    """Move the ball one step up the riser."""
    global ball_place, velocity_x, velocity_y
    y = ball.ycor() + velocity_y

    # When the ball is one spot above the tray, it's out of the way,
    # so the other 9 balls each move one spot to the left
    if ball.ycor() < TRAY_Y + BALL_SPACING <= y:
        line_up_balls()

    # At the top of the riser, turn right into the chute.
    # The ball keeps the same speed.
    if y >= CHUTE_Y:
        y = CHUTE_Y
        velocity_x = START_SPEED_PER_STEP
        velocity_y = 0
        ball_place = 'chute'

    ball.sety(y)


def roll_in_chute():
    """Move the ball one step along the chute.

    Nothing changes velocity_x here, so the ball's speed stays the same.
    """
    global ball_place
    x = ball.xcor() + velocity_x

    # At the end of the chute, the ball is at the top center of the
    # funnel, and gravity takes over
    if x >= CHUTE_RIGHT:
        x = CHUTE_RIGHT
        ball_place = 'funnel'

    ball.setx(x)

    # Start drawing the ball's path when it gets to the funnel
    if ball_place == 'funnel' and track_on:
        start_track()


def roll_in_funnel():
    """Move the ball one step along its spiral."""
    global velocity_x, velocity_y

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

    # Draw the next piece of the ball's path
    if track_on:
        track_pen.goto(ball.xcor(), ball.ycor())

    # Did the ball fall in the hole?
    from_middle = ball.distance(MIDDLE_X, MIDDLE_Y)
    if from_middle < HOLE_RADIUS:
        finish_roll()

    # Did the ball fly out of the funnel?
    # (This can happen if START_SPEED is too fast.)
    if from_middle > FUNNEL_RADIUS + BALL_RADIUS:
        finish_roll()


def animate():
    """Move the ball one step, wherever it is.
    This runs over and over, every 20 milliseconds."""
    if ball_place == 'riser':
        move_up_riser()
    elif ball_place == 'chute':
        roll_in_chute()
    elif ball_place == 'funnel':
        roll_in_funnel()

    screen.update()

    # run animate() again in 20 milliseconds
    screen.ontimer(animate, DELAY)


def screen_clicked(x, y):
    """Run whenever someone clicks on the screen.

    x and y are where they clicked.
    """
    # Was the click as high as the buttons?
    if BUTTON_BOTTOM < y < BUTTON_TOP:

        # Was it inside the Drop Ball button?
        # Only one ball at a time: wait until the last ball is
        # back in the tray
        if DROP_LEFT < x < DROP_RIGHT and ball_place == 'tray':
            drop_ball()

        # Was it inside the Track button?
        if TRACK_LEFT < x < TRACK_RIGHT:
            switch_track()


draw_funnel()
draw_button(DROP_LEFT, DROP_RIGHT, 'Drop Ball', 'lightgreen')
draw_track_button()
draw_rectangle(TRAY_LEFT, TRAY_BOTTOM, TRAY_RIGHT, TRAY_TOP, 'tan')
draw_riser_and_chute()
line_up_balls()

# Wait for clicks
screen.onclick(screen_clicked)

animate()
done()
