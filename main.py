from turtle import *
import random
import time

# ---------------- SCREEN ---------------- #

screen = Screen()
screen.title("Breakout Game")
screen.bgcolor("black")
screen.setup(width=900, height=700)
screen.tracer(0)

# ---------------- PADDLE ---------------- #

paddle = Turtle()
paddle.shape("square")
paddle.color("white")
paddle.shapesize(stretch_wid=1, stretch_len=6)
paddle.penup()
paddle.goto(0, -300)

# ---------------- BALL ---------------- #

ball = Turtle()
ball.shape("circle")
ball.color("cyan")
ball.penup()
ball.goto(0, -100)

# BETTER INITIAL SPEED

ball.dx = 3.5
ball.dy = 3.5

# ---------------- SCORE ---------------- #

score = 0
level = 1

score_board = Turtle()
score_board.color("white")
score_board.penup()
score_board.hideturtle()
score_board.goto(0, 320)

score_board.write(
    f"Score: {score}",
    align="center",
    font=("Arial", 24, "bold")
)

# ---------------- LEVEL BOARD ---------------- #

level_board = Turtle()
level_board.color("cyan")
level_board.penup()
level_board.hideturtle()
level_board.goto(-350, 320)

level_board.write(
    f"Level: {level}",
    font=("Arial", 20, "bold")
)

# ---------------- BRICKS ---------------- #

bricks = []

colors = [
    "red",
    "orange",
    "yellow",
    "green",
    "blue",
    "purple"
]

start_x = -350
start_y = 250


def create_bricks():

    global bricks

    bricks.clear()

    for row in range(6):

        for col in range(10):

            brick = Turtle()

            brick.shape("square")

            brick.color(colors[row])

            brick.shapesize(stretch_wid=1, stretch_len=4)

            brick.penup()

            x = start_x + (col * 75)

            y = start_y - (row * 35)

            brick.goto(x, y)

            bricks.append(brick)


create_bricks()

# ---------------- MOVEMENT ---------------- #

def move_left():

    x = paddle.xcor()

    x -= 40

    if x > -350:
        paddle.setx(x)


def move_right():

    x = paddle.xcor()

    x += 40

    if x < 350:
        paddle.setx(x)


screen.listen()

screen.onkeypress(move_left, "Left")

screen.onkeypress(move_right, "Right")

# ---------------- GAME LOOP ---------------- #

while True:

    screen.update()

    time.sleep(0.01)

    # ---------------- BALL MOVEMENT ---------------- #

    ball.setx(ball.xcor() + ball.dx)

    ball.sety(ball.ycor() + ball.dy)

    # ---------------- WALL COLLISION ---------------- #

    if ball.xcor() > 430:

        ball.setx(430)

        ball.dx *= -1

    if ball.xcor() < -430:

        ball.setx(-430)

        ball.dx *= -1

    if ball.ycor() > 330:

        ball.sety(330)

        ball.dy *= -1

    # ---------------- GAME OVER ---------------- #

    if ball.ycor() < -340:

        ball.goto(0, -100)

        # RESET SPEED

        ball.dx = 3.5
        ball.dy = 3.5

        level = 1

        level_board.clear()

        level_board.write(
            f"Level: {level}",
            font=("Arial", 20, "bold")
        )

        score = 0

        score_board.clear()

        score_board.write(
            f"Score: {score}",
            align="center",
            font=("Arial", 24, "bold")
        )

        create_bricks()

    # ---------------- PADDLE COLLISION ---------------- #

    if (
        ball.ycor() <= -280 and
        ball.ycor() >= -300 and
        ball.xcor() > paddle.xcor() - 70 and
        ball.xcor() < paddle.xcor() + 70
    ):

        # PLACE BALL ABOVE PADDLE IMMEDIATELY

        ball.sety(-279)

        # BOUNCE

        ball.dy *= -1

    # ---------------- BRICK COLLISION ---------------- #

    for brick in bricks:

        if brick.distance(ball) < 40:

            brick.goto(1000, 1000)

            bricks.remove(brick)

            ball.dy *= -1

            score += 10

            score_board.clear()

            score_board.write(
                f"Score: {score}",
                align="center",
                font=("Arial", 24, "bold")
            )

            # GRADUAL SPEED INCREASE

            if ball.dx > 0:
                ball.dx += 0.2
            else:
                ball.dx -= 0.2

            if ball.dy > 0:
                ball.dy += 0.2
            else:
                ball.dy -= 0.2

    # ---------------- NEXT LEVEL ---------------- #

    if len(bricks) == 0:

        level += 1

        level_board.clear()

        level_board.write(
            f"Level: {level}",
            font=("Arial", 20, "bold")
        )

        # RESET BALL POSITION

        ball.goto(0, -100)

        # INCREASE SPEED FOR NEXT LEVEL

        if ball.dx > 0:
            ball.dx += 1
        else:
            ball.dx -= 1

        if ball.dy > 0:
            ball.dy += 1
        else:
            ball.dy -= 1

        # CREATE NEW BRICKS

        create_bricks()

screen.mainloop()