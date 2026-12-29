"""The window for L8 to L15. GIVEN: you only use it, you don't have to read or change it.

A picture (a "frame") is a list of rows, and a row is a list of colors: (red, green, blue), each from 0 to 255.
canvas shows such a picture, many times per second, and hands keys and the mouse to the lesson's play.py.

    py play.py              open the window          (in a lesson's folder)
    py play.py --picture    no window: save the first picture as picture.png

In every window:  Esc = close   P = save what you see as picture.png
"""
import importlib.util
import struct
import sys
import time
import traceback
import zlib
from collections.abc import Callable
from pathlib import Path
from types import ModuleType
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # only for the type hints: tkinter itself is imported in _run()
    import tkinter

HERE = Path(__file__).resolve().parent
SCALE = 4  # one pixel of the frame is 4 x 4 pixels on the screen
Color = tuple[int, int, int]    # (red, green, blue)
Picture = list[list[Color]]     # rows of colors
# the five functions of a play.py, explained in run(). state is a dictionary
Make = Callable[[], dict]
Draw = Callable[[dict], Picture]
Update = Callable[[dict, set[str], float], None]
Press = Callable[[dict, str], None]
Mouse = Callable[[dict, int, int, bool], None]


class Stop(Exception):
    """Something the learner should read: shown as one line, without a traceback."""


# ---------------- pictures as files ----------------
def to_ppm(frame: Picture) -> bytes:
    """PPM: the simplest format there is, a short text and then the colors. The window reads it."""
    return b"P6 %d %d 255\n" % (len(frame[0]), len(frame)) + b"".join([bytes([part for color in row for part in color]) for row in frame])


def to_png(frame: Picture, scale: int = 1) -> bytes:
    lines = []
    for row in frame:
        line = b"\0" + b"".join([bytes(color) * scale for color in row])
        lines.append(line * scale)

    def chunk(name: bytes, data: bytes) -> bytes:
        return struct.pack(">I", len(data)) + name + data + struct.pack(">I", zlib.crc32(name + data))

    size = struct.pack(">IIBBBBB", len(frame[0]) * scale, len(frame) * scale, 8, 2, 0, 0, 0)
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", size) + chunk(b"IDAT", zlib.compress(b"".join(lines), 9)) + chunk(b"IEND", b"")


def save(frame: Picture, path: str | Path, scale: int = SCALE) -> None:
    Path(path).write_bytes(to_png(frame, scale))


def load(name: str | Path) -> Picture:
    """Read a .bmp picture: one from the folder textures/ ("brick.bmp"), or your own, saved by Paint as "24-bit Bitmap"."""
    path = Path(name)
    if not path.is_file():
        path = HERE / "textures" / name
    if not path.is_file():
        raise Stop(f"There is no picture {name}, neither here nor in the folder textures.")
    data = path.read_bytes()
    if data[:2] != b"BM":
        raise Stop(f"{path.name} isn't a BMP picture inside, whatever its name says. In Paint: Save as, BMP picture, 24-bit.")
    if len(data) < 54:
        raise Stop(f"{path.name} is cut off: not even its header is complete.")
    start, _, width, height, _, bits, packed = struct.unpack_from("<IIiiHHI", data, 10)
    if width < 1 or height == 0:
        raise Stop(f"{path.name} says that it's {width} pixels wide and {abs(height)} high. That can't be.")
    if bits not in (24, 32) or packed not in (0, 3):
        raise Stop(f"{path.name} has {bits} bits per pixel. In Paint, save it as a 24-bit Bitmap.")
    step = bits // 8
    line = (width * step + 3) // 4 * 4
    picture = []
    for y in range(abs(height)):
        row = data[start + y * line:start + y * line + width * step]
        if len(row) < width * step:
            raise Stop(f"{path.name} is cut off: its header promises more pixels than there are.")
        picture.append([(row[i + 2], row[i + 1], row[i]) for i in range(0, width * step, step)])
    return picture[::-1] if height > 0 else picture  # most BMP files start with the bottom row


# ---------------- the functions that you wrote ----------------
def lesson(name: str) -> ModuleType:
    """lesson("L9_textures/textures.py"): your functions from that file, also when a later lesson needs them."""
    path = HERE / name
    spec = importlib.util.spec_from_file_location(path.stem + "_" + path.parent.name, path)
    module = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(module)
    except FileNotFoundError:
        print(f"This lesson needs the file {name}, and it isn't there.")
        sys.exit(1)
    except Exception as error:  # noqa: BLE001
        print(explain(error))
        sys.exit(1)
    return module


def explain(error: BaseException) -> str:
    """One readable line for a mistake in a lesson's file."""
    if isinstance(error, Stop):
        return str(error)
    places = traceback.extract_tb(error.__traceback__)
    place = places[-1] if places else None
    if isinstance(error, SyntaxError):
        return f"{Path(error.filename or '?').name}, line {error.lineno}: Python can't read this line ({error.msg})."
    if place is None:
        return f"{type(error).__name__}: {error}"
    where = f"{Path(place.filename).parent.name}/{Path(place.filename).name}, line {place.lineno}"
    if isinstance(error, NotImplementedError):
        return f"Not written yet: the function {place.name} ({where}). Write it, save, and start again."
    # the last place in the learner's own file helps more than one inside a module of Python
    for candidate in reversed(places):
        if HERE in Path(candidate.filename).resolve().parents and Path(candidate.filename).name not in ("play.py", "canvas.py"):
            where = f"{Path(candidate.filename).parent.name}/{Path(candidate.filename).name}, line {candidate.lineno}, in {candidate.name}"
            break
    return f"{where}: {type(error).__name__}: {error}"


