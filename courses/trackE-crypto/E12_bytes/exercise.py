"""E12: bytes, hex and Base64.

Three small functions. Run the file to try them:  py exercise.py
The grader calls them with other values too.
"""
import base64


def numbers_of(text: str) -> list[int]:
    """Give back a list with the number of every byte of the text (as UTF-8).

        numbers_of("Hi")   ->  [72, 105]
        numbers_of("né")   ->  [110, 195, 169]     (é needs two bytes)
        numbers_of("")     ->  []
    """
    return list(text.encode("utf-8"))


def hex_to_base64(hex_text: str) -> str:
    """Give back the same bytes, written in Base64. The result is a normal text (a string), not bytes.

        hex_to_base64("486579")    ->  "SGV5"
        hex_to_base64("48 65 79")  ->  "SGV5"
    """
    data = bytes.fromhex(hex_text)
    encoded = base64.b64encode(data)
    return encoded.decode("ascii")


def open_base64(encoded: str) -> str:
    """encoded is a string in Base64. Give back the text that's in it (as UTF-8).

        open_base64("SGV5")  ->  "Hey"
    """
    data = base64.b64decode(encoded)
    return data.decode("utf-8")


def main() -> None:
    print(numbers_of("né"))
    print(hex_to_base64("486579"))
    with open("note.txt", encoding="utf-8") as file:
        note = file.read()
    print("the note says:", open_base64(note))


if __name__ == "__main__":
    main()
