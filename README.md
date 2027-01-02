# Turtle Projects

A series of beginner Python projects using the built-in `turtle` module.
Each project builds on ideas from the ones before it, starting with a
simple square and working up to keyboard controls, animation, and
clickable scenes.

## How to Run

You only need Python 3. The `turtle` module comes with Python, so there is
nothing extra to install.

Open a project in PyCharm and click **Run**, or run it from a terminal
(the quotes are needed because the file names have spaces):

```
python "Project 1.py"
```

Close the turtle window to end a program.

## The Projects

The description of each project below is the same as the docstring at the
top of its file.

### Project 1 - Square
A blue turtle draws a square by moving forward and turning right, four
times.

**You learn:** making a `Turtle`, `forward()`, `right()`, and `for` loops.

### Project 2 - Rainbow Square
A turtle draws a square where each side is a different color.

**You learn:** tuples of colors, `pencolor()`, `pensize()`, and using the
loop number `i` to pick an item from a tuple.

### Project 3 - Spinning Squares
Draws 90 squares, turning 4 degrees before each one, so together they make
a round pattern (90 x 4 = 360 degrees).

**You learn:** loops inside loops, `speed(0)` for fast drawing, and
`hideturtle()`.

### Project 4 - Colorful Spinning Squares
Draws 90 squares, turning 4 degrees before each one. The squares cycle
through red, orange, green, and blue.

**You learn:** the `%` (remainder) operator to repeat through a list of
colors over and over.

### Project 5 - Custom Screen
Draws colorful spinning squares on a tan, custom-sized window. Each
square's number and color are printed in the console. If the window is
closed while drawing, the program exits without an error.

**You learn:** `Screen()`, `setup()`, `screensize()`, `title()`, and
`try` / `except` to handle errors.

### Project 6 - Arrow Key Turtle
Move a blue circle around the screen with the arrow keys. It stops at the
edges of the window so it can't go off screen.

**You learn:** writing functions, `screen.onkey()` and `screen.listen()`
for keyboard input, `if` checks, and `round()` to fix tiny math errors.

### Project 7 - Turtle in a Box
Move a blue circle with the arrow keys. Four brown walls make a box, and
the turtle stays inside it.

**You learn:** `stamp()` and `shapesize()` to draw rectangles, a
`draw_wall()` function with parameters, and using constants like `WALL`
and `THICK` so numbers are easy to change.

### Project 8 - Bouncing Ball
A red ball bounces around by itself inside four blue walls, drawing its
path as it goes. Try changing `speed_x` and `speed_y` to change how it
bounces!

**You learn:** animation with `screen.ontimer()`, `tracer(0)` and
`update()` for smooth movement, `global` variables, and reversing
direction to bounce.

### Project 9 - Smooth Arrow Key Turtle
Move a blue circle inside four brown walls with the arrow keys. The turtle
keeps moving while a key is held down, and stops when the key is let go.

**You learn:** `onkeypress()` (key pressed) vs. `onkey()` (key released),
and a game loop that runs over and over with `ontimer()`.

### Project 10 - When Harry Met Sally
Two turtles, Harry and Sally, meet on a path in a park, say hello in
speech bubbles, and go their separate ways. Click **REPLAY** to watch
again, or **QUIT** to close the window.

**You learn:** drawing filled shapes with `begin_fill()` / `end_fill()`,
`dot()`, writing text with `write()`, `while` loops, `time.sleep()` and
`time.time()`, using a separate turtle so drawings can be erased with
`clear()`, and clickable buttons with `screen.onclick()`.

### Project 11 - My House
Draws a house built from turtle shapes.

- Left-click the door to open it, right-click to close it.
- Left-click a window to turn on the lights, right-click to turn them off.

**You learn:** building pictures from stretched turtle shapes, `clone()`,
and clicking on a turtle itself with `turtle.onclick()` (button `3` is the
right mouse button).

### Project 12 - Cycloid
Draws a cycloid by showing the path a dot on a circle makes as the circle
rolls on the ground.

