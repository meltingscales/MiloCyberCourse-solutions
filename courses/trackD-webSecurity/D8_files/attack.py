"""D8, part 1: climb out of the folder, on the handbook in vulnerable.py. Only this practice app, on your own computer.

These are the folders that the app works with:

    handbook/   welcome.txt  menu.txt  forms/holiday.txt       everybody may read these
    private/    salaries.txt                                   nobody may read this
    uploads/                                                   the pictures land here

Try it:  py web_lab.py D8 attack
"""
from web_lab import Browser

# 1. Which name shows you salaries.txt?
PAGE_NAME = "../private/salaries.txt"

# 2. Now you send a "picture". Which name does it need, so that it replaces welcome.txt?
UPLOAD_NAME = "../handbook/welcome.txt"


def run(browser: Browser) -> None:
    print(browser.get("/page", name=PAGE_NAME)["text"])
    browser.upload("/upload", "photo", UPLOAD_NAME, "Kim was here\n")
    print(browser.get("/")["text"])
