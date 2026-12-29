"""C1c: functions that call themselves: how big is a folder?

Here a folder is a dictionary. Each name in it leads to a number (a file, and its size), or to another dictionary (a folder):

    PC = {"notes.txt": 10, "logs": {"mail.log": 25, "old": {"web.log": 40}}}

A folder can hold a folder that holds a folder ... and nobody knows how deep it goes. That's a job for recursion.
Is `thing` a folder?   isinstance(thing, dict)   answers True or False.

Try it:  py folders.py
"""


def total_size(folder: dict[str, int | dict]) -> int:
    """The sizes of all files together, also those in the folders inside. An empty folder has 0. (PC: 75)"""
    total = 0
    for thing in folder.values():
        if isinstance(thing, dict):
            total += total_size(thing)
        else:
            total += thing
    return total


def depth(folder: dict[str, int | dict]) -> int:
    """How many levels of folders? 1 if there are no folders inside (also when it's empty).
    Otherwise 1 more than the deepest folder inside. (PC: 3, because of PC, logs and old)"""
    deepest = 0
    for thing in folder.values():
        if isinstance(thing, dict):
            deepest = max(deepest, depth(thing))
    return 1 + deepest


def find_files(folder: dict[str, int | dict], ending: str, path: str = "") -> list[str]:
    """Return a list with the path of every file (not folder) whose name ends with `ending`, in the order in which they stand.
    find_files(PC, ".log") gives ["logs/mail.log", "logs/old/web.log"].
    `path` is what's in front of the names here: "" at the start, "logs/" one level down."""
    found = []
    for name, thing in folder.items():
        if isinstance(thing, dict):
            found.extend(find_files(thing, ending, path + name + "/"))
        elif name.endswith(ending):
            found.append(path + name)
    return found


if __name__ == "__main__":
    PC = {"notes.txt": 10, "logs": {"mail.log": 25, "old": {"web.log": 40}}}
    print(total_size(PC), depth(PC), find_files(PC, ".log"))   # 75 3 ['logs/mail.log', 'logs/old/web.log']
