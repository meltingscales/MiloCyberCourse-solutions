"""AES for one block, in plain Python, so that you can read what it does. For lessons E16 to E21.

    from aes_block import encrypt_block, decrypt_block

    encrypt_block(block, key)   16 bytes and a key of 16 bytes -> 16 encrypted bytes
    decrypt_block(block, key)   the way back

FOR LEARNING, NEVER FOR REAL SECRETS. It is correct (the course's tests compare it with the official examples), but slow,
and somebody who can measure its time could learn something about the key. Real programs use a well-tested library.

The steps are the ones you know from E8, with bigger tables:
    1. XOR with a round key
    2. ten rounds of: replace every byte (S-box), shuffle, mix the bytes of each column, XOR with the next round key
       (the last round doesn't mix)
"""

BLOCK = 16
ROUNDS = 10

# The S-box: byte 0x00 becomes 0x63, byte 0x01 becomes 0x7c, and so on (from the AES standard, FIPS 197)
SBOX = bytes.fromhex(
    "637c777bf26b6fc53001672bfed7ab76" "ca82c97dfa5947f0add4a2af9ca472c0"
    "b7fd9326363ff7cc34a5e5f171d83115" "04c723c31896059a071280e2eb27b275"
    "09832c1a1b6e5aa0523bd6b329e32f84" "53d100ed20fcb15b6acbbe394a4c58cf"
    "d0efaafb434d338545f9027f503c9fa8" "51a3408f929d38f5bcb6da2110fff3d2"
    "cd0c13ec5f974417c4a77e3d645d1973" "60814fdc222a908846eeb814de5e0bdb"
    "e0323a0a4906245cc2d3ac629195e479" "e7c8376d8dd54ea96c56f4ea657aae08"
    "ba78252e1ca6b4c6e8dd741f4bbd8b8a" "703eb5664803f60e613557b986c11d9e"
    "e1f8981169d98e949b1e87e9ce5528df" "8ca1890dbfe6426841992d0fb054bb16")

# The S-box backwards
BACK = bytearray(256)
for number in range(256):
    BACK[SBOX[number]] = number


def times(a: int, b: int) -> int:
    """Multiply two bytes the way AES does it: XOR in place of plus, and the result always stays one byte."""
    result = 0
    while b > 0:
        if b % 2 == 1:
            result = result ^ a
        a = a * 2
        if a > 255:
            a = a ^ 0x11B
        b = b // 2
    return result


# Mixing needs only a few multiplications, so we calculate them once and look them up
TIMES = {}
for factor in (1, 2, 3, 9, 11, 13, 14):
    TIMES[factor] = bytes([times(number, factor) for number in range(256)])

_round_keys = {}   # {key: its 11 round keys}, so that they're made only once


def round_keys(key: bytes) -> list[bytes]:
    """11 round keys of 16 bytes each, made from the key."""
    if key in _round_keys:
        return _round_keys[key]
    words = [key[0:4], key[4:8], key[8:12], key[12:16]]
    extra = 1
    while len(words) < 4 * (ROUNDS + 1):
        word = words[-1]
        if len(words) % 4 == 0:
            word = bytes([SBOX[word[1]] ^ extra, SBOX[word[2]], SBOX[word[3]], SBOX[word[0]]])
            extra = times(extra, 2)
        before = words[-4]
        words.append(bytes([before[i] ^ word[i] for i in range(4)]))
    keys = [b"".join(words[4 * n:4 * n + 4]) for n in range(ROUNDS + 1)]
    _round_keys[key] = keys
    return keys


def add_key(state: bytes | list[int], key: bytes) -> list[int]:
    return [a ^ b for a, b in zip(state, key)]


def mix(state: list[int], one: int, two: int, three: int, four: int) -> list[int]:
    """Mix each column of four bytes. The four numbers say how much of each byte goes in."""
    t1, t2, t3, t4 = TIMES[one], TIMES[two], TIMES[three], TIMES[four]
    mixed = []
    for start in (0, 4, 8, 12):
        a, b, c, d = state[start:start + 4]
        mixed += [t1[a] ^ t2[b] ^ t3[c] ^ t4[d],
                  t4[a] ^ t1[b] ^ t2[c] ^ t3[d],
                  t3[a] ^ t4[b] ^ t1[c] ^ t2[d],
                  t2[a] ^ t3[b] ^ t4[c] ^ t1[d]]
    return mixed


# The shuffle: which byte goes to place 0, 1, 2 ... (each row of the 4 by 4 square moves a different distance)
SHUFFLE = [(place + 4 * (place % 4)) % 16 for place in range(16)]
SHUFFLE_BACK = [(place - 4 * (place % 4)) % 16 for place in range(16)]


def check(block: bytes, key: bytes) -> None:
    if len(block) != BLOCK:
        raise ValueError(f"a block has 16 bytes, but this one has {len(block)}")
    if len(key) != BLOCK:
        raise ValueError(f"this key has {len(key)} bytes, but it needs 16")


def encrypt_block(block: bytes, key: bytes) -> bytes:
    """Encrypt 16 bytes with a key of 16 bytes."""
    check(block, key)
    keys = round_keys(bytes(key))
    state = add_key(block, keys[0])
    for number in range(1, ROUNDS + 1):
        state = [SBOX[state[place]] for place in SHUFFLE]
        if number < ROUNDS:
            state = mix(state, 2, 3, 1, 1)
        state = add_key(state, keys[number])
    return bytes(state)


def decrypt_block(block: bytes, key: bytes) -> bytes:
    """The same steps backwards."""
    check(block, key)
    keys = round_keys(bytes(key))
    state = list(block)
    for number in range(ROUNDS, 0, -1):
        state = add_key(state, keys[number])
        if number < ROUNDS:
            state = mix(state, 14, 11, 13, 9)
        state = [BACK[state[place]] for place in SHUFFLE_BACK]
    return bytes(add_key(state, keys[0]))


if __name__ == "__main__":
    secret = encrypt_block(b"one block of AES", b"sixteen letters!")
    print("encrypted:", secret.hex())
    print("and back: ", decrypt_block(secret, b"sixteen letters!"))
