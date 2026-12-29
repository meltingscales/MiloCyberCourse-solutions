"""E17: padding, and decrypting CBC.

Three functions. Run the file to try them:  py exercise.py
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))   # toolbox.py and aes_block.py are in the folder above this one

from aes_block import decrypt_block
from toolbox import xor


def pad(data: bytes) -> bytes:
    """Fill up the last block, so that the length is a multiple of 16. Each new byte is the number of bytes that you add.

        pad(b"yellow taxi")        ->  b"yellow taxi", and behind it 5 bytes with the value 5
        pad(b"sixteen letters!")   ->  b"sixteen letters!", and behind it 16 bytes with the value 16
    """
    missing = 16 - len(data) % 16
    return data + bytes([missing]) * missing


def unpad(data: bytes) -> bytes:
    """Take the padding away again. raise ValueError("wrong padding") if data can't be the result of pad:

        * its length is 0, or no multiple of 16
        * the last byte is 0, or more than 16
        * the last byte is 5 (for example), but not all of the last 5 bytes are 5
    """
    if len(data) == 0 or len(data) % 16 != 0:
        raise ValueError("wrong padding")
    count = data[-1]
    if count < 1 or count > 16:
        raise ValueError("wrong padding")
    if data[-count:] != bytes([count]) * count:
        raise ValueError("wrong padding")
    return data[:-count]


def cbc_decrypt(data: bytes, key: bytes, start: bytes) -> bytes:
    """Decrypt data (its length is a multiple of 16), and take the padding away.

    start is the start value: 16 bytes that take the place of "the encrypted block before the first one".
    """
    before = start
    result = b""
    for place in range(0, len(data), 16):
        block = data[place:place + 16]
        result += xor(decrypt_block(block, key), before)
        before = block
    return unpad(result)


def main() -> None:
    print(pad(b"yellow taxi"))
    print(unpad(pad(b"yellow taxi")))
    with open("report.hex", encoding="utf-8") as file:
        message = bytes.fromhex(file.read())
    # The start value isn't secret: it's sent along, in front of the message
    print(cbc_decrypt(message[16:], b"night shift 2026", message[:16]).decode("utf-8"))


if __name__ == "__main__":
    main()
