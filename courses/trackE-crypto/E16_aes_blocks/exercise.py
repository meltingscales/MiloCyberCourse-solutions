"""E16: AES, one block after the other (ECB), and how to spot it.

Three functions. Run the file to try them:  py exercise.py
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))   # aes_block.py is in the folder above this one

from aes_block import decrypt_block


def ecb_decrypt(data: bytes, key: bytes) -> bytes:
    """Decrypt every block of 16 bytes by itself, and put the results together.

    key has 16 bytes, and the length of data is a multiple of 16 (it can be 0).
    """
    result = b""
    for start in range(0, len(data), 16):
        result += decrypt_block(data[start:start + 16], key)
    return result


def count_repeats(data: bytes) -> int:
    """Cut data into blocks of 16 bytes. How many blocks have been there before?

        The blocks  A B A C A   ->  2
        The blocks  A B C       ->  0
    """
    pieces = []
    for start in range(0, len(data), 16):
        pieces.append(data[start:start + 16])
    return len(pieces) - len(set(pieces))


def find_ecb(messages: list[bytes]) -> int | None:
    """messages is a list of bytes. Give back the number of the first message with a repeated block (the first message is 1).

    If there is none, give back None.
    """
    number = 0
    for message in messages:
        number += 1
        if count_repeats(message) > 0:
            return number
    return None


def main() -> None:
    with open("letter.hex", encoding="utf-8") as file:
        letter = bytes.fromhex(file.read())
    print(ecb_decrypt(letter, b"tulips in spring"))
    print(count_repeats(b"0123456789abcdef" * 3))
    messages = []
    with open("messages.txt", encoding="utf-8") as file:
        for line in file:
            messages.append(bytes.fromhex(line))
    print("this one uses ECB: message", find_ecb(messages))


if __name__ == "__main__":
    main()
