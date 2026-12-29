"""E19: change an encrypted message without the key, and then make that impossible.

A message is the start value (16 bytes) and then the CBC blocks, as in E17.
Four functions. Run the file to try them:  py exercise.py
"""
import hashlib
import hmac

from door import SEAL_KEY, level_on, make_card


def change(message: bytes, place: int, old: bytes, new: bytes) -> bytes:
    """Change the text inside an encrypted message. At this place of the TEXT (the first letter is 0) there is old. It should become new.
    old and new are bytes with the same length. Give back the changed message (bytes).

    For the text at place p, change the byte p of the message: that's one block earlier, because the start value is in front.
    New value of each byte = its old value XOR the old letter XOR the new letter.
    """
    numbers = list(message)
    for i in range(len(old)):
        numbers[place + i] = numbers[place + i] ^ old[i] ^ new[i]
    return bytes(numbers)


def upgrade(card: bytes) -> bytes:
    """The text on every card starts with   level=guest;   Give back a card with   level=admin;"""
    return change(card, 6, b"guest", b"admin")


def seal(message: bytes, seal_key: bytes) -> bytes:
    """Give back the message, and behind it its seal: the HMAC-SHA-256 of the message with seal_key (32 bytes)."""
    return message + hmac.new(seal_key, message, hashlib.sha256).digest()


def open_sealed(sealed: bytes, seal_key: bytes) -> bytes:
    """sealed is what seal gave back. If the seal is right, give back the message without its seal.
    If not (or if it's too short to have a seal), raise ValueError("this message was changed").
    """
    message = sealed[:-32]
    right = hmac.new(seal_key, message, hashlib.sha256).digest()
    if len(sealed) < 32 or not hmac.compare_digest(sealed[-32:], right):
        raise ValueError("this message was changed")
    return message


def main() -> None:
    card = make_card("Milo")
    print("the door reads:", level_on(card))
    print("and now:       ", level_on(upgrade(card)))

    sealed = seal(card, SEAL_KEY)
    print("with a seal:   ", level_on(open_sealed(sealed, SEAL_KEY)))
    try:
        open_sealed(upgrade(sealed), SEAL_KEY)
        print("the changed card got through!")
    except ValueError as error:
        print("the changed card:", error)


if __name__ == "__main__":
    main()
