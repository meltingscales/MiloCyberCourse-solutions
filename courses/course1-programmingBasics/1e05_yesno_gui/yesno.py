"""1e0.5: your first GUI, with tkinter (comes with Python).

A window with a question, a "Yes" button and a "No" button.
  * clicking Yes changes the label's text to exactly:  Awesome!
  * clicking No closes the window

Run it:  python yesno.py
Reading: https://docs.python.org/3/library/tkinter.html  and  https://tkdocs.com/tutorial/
"""
import tkinter as tk


class YesNoApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        root.title("Yes or No?")
        self.label = tk.Label(root, text="Do you like cyber security?", font=("Arial", 14))
        self.label.pack(padx=20, pady=10)

        self.yes_button = tk.Button(root, text="Yes", width=8, command=self.on_yes)
        self.yes_button.pack(side="left", padx=20, pady=10)
        self.no_button = tk.Button(root, text="No", width=8, command=self.on_no)
        self.no_button.pack(side="right", padx=20, pady=10)

    def on_yes(self):
        self.label.config(text="Awesome!")

    def on_no(self):
        self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    YesNoApp(root)
    root.mainloop()
