"""9l guided practice: how good is an alarm? Fill in the four functions, then run it:  py guided.py

An event is a pair: did the alarm ring, and was it real? For example (True, False) is a false alarm.
"""
from collections.abc import Callable


def boxes(events: list[tuple[bool, bool]]) -> dict[str, int]:
    """Count the four kinds: {"tp": rang and real, "fp": rang, not real, "fn": silent but real, "tn": silent, not real}"""
    count = {"tp": 0, "fp": 0, "fn": 0, "tn": 0}
    for rang, real in events:
        if rang and real:
            count["tp"] += 1
        elif rang:
            count["fp"] += 1
        elif real:
            count["fn"] += 1
        else:
            count["tn"] += 1
    return count


def precision(tp: int, fp: int) -> float:
    """The share of the alarms that were real, rounded to 2 decimals. 0.0 if there was no alarm at all."""
    if tp + fp == 0:
        return 0.0
    return round(tp / (tp + fp), 2)


def recall(tp: int, fn: int) -> float:
    """The share of the real ones that raised an alarm, rounded to 2 decimals. 0.0 if there were no real ones."""
    if tp + fn == 0:
        return 0.0
    return round(tp / (tp + fn), 2)


def is_ours(host: str) -> bool:
    """True for "harborbikes.example" and everything that ends with ".harborbikes.example"."""
    return host == "harborbikes.example" or host.endswith(".harborbikes.example")


# ---------------- the checks: nothing to change below this line ----------------
def check(name: str, call: Callable, expected: object) -> None:
    try:
        got = call()
    except NotImplementedError:
        print(f"todo     {name}")
    except Exception as error:
        print(f"not yet  {name}: Python says {type(error).__name__}: {error}")
    else:
        print(f"ok       {name}" if got == expected else f"not yet  {name}: expected {expected!r}, got {got!r}")


if __name__ == "__main__":
    week = [(True, True), (True, False), (False, True), (False, False), (True, True), (False, False), (True, True)]
    check("boxes", lambda: boxes(week), {"tp": 3, "fp": 1, "fn": 1, "tn": 2})
    check("precision", lambda: precision(3, 1), 0.75)
    check("precision, no alarm", lambda: precision(0, 0), 0.0)
    check("recall", lambda: recall(3, 2), 0.6)
    check("recall, nothing real", lambda: recall(0, 0), 0.0)
    check("is_ours, www", lambda: is_ours("www.harborbikes.example"), True)
    check("is_ours, imitation", lambda: is_ours("myharborbikes.example"), False)
