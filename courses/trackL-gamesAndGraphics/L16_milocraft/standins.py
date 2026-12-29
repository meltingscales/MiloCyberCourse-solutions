"""L16: GIVEN. What the game does as long as one of your functions isn't there: something dull that works.

At the start, play.py tries each of your functions once with small values. If one is missing, crashes or gives back something strange, its stand-in plays.
That only says "it runs". Whether it's right, is for the grader: py check.py L16
"""
import copy
import importlib.util
import math
import sys
import time
import traceback
from collections.abc import Callable
from pathlib import Path
from types import FrameType, SimpleNamespace

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import canvas  # noqa: E402

Problems = dict[str, list[str]]     # file: one line for each problem
numbers = (int, float)
GROUND = {(x, 0, z): "stone" for x in range(4, 9) for z in range(4, 9)}


def three(value: object) -> bool:
    return isinstance(value, tuple) and len(value) == 3 and all(isinstance(part, numbers) for part in value)


def yes_or_no(value: object) -> bool:
    return isinstance(value, bool)


def put(world: dict[tuple[int, int, int], str], place: tuple[int, int, int], block: str) -> bool:
    world.pop(place, None) if block == "air" else world.__setitem__(place, block)
    return True


# file: (what it's for, [(function, stand-in, values to try it with, does the answer look right?)])
MILESTONES: dict[str, tuple[str, list[tuple]]] = {
    "m1_world": ("world", [
        ("corner_heights", lambda seed, many: [[8] * many for _ in range(many)], (1, 3), lambda a: isinstance(a, list) and len(a) == 3 and len(a[0]) == 3),
        ("height_at", lambda corners, x, z: 8, ([[5, 6], [7, 8]], 3, 4), lambda a: isinstance(a, int)),
        ("column", lambda height: ["base"] + ["stone"] * (height - 2) + ["grass"], (9,), lambda a: isinstance(a, list) and len(a) == 9),
        ("tree", lambda x, y, z: {}, (5, 6, 7), lambda a: isinstance(a, dict)),
        ("set_block", put, ({(1, 1, 1): "stone"}, (1, 2, 1), "sand"), yes_or_no)]),
    "m2_look": ("looking", [
        ("direction", None, (30, -20), three),
        ("cast", None, (GROUND, (5.5, 2.5, 5.5), (0.1, -0.9, 0.2), 9), lambda a: isinstance(a, tuple) and len(a) == 3 and three(a[0])),
        ("face_uv", lambda point, side: (0.5, 0.5), ((1.5, 2.25, 3), "z"), lambda a: isinstance(a, tuple) and len(a) == 2),
        ("light", lambda side, dy: 1.0, ("x", 0.5), lambda a: isinstance(a, numbers))]),
    "m3_move": ("moving", [
        ("is_free", None, (GROUND, 6.5, 1, 6.5), yes_or_no),
        ("walk", None, (GROUND, (6.5, 1, 6.5), (0.1, 0, 0.1)), three),
        ("is_standing", None, (GROUND, (6.5, 1, 6.5)), yes_or_no),
        ("new_speed", None, (0, 0.03, False, False), lambda a: isinstance(a, numbers))]),
    "m4_dig": ("digging and building", [
        ("place_in_front", None, ((5, 0, 5), "y", (0.1, -0.9, 0.2)), three),
        ("dig", lambda world, place: None, (GROUND, (5, 0, 5)), lambda a: a is None or isinstance(a, str)),
        ("inside_you", None, ((5, 0, 5), (6.5, 1, 6.5)), yes_or_no),
        ("can_build", None, (GROUND, (5, 1, 5), (7.5, 1, 7.5)), yes_or_no)]),
    "m5_bag": ("the bag", [
        ("add", None, ([["stone", 2], None], "sand"), yes_or_no),
        ("take", None, ([["stone", 2], None], 0), lambda a: isinstance(a, str)),
        ("count", None, ([["stone", 2], None], "stone"), lambda a: isinstance(a, int)),
        ("next_slot", None, ([None] * 3, 1, 1), lambda a: isinstance(a, int))]),
    "m6_craft": ("the workshop", [
        ("missing", None, ([["stone", 2], None], {"sand": 1}), lambda a: isinstance(a, dict)),
        ("take_out", None, ([["stone", 2], None], "stone", 1), lambda a: a is None),
        ("craft", None, ([["stone", 2], None], {"makes": "tiles", "many": 1, "needs": {"stone": 1}}, lambda bag, name: True), lambda a: isinstance(a, list))]),
    "m7_save": ("saving", [
        ("changes", None, ({(1, 1, 1): "stone"}, {(1, 2, 1): "sand"}), lambda a: isinstance(a, dict)),
        ("to_text", None, ({"seed": 1, "you": (1.5, 2, 3.5), "bag": [None], "blocks": {}},), lambda a: isinstance(a, str)),
        ("whole_number", None, ("5", 1, 9), lambda a: isinstance(a, int)),
        ("read_line", None, ("bag empty", {"stone"}), lambda a: isinstance(a, tuple) and len(a) == 2),
        ("from_text", None, None, None)]),
    "m8_extras": ("extras", [
        ("flow", lambda world: set(), ({(1, 1, 1): "water"},), lambda a: isinstance(a, set)),
        ("daylight", lambda seconds: 1.0, (30,), lambda a: isinstance(a, numbers)),
        ("friend_step", lambda world, friend, you: friend, (GROUND, (5, 1, 5), (8, 1, 8)), three)]),
}


