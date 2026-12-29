"""6h: reference solution (see the course repo for the full instructions)."""
import random
from typing import Protocol

MOVES = "RPS"
BEATS = {"R": "S", "P": "R", "S": "P"}       # key beats value: R beats S
COUNTER = {"S": "R", "R": "P", "P": "S"}     # COUNTER[x] is the move that beats x


class Player(Protocol):
    """Not a bot, only a description: everything that has this method can play."""
    def move(self, my_history: list[str], their_history: list[str]) -> str: ...


class Bot:
    """Reference: an Iocaine-Powder-style meta-strategy.

    Predictors guess THEIR next move from history. Each guess p yields three candidate plays
    ("sicilian reasoning"): beat p, beat (beat p) [in case they predicted us], and so on.
    Predictors also guess MY next move (what THEY expect), and we counter their counter.
    Every candidate is scored by how it would have done; we play the best one.
    """

    WINDOW = 400          # how far back history matching looks
    DECAY = 0.95

    def __init__(self, seed: int | None = None) -> None:
        self.rng = random.Random(seed)
        self.scores = {}
        self.last_candidates = {}

    @staticmethod
    def _frequency(history: list[str]) -> str | None:
        if not history:
            return None
        counts = {m: 0 for m in MOVES}
        for m in history[-50:]:
            counts[m] += 1
        return max(MOVES, key=lambda m: counts[m])

    @classmethod
    def _history_match(cls, context: list[str], target: list[str], max_len: int = 6) -> str | None:
        """Find the longest recent stretch of `context` that happened before; return what `target` did next."""
        n = len(context)
        lo = max(0, n - cls.WINDOW)
        for length in range(min(max_len, n - 1), 0, -1):
            suffix = context[n - length:]
            for i in range(n - length - 1, lo - 1, -1):
                if context[i:i + length] == suffix:
                    return target[i + length]
        return None

    def _candidates(self, mine: list[str], theirs: list[str]) -> dict[str, str]:
        joint = [a + b for a, b in zip(mine, theirs)]
        predictions = {
            "freq_them": self._frequency(theirs),
            "match_them": self._history_match(theirs, theirs),
            "match_me": self._history_match(mine, theirs),
            "match_joint": self._history_match(joint, theirs),
        }
        my_predictions = {          # what they probably expect ME to play next
            "freq_me": self._frequency(mine),
            "match_my": self._history_match(mine, mine),
            "match_joint_my": self._history_match(joint, mine),
        }
        candidates = {"random": self.rng.choice(MOVES)}
        for name, p in predictions.items():
            if p is None:
                continue
            play = COUNTER[p]
            for depth in range(3):
                candidates[f"{name}/{depth}"] = play
                play = COUNTER[play]
        for name, q in my_predictions.items():
            if q is None:
                continue
            play = COUNTER[COUNTER[q]]          # they play COUNTER[q]; we beat that
            for depth in range(3):
                candidates[f"{name}/{depth}"] = play
                play = COUNTER[play]
        return candidates

    def move(self, my_history: list[str], their_history: list[str]) -> str:
        if their_history and self.last_candidates:
            theirs = their_history[-1]
            for name, play in self.last_candidates.items():
                payoff = 1 if BEATS[play] == theirs else -1 if BEATS[theirs] == play else 0
                self.scores[name] = self.scores.get(name, 0.0) * self.DECAY + payoff
        self.last_candidates = self._candidates(my_history, their_history)
        best = max(self.last_candidates, key=lambda name: self.scores.get(name, 0.0))
        return self.last_candidates[best]


def play(bot_a: Player, bot_b: Player, rounds: int = 1000) -> tuple[int, int, int]:
    """Returns (a_wins, b_wins, ties)."""
    a_hist, b_hist, score = [], [], [0, 0, 0]
    for _ in range(rounds):
        a, b = bot_a.move(list(a_hist), list(b_hist)), bot_b.move(list(b_hist), list(a_hist))
        score[0 if BEATS[a] == b else 1 if BEATS[b] == a else 2] += 1
        a_hist.append(a)
        b_hist.append(b)
    return score[0], score[1], score[2]


class AlwaysRock:
    def move(self, my_history: list[str], their_history: list[str]) -> str:
        return "R"


if __name__ == "__main__":
    print("you vs always-rock (wins, losses, ties):", play(Bot(1), AlwaysRock()))