# ---------------- the window ----------------
def run(title: str, make: Make, draw: Draw, update: Update | None = None, press: Press | None = None, mouse: Mouse | None = None) -> None:
    """Open the window and draw until it's closed.

    make()                        -> state: a dictionary with everything that the program has to remember
    draw(state)                   -> the frame to show
    update(state, held, seconds)  before each frame: which keys are held down, and how much time has passed
    press(state, key)             once per key: "space", "left", "a", ...
    mouse(state, x, y, first)     while the left button is down. x, y: the pixel. first: the button was pressed just now
    """
    try:
        _run(title, make, draw, update, press, mouse)
    except KeyboardInterrupt:
        pass
    except Exception as error:  # noqa: BLE001
        print(explain(error))
        sys.exit(1)


def _run(title: str, make: Make, draw: Draw, update: Update | None, press: Press | None, mouse: Mouse | None) -> None:
    state = make()
    frame = draw(state)
    if "--picture" in sys.argv:
        save(frame, "picture.png")
        print("Saved picture.png. Open it in VS Code.")
        return
    try:
        import tkinter as tk
    except ImportError:
        raise Stop("This Python has no tkinter, so there's no window. On Linux: sudo apt install python3-tk. "
                   "Without a window: py play.py --picture") from None
    try:
        root = tk.Tk()
    except tk.TclError as error:
        raise Stop(f"No window possible here ({error}). Without a window: py play.py --picture") from None
    Window(tk, root, title, state, frame, draw, update, press, mouse)
    root.mainloop()
    problem = getattr(root, "problem", None)
    if problem is not None:
        raise problem


class Window:
    def __init__(self, tk: ModuleType, root: "tkinter.Tk", title: str, state: dict, frame: Picture,
                 draw: Draw, update: Update | None, press: Press | None, mouse: Mouse | None) -> None:
        self.tk, self.root, self.title, self.state, self.frame = tk, root, title, state, frame
        self.draw, self.update, self.press, self.mouse = draw, update, press, mouse
        self.held, self.leaving = set(), {}
        self.small = tk.PhotoImage(width=len(frame[0]), height=len(frame))
        self.big = tk.PhotoImage(width=len(frame[0]) * SCALE, height=len(frame) * SCALE)
        root.title(title)
        root.resizable(False, False)
        self.label = tk.Label(root, image=self.big, bd=0)
        self.label.pack()
        root.bind("<KeyPress>", self.key_down)
        root.bind("<KeyRelease>", self.key_up)
        root.bind("<FocusOut>", lambda _event: self.held.clear())
        self.label.bind("<Button-1>", lambda event: self.mouse_at(event, True))
        self.label.bind("<B1-Motion>", lambda event: self.mouse_at(event, False))
        root.focus_force()
        self.last = self.second = time.perf_counter()
        self.drawn = 0
        self.show()
        root.after(1, self.tick)

    # a held key: Linux sends "up, down, up, down" for it, so "up" only counts if no "down" follows at once
    def key_down(self, event: "tkinter.Event") -> None:
        key = event.keysym.lower()
        if key in self.leaving:
            self.root.after_cancel(self.leaving.pop(key))
        fresh = key not in self.held
        self.held.add(key)
        if key == "escape":
            self.root.destroy()
        elif key == "p" and fresh:
            save(self.frame, "picture.png")
            print("Saved picture.png")
        elif self.press and fresh:
            self.safely(self.press, self.state, key)

    def key_up(self, event: "tkinter.Event") -> None:
        key = event.keysym.lower()
        self.leaving[key] = self.root.after(20, self.let_go, key)

    def let_go(self, key: str) -> None:
        self.leaving.pop(key, None)
        self.held.discard(key)

    def mouse_at(self, event: "tkinter.Event", first: bool) -> None:
        if self.mouse:
            self.safely(self.mouse, self.state, event.x // SCALE, event.y // SCALE, first)

    def safely(self, function: Callable, *values: object) -> Picture | None:
        """A mistake in a lesson's file closes the window, and run() prints it as one line."""
        try:
            return function(*values)
        except Exception as error:  # noqa: BLE001
            self.root.problem = error
            self.root.destroy()
            return None

    def tick(self) -> None:
        now = time.perf_counter()
        if self.update:
            self.safely(self.update, self.state, self.held, min(now - self.last, 0.2))
        self.last = now
        if getattr(self.root, "problem", None) is None:
            frame = self.safely(self.draw, self.state)
        if getattr(self.root, "problem", None) is not None:
            return
        self.frame = frame
        self.show()
        self.drawn += 1
        if now - self.second >= 1:
            self.root.title(f"{self.title}   ({self.drawn / (now - self.second):.0f} pictures per second)")
            self.second, self.drawn = now, 0
        spent = int((time.perf_counter() - now) * 1000)
        self.root.after(max(1, 33 - spent), self.tick)

    def show(self) -> None:
        try:
            self.small.configure(data=to_ppm(self.frame), format="ppm")
        except self.tk.TclError:  # should a Tk not take PPM from memory: PNG is slower, but it works too
            self.small.configure(data=to_png(self.frame), format="png")
        self.root.tk.call(self.big, "copy", self.small, "-zoom", SCALE)
