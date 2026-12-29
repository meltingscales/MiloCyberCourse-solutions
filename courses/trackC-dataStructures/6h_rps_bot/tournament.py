"""C6h: GIVEN. Your bot against all the house bots, with the same rules as the grader.   py tournament.py"""
import random

from rps_bot import BEATS, COUNTER, MOVES, Bot, play


class Rock:
    def move(self, my_history: list[str], their_history: list[str]) -> str:
        return "R"


class Cycler:
    def move(self, my_history: list[str], their_history: list[str]) -> str:
        return "RPS"[len(my_history) % 3]


class Copycat:
    def move(self, my_history: list[str], their_history: list[str]) -> str:
        return their_history[-1] if their_history else "R"


class BeatLast:
    def move(self, my_history: list[str], their_history: list[str]) -> str:
        return COUNTER[their_history[-1]] if their_history else "P"


class Frequency:
    def move(self, my_history: list[str], their_history: list[str]) -> str:
        return COUNTER[max(MOVES, key=their_history.count)] if their_history else "S"


class Pattern:
    def __init__(self) -> None:
        self.rng = random.Random(99)

    def move(self, my_history: list[str], their_history: list[str]) -> str:
        if len(their_history) < 3:
            return self.rng.choice(MOVES)
        last_two, counts = their_history[-2:], {move: 0 for move in MOVES}
        for i in range(len(their_history) - 2):
            if their_history[i:i + 2] == last_two:
                counts[their_history[i + 2]] += 1
        return COUNTER[max(MOVES, key=counts.get)]


HOUSE = [("rock", Rock, 25), ("cycler", Cycler, 25), ("copycat", Copycat, 25), ("beat_last", BeatLast, 25),
         ("frequency", Frequency, 25), ("pattern", Pattern, 5)]

if __name__ == "__main__":
    print("opponent    wins  losses  ties   wins-losses   you need")
    for name, House, need in HOUSE:
        wins, losses, ties = play(Bot(2026), House())
        net = (wins - losses) / 10
        print(f"{name:10} {wins:5}  {losses:6} {ties:5}   {net:10.1f}%   {need:7}%   {'ok' if net >= need else 'not yet'}")