**You learn:** `setworldcoordinates()` to choose where (0, 0) is, the
`math` module and `math.pi`, working out how far a circle turns as it
rolls, and using a hidden helper turtle to find a point on a circle.

### Project 13 - Stick Figure Turtle
Makes a new turtle shape: a stick figure person!

- Hold the left/right arrow keys to walk the stick figure left and right.
- Press the up arrow key to jump.
- The arrow keys don't work while the person is in the air.
- Press the Space bar to put the person back at (0, 0), on the crosshairs.

The turtle shape is a "connect-the-dots" list of points. The jump uses
gravity: the figure starts out moving up fast, and gravity slows it down
a little every step until it stops and falls back down. A readout at the
top of the screen shows the figure's position, velocity, and gravity.
Try changing `GRAVITY`, `JUMP_SPEED`, and `WALK_SPEED` to see what
happens!

**You learn:** making your own turtle shape with `register_shape()`,
keeping keys held down with `onkeypress()` and `onkey()`, simulating
gravity with velocity, writing a live readout with `write()` and
`clear()`, and changing units from pixels per step to pixels per second.

### Project 14 - Random Circles
A square area with two buttons under it. Click **Make Circle** to draw a circle
with a random size, color, and location inside the square. Click a
circle to erase just that circle. Click **Erase All** to erase all the
circles.

Each circle fits all the way inside the square: the bigger the circle,
the farther its middle has to stay from the walls. Each circle is its
own turtle with a circle shape, kept in a list, so one circle can be
erased by hiding its turtle.

**You learn:** the `random` module and `randint()`, making your own
colors from red, green, and blue numbers with `colormode(255)`, lists
with `append()`, `remove()`, and `clear()`, looping through a list
newest-first with `reversed()`, and using `distance()` to tell if a
click is inside a circle.

### Project 15 - Gravity Funnel
Looking straight down into a funnel with a hole in the middle. Ten balls
wait in a tray at the bottom, in a different color order every time. Click
**Drop Ball** to move the ball at the left end of the tray. It goes up the
riser and along the chute, and the other balls move over to fill its spot.

The ball moves at the same speed until it reaches the top of the circle.
Then it spirals down toward the hole, going faster and faster, until it
falls in. One second later, it magically appears at the right end of the
tray!

The ball draws its path in the funnel, in its own color. The path is
erased when the ball falls in the hole. Click the **Track** button to turn
the path on or off, even while the ball is rolling. The button is green and
says **Track: ON**, or pink and says **Track: OFF**.

Two things make the ball spiral. Gravity pulls the ball toward the hole,
and the pull gets stronger near the hole. Friction slows the ball a tiny
bit, so it can't stay in the same circle. Try changing `START_SPEED`,
`GRAVITY`, and `FRICTION` to see what happens!

**You learn:** using a list as a waiting line (a *queue*) with `pop(0)` and
`append()`, mixing up a list with `shuffle()`, using a variable to keep
track of where the ball is, `if` / `elif`, splitting gravity's pull into
left-right and up-down parts, using `ontimer()` to do something later, and
making an on/off switch with a `True` / `False` variable and `not`.

### Project 16 - Bouncing Balls
A box with three buttons under it. Click **Add Ball** to add a ball with a
random color, in a random place, moving in a random direction. Click
**Clear Balls** to take away all the balls and their tracks. Click the
**Track** button to show or hide the balls' tracks. Each track is the same
color as its ball, and shows the ball's last 10 bounces.

All the balls are the same size and move at the same speed. They bounce
off the walls and off each other. Each ball is a turtle that always moves
forward. To bounce, it just turns to a new heading, so its speed never
changes! Try changing `SPEED`, `MOST_BALLS`, and `TRACK_BOUNCES` to see
what happens!

**You learn:** moving many turtles at once with a list, bouncing by
changing a turtle's `heading()`, finding the direction to another turtle
with `towards()`, checking every pair in a list with a loop inside a loop,
and using lists that go together.
