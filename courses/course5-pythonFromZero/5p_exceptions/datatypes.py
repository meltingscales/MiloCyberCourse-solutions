"""5p: basic data types: int, float, str, bool, None, list, tuple, dict.

Implement each function. Run `py datatypes.py` to try them, then run the grader.
Everything you need is on the lesson's page: "The idea", part 4, and the section "Milestones".
"""


def type_name(value) -> str:
    return type(value).__name__


def to_number(text: str):
    try:
        return int(text)
    except ValueError:
        return float(text)


def word_counts(sentence: str) -> dict:
    counts = {}
    for word in sentence.lower().split():
        counts[word] = counts.get(word, 0) + 1
    return counts


def evens(numbers: list) -> list:
    return [n for n in numbers if n % 2 == 0]


def swap(pair: tuple) -> tuple:
    return (pair[1], pair[0])


def is_truthy(value) -> bool:
    return bool(value)


if __name__ == "__main__":
    print(type_name(3.0), to_number("42"), word_counts("a b A"), evens([1, 2, 3, 4]), swap((1, 2)), is_truthy([]))