class TooLong(Exception):
    pass


def with_a_limit(function: Callable, values: tuple, seconds: float = 1.0) -> object:
    """Call it, and stop it if it doesn't end by itself."""
    end = time.monotonic() + seconds

    def look(frame: FrameType, event: str, arg: object) -> Callable:
        if time.monotonic() > end:
            raise TooLong("it doesn't end. Is there a loop that never stops?")
        return look

    before = sys.gettrace()
    sys.settrace(look)
    try:
        return function(*values)
    finally:
        sys.settrace(before)


def load(folder: Path = HERE) -> tuple[SimpleNamespace, Problems]:
    """All functions of the game: yours, or the stand-ins. Returns (functions, {file: list of problems})."""
    mine, problems = SimpleNamespace(), {}
    for file, (_, functions) in MILESTONES.items():
        problems[file] = []
        spec = importlib.util.spec_from_file_location("milocraft_" + file, Path(folder) / f"{file}.py")
        module = importlib.util.module_from_spec(spec)
        try:
            spec.loader.exec_module(module)
        except Exception as error:  # noqa: BLE001 (a typing mistake in the file, for example)
            problems[file].append(canvas.explain(error))
            module = None
        for name, standin, values, fine in functions:
            function = getattr(module, name, None)
            if module is not None and values is not None:
                problem = try_it(name, function, values, fine)
                if problem:
                    problems[file].append(problem)
                    function = None
            setattr(mine, name, function or standin)
    what_works(mine, problems)
    return mine, problems


def what_works(mine: SimpleNamespace, problems: Problems) -> None:
    """Some functions only make sense together."""
    mine.first_person = bool(mine.direction and mine.cast)
    mine.walks = not problems["m3_move"]
    mine.builds = not problems["m4_dig"]
    mine.collects = not problems["m5_bag"]
    mine.crafts = mine.collects and not problems["m6_craft"]
    mine.saves = not problems["m7_save"]


def give_up(mine: SimpleNamespace, problems: Problems, error: BaseException) -> str | None:
    """One of your functions crashed in the middle of the game: from now on, its stand-in plays. Returns a line about it, or None if it wasn't yours."""
    for place in traceback.extract_tb(error.__traceback__):
        file = Path(place.filename).stem
        for name, standin, *_ in MILESTONES.get(file, ("", []))[1]:
            if name == place.name and getattr(mine, name) is not standin:
                setattr(mine, name, standin)
                problems[file].append(f"{name}: {canvas.explain(error)}")
                what_works(mine, problems)
                return problems[file][-1]
    return None


def try_it(name: str, function: Callable | None, values: tuple, fine: Callable[[object], bool]) -> str | None:
    """None if the function runs, otherwise one line about what's wrong."""
    if function is None:
        return f"{name}: there's no function with this name"
    try:
        answer = with_a_limit(function, copy.deepcopy(values))
    except NotImplementedError as error:
        missing = traceback.extract_tb(error.__traceback__)[-1].name
        return f"{name}: not written yet" if missing == name else f"{name}: waits for {missing}"
    except TooLong as error:
        return f"{name}: {error}"
    except Exception as error:  # noqa: BLE001
        return f"{name}: {canvas.explain(error)}"
    return None if fine(answer) else f"{name}: it gave back {str(answer)[:50]}. Look at what the task asks for. (None often means: no return)"


def report(problems: Problems) -> str:
    """What's finished, for the terminal."""
    lines = []
    for number, (file, (title, functions)) in enumerate(MILESTONES.items(), start=1):
        name = f"  {number} {title}" if number < 8 else "  extras"
        lines.append(f"{name:<26}{'runs' if not problems[file] else 'a stand-in plays for:' if number < 8 else 'optional'}")
        if number < 8 and len(problems[file]) == len([f for f in functions if f[2] is not None]) and all("not written" in p for p in problems[file]):
            lines[-1] = f"{name:<26}not written yet ({file}.py)"
        elif number < 8 or not all("not written" in p for p in problems[file]):
            lines += [f"      {problem}" for problem in problems[file]]
    return "\n".join(lines)
