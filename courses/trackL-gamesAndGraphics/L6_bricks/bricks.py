"""L6: the rules of bricks. Fill in the five functions, then play:  py play.py

All numbers are pixels. x grows to the right, y grows DOWN.
A speed is in pixels per second: vx to the right (minus: to the left), vy down (minus: up).
A box is a tuple (left, top, width, height). The ball is a box, each brick is one, and so is the paddle.
"""
import math

Box = tuple[float, float, float, float]     # (left, top, width, height)


def fly(x: float, y: float, vx: float, vy: float, seconds: float) -> tuple[float, float]:
    """Where is the ball after this time? Give back the new x and the new y.

    fly(100, 50, 200, -40, 0.5)   gives   (200.0, 30.0)
    """
    return x + vx * seconds, y + vy * seconds


def bounce_walls(ball: Box, vx: float, vy: float, width: float) -> tuple[float, float]:
    """The field has a wall on the left (x = 0), on the right (x = width) and at the top (y = 0). There's none at the bottom.

    Give back the new vx and the new vy.
    If the ball sticks out on the left, it has to fly to the right from now on. On the right: to the left. At the top: down.
    It must also work if the ball flies in that direction already: then nothing changes.
    """
    left, top, size, _ = ball
    if left < 0:
        vx = abs(vx)
    if left + size > width:
        vx = -abs(vx)
    if top < 0:
        vy = abs(vy)
    return vx, vy


def overlap(a: Box, b: Box) -> bool:
    """Do these two boxes cover each other, at least a little? True or False. If they only touch at the edge: False."""
    a_left, a_top, a_width, a_height = a
    b_left, b_top, b_width, b_height = b
    return (a_left < b_left + b_width and b_left < a_left + a_width
            and a_top < b_top + b_height and b_top < a_top + a_height)


def hit_side(ball: Box, brick: Box) -> str:
    """The ball has just flown into this brick. From where?

    Give back "side" if it came from the left or right (then vx turns around), or "top" if it came from above or below (then vy turns around).
    Look at the piece that they share: if it's higher than it's wide, it's "side". Otherwise "top".
    """
    left, top, width, height = ball
    b_left, b_top, b_width, b_height = brick
    wide = min(left + width, b_left + b_width) - max(left, b_left)
    high = min(top + height, b_top + b_height) - max(top, b_top)
    if high > wide:
        return "side"
    return "top"


def off_the_paddle(ball_middle: float, paddle_left: float, paddle_width: float, speed: float) -> tuple[float, float]:
    """The ball hits the paddle. Give back its new vx and vy. The place on the paddle decides about the angle:

    in the middle: straight up (0 degrees).   At the right end: 60 degrees to the right.   At the left end: 60 degrees to the left.
    In between, it grows evenly. ball_middle can be a bit outside of the paddle: then it's still 60 degrees, and not more.
    """
    half = paddle_width / 2
    place = (ball_middle - (paddle_left + half)) / half
    place = max(-1, min(1, place))
    angle = math.radians(60 * place)
    return speed * math.sin(angle), -speed * math.cos(angle)
