"""5q: reference solution."""
import random
from datetime import date

import blocklist


def password_age(changed: str, today: str) -> int:
    return (date.fromisoformat(today) - date.fromisoformat(changed)).days


def spot_check(rng: random.Random, names: list[str], count: int) -> list[str]:
    picked = []
    for _ in range(count):
        picked.append(rng.choice(names))
    return picked


def gate(address: str) -> str:
    if address in blocklist.BLOCKED:
        return "blocked"
    return "allowed"


if __name__ == "__main__":
    print(password_age("2026-01-30", "2026-02-02"))
    print(spot_check(random.Random(1), ["ada", "ben", "kim", "zoe"], 3))
    print(gate("203.0.113.9"))
    print(gate("192.0.2.1"))
