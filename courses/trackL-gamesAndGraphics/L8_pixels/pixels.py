"""L8: a picture is a list of rows, and a row is a list of colors. Write the four functions.

A color is a tuple (red, green, blue), each number from 0 to 255.
frame[y][x] is the pixel in column x of row y. (0, 0) is the top left corner, and y grows DOWNWARDS.
"""
import struct

Color = tuple[int, int, int]    # (red, green, blue)
Picture = list[list[Color]]     # rows of colors


def new_frame(width: int, height: int, color: Color) -> Picture:
    """A new picture: `height` rows with `width` pixels each, all of them in this color.

    new_frame(3, 2, (0, 0, 0)) gives 2 rows with 3 black pixels.
    Every row has to be a list of its own: changing one row must not change another one.
    """
    frame = []
    for y in range(height):
        row = []
        for x in range(width):
            row.append(color)
        frame.append(row)
    return frame


def set_pixel(frame: Picture, x: int, y: int, color: Color) -> None:
    """Give the pixel in column x of row y this color. Outside of the picture: do nothing, and don't crash."""
    if 0 <= y < len(frame) and 0 <= x < len(frame[0]):
        frame[y][x] = color


def draw_line(frame: Picture, x0: int, y0: int, x1: int, y1: int, color: Color) -> None:
    """Draw a straight line from (x0, y0) to (x1, y1), both ends included. All four are whole numbers.

    The number of steps is the longer way: how far in x, or how far in y (without the sign).
    After `i` of `steps` steps, you've done i / steps of the way, in x and in y. Round with round().
    A line from a point to the same point is one pixel. Use set_pixel, so that a line may leave the picture.
    """
    steps = max(abs(x1 - x0), abs(y1 - y0))
    if steps == 0:
        set_pixel(frame, x0, y0, color)
        return
    for i in range(steps + 1):
        x = round(x0 + (x1 - x0) * i / steps)
        y = round(y0 + (y1 - y0) * i / steps)
        set_pixel(frame, x, y, color)


def bmp_pixels(frame: Picture) -> bytes:
    """The pixels as a BMP file wants them. Returns bytes.

    * the BOTTOM row of the picture comes first, the top row last
    * for each pixel three bytes: blue, green, red (in this order)
    * after each row, add bytes with the value 0 until the row's length can be divided by 4
    """
    data = bytearray()
    for row in reversed(frame):
        for red, green, blue in row:
            data.append(blue)
            data.append(green)
            data.append(red)
        while len(data) % 4 != 0:
            data.append(0)
    return bytes(data)


# ---------------- given ----------------
def bmp_header(width: int, height: int, size: int) -> bytes:
    """GIVEN. The 54 bytes at the start of a BMP file. The page explains them. size: how many bytes of pixels follow."""
    return (b"BM"
            + struct.pack("<I", 54 + size)              # how big is the whole file?
            + b"\0\0\0\0"                               # not used
            + struct.pack("<I", 54)                     # where do the pixels start?
            + struct.pack("<I", 40)                     # how long is the second part of the header?
            + struct.pack("<ii", width, height)         # how wide, how high?
            + struct.pack("<HH", 1, 24)                 # 1 layer, 24 bits per pixel (3 bytes)
            + struct.pack("<IIiiII", 0, size, 2835, 2835, 0, 0))  # not packed; how big would it be on paper? no color table


def save_bmp(frame: Picture, name: str) -> None:
    """GIVEN. Write the picture into a file that Windows can open."""
    pixels = bmp_pixels(frame)
    with open(name, "wb") as file:                      # "wb": write bytes, not text
        file.write(bmp_header(len(frame[0]), len(frame), len(pixels)) + pixels)
