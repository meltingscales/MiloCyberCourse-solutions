"""E13: XOR in Python, with a short key that repeats, and how to get the key back.

Three small functions. Run the file to try them:  py exercise.py
The grader calls them with other values too.
"""


def xor_bytes(a: bytes, b: bytes) -> bytes:
    """a and b are bytes with the same length. Give back the bytes that you get from a XOR b.

        xor_bytes(b"cat", b"dog")   ->  the bytes 7, 14, 19     (in hex: 070e13)
        xor_bytes(b"", b"")         ->  b""
    """
    result = []
    for i in range(len(a)):
        result.append(a[i] ^ b[i])
    return bytes(result)


def repeat_key(data: bytes, key: bytes) -> bytes:
    """XOR data with a key that starts again when it's used up. key has at least one byte.

        repeat_key(b"HELLO", b"ab")  ->  the bytes 41, 39, 45, 46, 46     (in hex: 29272d2e2e)
    """
    result = []
    for i in range(len(data)):
        result.append(data[i] ^ key[i % len(key)])
    return bytes(result)


def find_key(encrypted: bytes, known_start: bytes, key_length: int) -> bytes:
    """You know how the message starts, and how long the key is. Give back the key.

    known_start has at least key_length bytes.

        find_key(bytes.fromhex("29272d2e2e"), b"HELL", 2)  ->  b"ab"
    """
    return xor_bytes(encrypted[:key_length], known_start[:key_length])


def main() -> None:
    print(xor_bytes(b"cat", b"dog").hex())
    print(repeat_key(b"HELLO", b"ab").hex())
    with open("letter.hex", encoding="utf-8") as file:
        letter = bytes.fromhex(file.read())
    key = find_key(letter, b"Dear colleague", 6)
    print("the key:", key)
    print(repeat_key(letter, key).decode("utf-8"))


if __name__ == "__main__":
    main()
