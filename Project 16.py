"""
Project 16 - Bouncing Balls

A box with three buttons under it.
Click Add Ball to add a ball with a random color, in a random place,
moving in a random direction.
Click Clear Balls to take away all the balls and their tracks.
Click the Track button to show or hide the balls' tracks. Each track is
the same color as its ball, and shows the ball's last 10 bounces.

All the balls are the same size and move at the same speed. They bounce
off the walls and off each other.

Each ball is a turtle that always moves forward. To bounce, it just turns
to a new heading, so its speed never changes!

Try changing SPEED, MOST_BALLS, and TRACK_BOUNCES to see what happens!
"""

from turtle import *
from random import randint

# milliseconds between steps of the animation
DELAY = 20
# 1000 milliseconds in a second, so 50 steps
STEPS_PER_SECOND = 1000 / DELAY

# Ball settings (try changing these!)
SPEED = 150      # how fast every ball moves, in pixels/sec
MOST_BALLS = 20  # Add Ball stops working when there are this many

# How many bounces each track shows. Very long tracks take a lot of time
# to draw, and that would slow the balls down.
TRACK_BOUNCES = 10

# The animation moves the balls in steps, not seconds,
# so change SPEED to "per step": 150 / 50 = 3 pixels each step
SPEED_PER_STEP = SPEED / STEPS_PER_SECOND

# The circle shape is 20 wide, so its radius is 10
BALL_RADIUS = 10

# The box: where its walls are
BOX_LEFT = -185
BOX_RIGHT = 185
BOX_BOTTOM = -130
BOX_TOP = 185

# The middle of a ball can't get closer to a wall than its radius.
# Add 2 more so the ball doesn't cover the wall's black line.
LEFT_LIMIT = BOX_LEFT + BALL_RADIUS + 2
RIGHT_LIMIT = BOX_RIGHT - BALL_RADIUS - 2
BOTTOM_LIMIT = BOX_BOTTOM + BALL_RADIUS + 2
TOP_LIMIT = BOX_TOP - BALL_RADIUS - 2

# The buttons: where their bottoms and tops are,
# how wide they are, and the left edge of each one
BUTTON_BOTTOM = -182
BUTTON_TOP = -146
BUTTON_WIDTH = 117
ADD_LEFT = -185
CLEAR_LEFT = -58
TRACK_LEFT = 68

# Do the tracks show? The Track button changes this.
track_on = True

# A list of all the balls in the box
balls = []

# Each ball has a hidden turtle that draws its track, and a list of the
# places where it bounced. These lists are in the same order as balls,
# so balls[0] goes with track_pens[0] and bounces[0].
track_pens = []
bounces = []

# Set up the screen.
# The screen goes from -200 to 200 left to right,
# and -200 to 200 bottom to top.
screen = Screen()
screen.setup(width=400, height=400)
screen.screensize(canvwidth=360, canvheight=360)
screen.bgcolor('lightblue')
screen.title('Bouncing Balls')
screen.tracer(0)  # only draw when we say so, so the balls move smoothly

# Use colors made of red, green, and blue numbers from 0 to 255
screen.colormode(255)

# Set up the turtle that draws the box and the buttons
painter = Turtle()
painter.hideturtle()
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


def draw_button(left_, label, fill_color):
    """Draw a button with a label in the middle."""
    right_ = left_ + BUTTON_WIDTH
    draw_rectangle(left_, BUTTON_BOTTOM, right_, BUTTON_TOP, fill_color)

    # Write the label in the middle of the button
    middle_x = left_ + BUTTON_WIDTH / 2
    painter.goto(middle_x, BUTTON_BOTTOM + 7)
    painter.write(label, align='center', font=('Arial', 14, 'bold'))


def draw_track_button():
    """Draw the Track button: green for on, or pink for off."""
    if track_on:
        draw_button(TRACK_LEFT, 'Track: ON', 'lightgreen')
    else:
        draw_button(TRACK_LEFT, 'Track: OFF', 'lightpink')


def spot_is_empty(x, y):
    """Return True if a new ball at (x, y) won't touch another ball."""
    for ball in balls:
        # Two balls touch when their middles are 2 radiuses apart
        if ball.distance(x, y) < BALL_RADIUS * 2:
            return False
    return True


def add_ball():
    """Add a ball with a random color, place, and direction."""
    # Stop here if the box already has enough balls
    if len(balls) >= MOST_BALLS:
        return

    # Pick a random place. If another ball is there, pick again.
    x = randint(LEFT_LIMIT, RIGHT_LIMIT)
    y = randint(BOTTOM_LIMIT, TOP_LIMIT)
    while not spot_is_empty(x, y):
        x = randint(LEFT_LIMIT, RIGHT_LIMIT)
        y = randint(BOTTOM_LIMIT, TOP_LIMIT)

    # A random color. The numbers stop at 200 instead of 255, so the
    # color is never too light to see on the white box.
    red = randint(0, 200)
    green = randint(0, 200)
    blue = randint(0, 200)

    # Make the ball. It starts hidden, so it doesn't show up in the
    # middle before it moves to its spot.
    ball = Turtle(shape='circle', visible=False)
    ball.penup()
    ball.color((red, green, blue))
    ball.goto(x, y)
    ball.setheading(randint(0, 359))
    ball.showturtle()

    # Make the hidden turtle that draws the ball's track
    track_pen = Turtle(visible=False)
    track_pen.penup()
    track_pen.pencolor((red, green, blue))
    track_pen.pensize(2)

    # Add to the end of all 3 lists, so they stay in the same order.
    # The track starts at the place where the ball starts.
    balls.append(ball)
    track_pens.append(track_pen)
    bounces.append([(x, y)])


