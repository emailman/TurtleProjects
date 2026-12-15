"""
Project 13 - Stick Figure Turtle

Makes a new turtle shape: a stick figure person!
Hold the left/right arrow keys to walk the stick figure left and right.
Press the up arrow key to jump.
The arrow keys don't work while the person is in the air.
Press the Space bar to put the person back at (0, 0), on the crosshairs.

The turtle shape is a "connect-the-dots" list of points. The turtle draws
a line from each dot to the next one,
and back to the first dot at the end.

The jump uses gravity: the figure starts out moving up fast, and gravity
slows it down a little every step until it stops and falls back down.
Try changing GRAVITY and JUMP_SPEED to see how the jump changes!
"""

from turtle import *

GROUND_TOP = -140  # the y where the top of the ground is
# the figure's middle when its feet touch the ground
STAND_Y = GROUND_TOP + 60

# milliseconds between steps of the game loop
DELAY = 20
# 1000 milliseconds in a second, so 50 steps
STEPS_PER_SECOND = 1000 / DELAY

# Jump settings (try changing these!)
GRAVITY = 2500     # how hard gravity pulls down, in pixels/sec²
JUMP_SPEED = 750   # how fast the figure starts moving up, in pixels/sec

# The game loop moves the figure in steps, not seconds,
# so change these to "per step":
# JUMP_SPEED is pixels per second, so divide by 50 once: 750 / 50 = 15
# GRAVITY changes the speed every second,
# so divide by 50 twice: 2500 / 50 / 50 = 1
JUMP_SPEED_PER_STEP = JUMP_SPEED / STEPS_PER_SECOND
GRAVITY_PER_STEP = GRAVITY / STEPS_PER_SECOND / STEPS_PER_SECOND

# Speed going up or down (the y velocity). A plus number means moving up,
# a minus number means moving down, and 0 means not moving.
velocity_y = 0

# Speed going left or right (the x velocity). A plus number means moving
# right, a minus number means moving left, and 0 means not moving.
velocity_x = 0
jumping = False

# Walking settings
WALK_SPEED = 200  # how fast the figure walks, in pixels/sec

# the farthest left or right the figure can walk,
# in pixels (hands stay on screen)
EDGE = 160

# Change WALK_SPEED to "per step" too: 200 / 50 = 4 pixels each step
WALK_SPEED_PER_STEP = WALK_SPEED / STEPS_PER_SECOND

# How far the figure walks each step. -WALK_SPEED_PER_STEP is left,
# WALK_SPEED_PER_STEP is right, and 0 means standing still.
walk_speed = 0

# Set up the screen
screen = Screen()
screen.setup(width=400, height=400)
screen.screensize(canvwidth=360, canvheight=360)
screen.bgcolor('lightblue')
screen.title('Stick Figure Turtle')
screen.tracer(0)  # draw everything at once, so the jump is smooth

# Draw the ground: a brown rectangle across the bottom of the screen.
ground = Turtle('square')
ground.hideturtle()
ground.penup()
ground.color('saddlebrown')

# The square shape is 20 x 20, so we stretch it to 400 wide and 60 tall.
ground.shapesize(60 / 20, 400 / 20)

# the middle of the ground is 30 below its top
ground.goto(0, GROUND_TOP - 30)

ground.showturtle()

# Draw crosshairs at the readout's (0, 0): the middle of the figure
# when it stands in the middle of the ground.
# It's drawn before the figure, so the figure stands in front of it.
CROSS_SIZE = 25  # how far each line goes out from the middle

cross = Turtle()
cross.hideturtle()
cross.color('red')
cross.penup()

# The left-to-right line
cross.goto(-CROSS_SIZE, STAND_Y)
cross.pendown()
cross.goto(CROSS_SIZE, STAND_Y)
cross.penup()

# The up-and-down line
cross.goto(0, STAND_Y - CROSS_SIZE)
cross.pendown()
cross.goto(0, STAND_Y + CROSS_SIZE)
cross.penup()

# Label it, just to the right of the crosshairs
cross.goto(CROSS_SIZE + 15, STAND_Y - 6)
cross.write('(0, 0)', font=('Courier', 10, 'bold'))

# The dots for the stick figure, as (x, y).
# (0, 0) is the middle of the body. Bigger y is higher up.
stick_figure = (
    # Head: 8 dots in a circle, starting and ending at the neck
    (0, 10), (4, 12), (6, 16), (4, 20),
    (0, 22), (-4, 20), (-6, 16), (-4, 12),
    (0, 10),   # neck
    (0, 6),    # shoulders
    (-10, 0),  # left hand
    (0, 6),    # back to shoulders
    (10, 0),   # right hand
    (0, 6),    # back to shoulders
    (0, -6),   # hips
    (-8, -20), # left foot
    (0, -6),   # back to hips
    (8, -20),  # right foot
    (0, -6),   # back to hips
    # The last dot connects back to the first dot (the neck)
)

