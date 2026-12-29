"""5u: a slot machine game in the terminal.

The game loop (main) is written for you. Implement the three functions it uses.
Play it:  py slots.py
Make it repeatable (same spins every time), in PowerShell:  $env:SLOTS_SEED = "7"     and then  py slots.py
Back to real chance:  $env:SLOTS_SEED = ""
"""
import os
import random

SYMBOLS = ["CHERRY", "LEMON", "BELL", "STAR", "SEVEN"]
STARTING_BALANCE = 100


def spin(rng: random.Random) -> list[str]:
    """Return a list of 3 symbols, each picked with rng.choice(SYMBOLS).

    Use the rng you were given (not the random module directly) so the grader can repeat your spins.
    """
    return [rng.choice(SYMBOLS) for _ in range(3)]


def payout(reels: list[str], bet: int) -> int:
    """How much the player WINS (0 if they lose). The bet was already taken from their balance.

    three SEVENs        -> bet * 50
    any other 3 of a kind -> bet * 10
    exactly 2 the same  -> bet * 2
    otherwise           -> 0
    """
    distinct = len(set(reels))
    if distinct == 1:
        return bet * 50 if reels[0] == "SEVEN" else bet * 10
    if distinct == 2:
        return bet * 2
    return 0


def parse_bet(text: str, balance: int) -> int | None:
    """Turn what the user typed into a bet. Return an int, or None if the bet is invalid.

    Valid bets are whole numbers from 1 up to the current balance. Ignore surrounding spaces.
    parse_bet("10", 100) == 10;  parse_bet("0", 100) is None;  parse_bet("abc", 100) is None;
    parse_bet("500", 100) is None
    """
    try:
        bet = int(text.strip())
    except ValueError:
        return None
    return bet if 1 <= bet <= balance else None


def main() -> None:
    seed = os.environ.get("SLOTS_SEED")
    rng = random.Random(int(seed)) if seed else random.Random()
    balance = STARTING_BALANCE
    print(f"Welcome to the slots! You have {balance} coins. Type q to quit.")
    while balance > 0:
        try:
            text = input(f"Bet (1-{balance}): ")
        except EOFError:
            break
        if text.strip().lower() == "q":
            break
        bet = parse_bet(text, balance)
        if bet is None:
            print("Invalid bet")
            continue
        balance -= bet
        reels = spin(rng)
        won = payout(reels, bet)
        balance += won
        print(" | ".join(reels), f"-> won {won}" if won else "-> no luck", f"(balance {balance})")
    if balance == 0:
        print("Out of money!")
    print(f"Final balance: {balance}")


if __name__ == "__main__":
    main()
