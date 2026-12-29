"""L8: GIVEN. A small paint program that uses your four functions.  py play.py

Mouse: draw    1 to 7: color    C: clear    B: save as my_picture.bmp    P: save as picture.png    Esc: close
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import canvas  # noqa: E402

pixels = canvas.lesson("L8_pixels/pixels.py")
WIDTH, HEIGHT = 160, 100
NIGHT = (18, 22, 48)
COLORS = [(255, 255, 255), (250, 210, 80), (240, 110, 70), (230, 90, 150), (110, 200, 120), (90, 170, 250), (18, 22, 48)]


def scene(frame: canvas.Picture) -> None:
    """Curves out of nothing but straight lines."""
    for i in range(0, 101, 5):
        pixels.draw_line(frame, 5, i * 9 // 10 + 5, 5 + i * 7 // 10, 95, (90, 170, 250))
        pixels.draw_line(frame, 154, 94 - i * 9 // 10, 154 - i * 7 // 10, 5, (240, 110, 70))
    for x, y in [(60, 20), (75, 12), (52, 40), (97, 88), (110, 70), (84, 90), (125, 84), (45, 14), (118, 92)]:
        pixels.set_pixel(frame, x, y, (255, 255, 255))
    roof = [(65, 45), (80, 32), (95, 45), (65, 45), (65, 62), (95, 62), (95, 45), (65, 62), (65, 45), (95, 62)]
    for (x0, y0), (x1, y1) in zip(roof, roof[1:]):
        pixels.draw_line(frame, x0, y0, x1, y1, (250, 210, 80))


def make() -> dict:
    frame = pixels.new_frame(WIDTH, HEIGHT, NIGHT)
    scene(frame)
    return {"frame": frame, "color": COLORS[0], "last": None}


def draw(state: dict) -> canvas.Picture:
    return state["frame"]


def mouse(state: dict, x: int, y: int, first: bool) -> None:
    if first:
        state["last"] = (x, y)
    pixels.draw_line(state["frame"], *state["last"], x, y, state["color"])
    state["last"] = (x, y)


def press(state: dict, key: str) -> None:
    if key in "1234567":
        state["color"] = COLORS[int(key) - 1]
    elif key == "c":
        state["frame"] = pixels.new_frame(WIDTH, HEIGHT, NIGHT)
    elif key == "b":
        pixels.save_bmp(state["frame"], "my_picture.bmp")
        print("Saved my_picture.bmp. Double-click it in the File Explorer.")


if __name__ == "__main__":
    print(__doc__)
    canvas.run("L8: pixels", make, draw, press=press, mouse=mouse)
