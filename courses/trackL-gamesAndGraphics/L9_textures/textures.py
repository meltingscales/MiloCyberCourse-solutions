"""L9: take the right pixel out of a picture. Write the four functions.

A picture is a list of rows, as in L8: picture[y][x] is a color (red, green, blue).
u says how far you are from the left edge to the right one (0.0 to 1.0), v how far from the top to the bottom.
"""

Color = tuple[int, int, int]    # (red, green, blue)
Picture = list[list[Color]]     # rows of colors


def checkerboard(width: int, height: int, cell: int, first: Color, second: Color) -> Picture:
    """A picture of squares, each `cell` pixels wide and high. The square at the top left has the color `first`,
    the ones next to it (right and below) have the color `second`, and so on.
    """
    picture = []
    for y in range(height):
        row = []
        for x in range(width):
            if (x // cell + y // cell) % 2 == 0:
                row.append(first)
            else:
                row.append(second)
        picture.append(row)
    return picture


def pick(texture: Picture, u: float, v: float) -> Color:
    """The color of the texture at (u, v).

    u and v may be any number: the picture repeats, so 1.25, 7.25 and -0.75 all mean the same as 0.25.
    The answer is always a pixel of the texture. (Careful: a tiny number below 0, % 1, can give exactly 1.0.)
    """
    height, width = len(texture), len(texture[0])
    x = min(int(u % 1 * width), width - 1)
    y = min(int(v % 1 * height), height - 1)
    return texture[y][x]


def resize(texture: Picture, width: int, height: int) -> Picture:
    """The same picture with another size. For each new pixel, ask `pick` with the MIDDLE of that pixel:

    u = (x + 0.5) / width, and v = (y + 0.5) / height.
    """
    picture = []
    for y in range(height):
        row = []
        for x in range(width):
            row.append(pick(texture, (x + 0.5) / width, (y + 0.5) / height))
        picture.append(row)
    return picture


def shade(color: Color, brightness: float) -> Color:
    """The color, darker or lighter: each of the three parts times `brightness`, as a whole number from 0 to 255.

    shade((200, 100, 50), 0.5) is (100, 50, 25), and shade((200, 100, 50), 2) is (255, 200, 100).
    """
    red, green, blue = color
    return (min(int(red * brightness), 255), min(int(green * brightness), 255), min(int(blue * brightness), 255))
