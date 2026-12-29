"""L17, version A, part 1: the rules of Bubbles. Fill in the five functions, then play:  py play.py

The board is full of colored bubbles. You click on one, and it pops, together with all the bubbles of its color that hang together with it.
What was above falls down. A bubble that is alone can't pop. When nothing can pop any more, the game is over.

board   a list of rows, as in L5. board[y][x] is the name of a color, for example "red", or "" if there is no bubble.
        Row 0 is at the top. All rows have the same length.
"""

Place = tuple[int, int]         # (x, y)
Board = list[list[str]]         # rows of color names
SIDES = [(-1, 0), (1, 0), (0, -1), (0, 1)]      # left, right, up, down


def group(board: Board, x: int, y: int) -> set[Place]:
    """All the bubbles that pop together with the one at (x, y): a set of places (x, y), and this bubble is in it.

    They have the same color, and you can walk from one to the next over the four SIDES. Not over a corner.
    There is always a bubble at (x, y) when this function is called.
    """
    color, found, todo = board[y][x], {(x, y)}, [(x, y)]
    while todo:
        x, y = todo.pop()
        for dx, dy in SIDES:
            place = (x + dx, y + dy)
            on_board = 0 <= place[0] < len(board[0]) and 0 <= place[1] < len(board)
            if on_board and place not in found and board[place[1]][place[0]] == color:
                found.add(place)
                todo.append(place)
    return found


def can_pop(board: Board, x: int, y: int) -> bool:
    """Somebody clicked at (x, y). Can the bubble there pop? True or False.

    No if the place isn't on the board (x and y can be any whole numbers, also below 0), no if there's no bubble,
    and no if the bubble is alone: a group needs at least two.
    """
    if not (0 <= x < len(board[0]) and 0 <= y < len(board)):
        return False
    return board[y][x] != "" and len(group(board, x, y)) >= 2


def fall(board: Board) -> Board:
    """Let the bubbles fall, and give back a NEW board. The old one stays as it is.

    In each column, the bubbles move down until there's no gap left. Their order stays the same, and the empty places end up at the top.
    Bubbles never move to another column.
    """
    height, width = len(board), len(board[0])
    after = [[""] * width for _ in range(height)]
    for x in range(width):
        bubbles = [board[y][x] for y in range(height) if board[y][x] != ""]
        for number, color in enumerate(bubbles):
            after[height - len(bubbles) + number][x] = color
    return after


def pop(board: Board, x: int, y: int) -> Board:
    """The click at (x, y): the whole group disappears, and what was above falls down. Give back a NEW board. The old one stays as it is.

    If the bubble there can't pop, give back the board without a change.
    """
    if not can_pop(board, x, y):
        return board
    gone = group(board, x, y)
    return fall([["" if (column, row) in gone else color for column, color in enumerate(colors)] for row, colors in enumerate(board)])


def is_over(board: Board) -> bool:
    """True if no bubble on the board can pop. (So an empty board is over, too.) Otherwise False."""
    for y in range(len(board)):
        for x in range(len(board[0])):
            if can_pop(board, x, y):
                return False
    return True