# Give the new shape a name so turtles can use it
screen.register_shape('stick figure', stick_figure)

# Make a turtle that looks like a stick figure
person = Turtle('stick figure')
person.color('black', 'peachpuff')  # black lines, peach-colored face
person.shapesize(3, 3, 2)           # 3 times bigger, lines 2 thick
person.setheading(90)               # point up, so the figure stands up
person.penup()
# The feet are 20 below the middle of the shape, and the shape is
# 3 times bigger, so the feet are 60 below the turtle's middle.
person.goto(0, STAND_Y)

# A hidden turtle that writes the readout at the top-left of the screen
writer = Turtle()
writer.hideturtle()
writer.penup()
writer.goto(-190, 130)

# Another hidden turtle writes the units at the top-right.
# These words never change, so they are written just once.
# align='right' makes the words end at x = 190.
units = Turtle()
units.hideturtle()
units.penup()
units.goto(190, 130)
units.write('pixels\npixels/sec\npixels/sec²', align='right',
            font=('Courier', 12, 'bold'))


def show_readout():
    """Write the figure's position and velocity at the top-left.

    clear() erases the old words, so the new ones don't pile up on top.
    Courier letters are all the same width, so the numbers don't wiggle.
    """
    # Show y as the height above the ground, so standing on the ground is 0
    height = person.ycor() - STAND_Y

    # The velocities are pixels per step. There are 50 steps in a second,
    # so multiply by 50 to get pixels per second.
    speed_x = velocity_x * STEPS_PER_SECOND
    speed_y = velocity_y * STEPS_PER_SECOND

    # :4 makes each number take up 4 spaces, like -156 or 0 with 3 spaces
    # in front of it. Then the numbers and commas stay in the same place,
    # whether a number is short or long.
    writer.clear()
    writer.write(f'Position: x={round(person.xcor()):4},'
                 f' y={round(height):4}\n'
                 f'Velocity: x={round(speed_x):4},'
                 f' y={round(speed_y):4}\n'
                 f'Gravity:  {GRAVITY}',
                 font=('Courier', 12, 'bold'))


show_readout()
screen.update()


def go_left():
    """Start walking left when the Left key is pressed."""
    global walk_speed
    walk_speed = -WALK_SPEED_PER_STEP


def go_right():
    """Start walking right when the Right key is pressed."""
    global walk_speed
    walk_speed = WALK_SPEED_PER_STEP


def stop_walking():
    """Stop walking when the arrow key is let go."""
    global walk_speed
    walk_speed = 0


def jump():
    """Start a jump, but only if the figure is standing on the ground."""
    global velocity_y, jumping
    if not jumping:
        jumping = True
        velocity_y = JUMP_SPEED_PER_STEP  # start out moving up fast


def go_home():
    """Put the figure back on the crosshairs when Space is pressed.

    This works even in the air: the jump stops and the figure
    lands right back at (0, 0).
    """
    global velocity_x, velocity_y, jumping
    velocity_x = 0
    velocity_y = 0
    jumping = False
    person.goto(0, STAND_Y)


def game_loop():
    """Walk or jump one step.
        This runs over and over, every 20 milliseconds."""
    global velocity_x, velocity_y, jumping

    if jumping:
        # No walking in the air
        velocity_x = 0

        # Move up or down by the speed
        y = person.ycor() + velocity_y

        # Gravity pulls down, so the speed goes down a little every step.
        # Going up, the figure slows down. At the top, velocity_y is 0.
        # Then velocity_y turns minus,
        # and the figure falls faster and faster.
        velocity_y = velocity_y - GRAVITY_PER_STEP

        # Stop when the feet reach the ground
        if y <= STAND_Y:
            y = STAND_Y
            velocity_y = 0
            jumping = False

        person.sety(y)

    else:
        # Only walk when standing on the ground
        x = person.xcor() + walk_speed

        # Don't walk off the screen
        if x > EDGE:
            x = EDGE
        if x < -EDGE:
            x = -EDGE

        # How far the figure really moved. This is 0 at the edge,
        # because the figure can't walk any farther.
        velocity_x = x - person.xcor()

        person.setx(x)

    show_readout()
    screen.update()

    # run game_loop() again in 20 milliseconds
    screen.ontimer(game_loop, DELAY)


# Tell the screen which function to call
# when each key is pressed and let go
screen.onkeypress(go_left, 'Left')
screen.onkeypress(go_right, 'Right')
screen.onkey(stop_walking, 'Left')
screen.onkey(stop_walking, 'Right')
screen.onkey(jump, 'Up')
screen.onkey(go_home, 'space')
screen.listen()

game_loop()
done()