def erase_tracks():
    """Erase every ball's track."""
    for track_pen in track_pens:
        track_pen.clear()


def draw_tracks():
    """Draw every ball's track again, so it reaches the ball."""
    erase_tracks()

    for i in range(len(balls)):
        track_pen = track_pens[i]

        # Draw a line from each bounce to the next one
        for place in bounces[i]:
            track_pen.goto(place)
            track_pen.pendown()

        # Then draw a line to where the ball is now
        track_pen.goto(balls[i].xcor(), balls[i].ycor())
        track_pen.penup()


def remember_bounce(ball):
    """Add the place where the ball is now to its list of bounces."""
    i = balls.index(ball)
    bounces[i].append((ball.xcor(), ball.ycor()))

    # If the list is too long, take out the oldest bounce
    if len(bounces[i]) > TRACK_BOUNCES:
        bounces[i].pop(0)


def clear_balls():
    """Take away all the balls and their tracks."""
    for ball in balls:
        ball.hideturtle()
    erase_tracks()

    # Empty the lists
    balls.clear()
    track_pens.clear()
    bounces.clear()


def switch_track():
    """Hide the tracks if they're on, or show them if they're off."""
    global track_on
    track_on = not track_on
    draw_track_button()

    if not track_on:
        erase_tracks()


def bounce_off_walls(ball):
    """Turn the ball around if it reached a wall."""
    # The left and right walls flip the left-right direction
    if ball.xcor() < LEFT_LIMIT:
        ball.setx(LEFT_LIMIT)
        ball.setheading(180 - ball.heading())
        remember_bounce(ball)
    elif ball.xcor() > RIGHT_LIMIT:
        ball.setx(RIGHT_LIMIT)
        ball.setheading(180 - ball.heading())
        remember_bounce(ball)

    # The bottom and top walls flip the up-down direction
    if ball.ycor() < BOTTOM_LIMIT:
        ball.sety(BOTTOM_LIMIT)
        ball.setheading(-ball.heading())
        remember_bounce(ball)
    elif ball.ycor() > TOP_LIMIT:
        ball.sety(TOP_LIMIT)
        ball.setheading(-ball.heading())
        remember_bounce(ball)


def bounce_away(ball, other):
    """Bounce the ball off the other ball, if it's moving toward it."""
    # The direction from this ball to the other ball
    direction = ball.towards(other)

    # How far is the ball's heading from that direction?
    # % 360 keeps the answer between 0 and 360.
    angle = (ball.heading() - direction) % 360

    # Less than 90 degrees to either side means the ball is moving
    # toward the other ball. Bounce as if the other ball were a wall.
    if angle < 90 or angle > 270:
        ball.setheading(direction + 180 - angle)
        remember_bounce(ball)


def bounce_off_balls():
    """Check every pair of balls, and bounce the ones that touch."""
    for i in range(len(balls)):
        # Start at i + 1, so each pair is only checked once
        for j in range(i + 1, len(balls)):
            if balls[i].distance(balls[j]) < BALL_RADIUS * 2:
                bounce_away(balls[i], balls[j])
                bounce_away(balls[j], balls[i])


def animate():
    """Move every ball one step.
    This runs over and over, every 20 milliseconds."""
    for ball in balls:
        ball.forward(SPEED_PER_STEP)
        bounce_off_walls(ball)

    bounce_off_balls()

    if track_on:
        draw_tracks()

    screen.update()

    # run animate() again in 20 milliseconds
    screen.ontimer(animate, DELAY)


def screen_clicked(x, y):
    """Run whenever someone clicks on the screen.

    x and y are where they clicked.
    """
    # Was the click as high as the buttons?
    if BUTTON_BOTTOM < y < BUTTON_TOP:

        # Was it inside the Add Ball button?
        if ADD_LEFT < x < ADD_LEFT + BUTTON_WIDTH:
            add_ball()

        # Was it inside the Clear Balls button?
        if CLEAR_LEFT < x < CLEAR_LEFT + BUTTON_WIDTH:
            clear_balls()

        # Was it inside the Track button?
        if TRACK_LEFT < x < TRACK_LEFT + BUTTON_WIDTH:
            switch_track()


# Draw the box and the buttons
draw_rectangle(BOX_LEFT, BOX_BOTTOM, BOX_RIGHT, BOX_TOP, 'white')
draw_button(ADD_LEFT, 'Add Ball', 'lightgreen')
draw_button(CLEAR_LEFT, 'Clear Balls', 'salmon')
draw_track_button()

# Wait for clicks
screen.onclick(screen_clicked)

animate()
done()
