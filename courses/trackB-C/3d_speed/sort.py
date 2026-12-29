"""3d: FREEBIE, the Python version of sort.c. Your C program must print the SAME line.

    python sort.py 1000000          # uses Python's built-in sorted() (which is itself written in C!)
    python sort.py 1000000 --pure   # uses a merge sort written in pure Python. Feel the pain.

Compare with:   time ./sort 1000000
"""
import sys
import time


def generate(n: int) -> list[int]:
    x = 42
    numbers = []
    for _ in range(n):
        x = (1103515245 * x + 12345) % 2147483648
        numbers.append(x % 1000000)
    return numbers


def merge_sort(a: list[int]) -> list[int]:
    if len(a) <= 1:
        return a
    mid = len(a) // 2
    left, right = merge_sort(a[:mid]), merge_sort(a[mid:])
    out, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            out.append(left[i]); i += 1
        else:
            out.append(right[j]); j += 1
    out.extend(left[i:]); out.extend(right[j:])
    return out


def main() -> None:
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 1000000
    start = time.perf_counter()
    numbers = generate(n)
    numbers = merge_sort(numbers) if "--pure" in sys.argv else sorted(numbers)
    checksum = sum((i + 1) * v for i, v in enumerate(numbers)) % 1000000007
    print(f"n={n} min={numbers[0]} median={numbers[n // 2]} max={numbers[-1]} checksum={checksum}")
    print(f"python took {time.perf_counter() - start:.3f}s", file=sys.stderr)


if __name__ == "__main__":
    main()
