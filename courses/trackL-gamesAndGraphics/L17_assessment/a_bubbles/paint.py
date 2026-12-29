"""L17, version A, part 2: two functions for the drawing of Bubbles. Fill them in, then look at the game:  py play.py

A color is a tuple (red, green, blue), and each part is a whole number from 0 to 255. A picture is a list of rows, as in L9: picture[y][x] is a color.
"""


def mix(first, second, part):
    """A color between two others. part says how far you are from the first one (0.0) to the second one (1.0).

    Each of the three parts goes the same share of the way: mix((0, 100, 200), (100, 100, 0), 0.25) is (25, 100, 150).
    Round to whole numbers with round().
    """
    return tuple(round(a + (b - a) * part) for a, b in zip(first, second))


def behind(picture, x, y, width, height):
    """Behind the bubbles hangs a picture. It's stretched over the whole board, and the board is painted as small squares:
    `width` squares from left to right, and `height` squares from top to bottom. Which color has the square (x, y)?

    Take the color that the picture has at the MIDDLE of this square, as `resize` did in L9.
    (0, 0) is the square at the top left, and x and y are always on the board. The picture can have any size.
    """
    u, v = (x + 0.5) / width, (y + 0.5) / height
    return picture[int(v * len(picture))][int(u * len(picture[0]))]
