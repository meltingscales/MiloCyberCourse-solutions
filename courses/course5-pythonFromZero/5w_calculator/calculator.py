"""5w: a GUI calculator with tkinter.

The window and buttons are built for you. Each button calls self.press(key).
You implement:
  * calculate(a, op, b): the math
  * CalculatorApp.press(key): what happens when a button is pressed

It works like a cheap pocket calculator: it calculates LEFT TO RIGHT, with no operator precedence:
    2 + 3 * 4 =   shows 20   (because 2+3=5 happens as soon as * is pressed, then 5*4)

Exactly what the display (self.display, a tk.StringVar) should show:
  * digits / "." : append to the number being typed and show it ("1","2" -> "12"). Ignore a 2nd "." in a number.
  * "+", "-", "*", "/" : if there is already a stored number and an operator, calculate it first.
                         Show the stored number. The next digit starts a new number.
  * "=" : calculate and show the result. The result becomes the number being typed (so "+" can continue from it).
  * "C" : clear everything, show "0"
  * numbers are shown by format_number(): 15.0 -> "15", 2.25 -> "2.25"
  * dividing by zero shows "Error" and clears everything else
Run it:  py calculator.py
"""
import tkinter as tk


def format_number(x: float) -> str:
    """Given: 15.0 -> "15", 2.25 -> "2.25", 0.1+0.2 -> "0.3" """
    x = round(x, 10)
    return str(int(x)) if x == int(x) else str(x)


def calculate(a: float, op: str, b: float) -> float:
    """calculate(2, "+", 3) == 5. op is one of + - * /. Let division by zero raise ZeroDivisionError."""
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if op == "/":
        return a / b
    raise ValueError(f"unknown operator {op!r}")


class CalculatorApp:
    KEYS = ["7", "8", "9", "/", "4", "5", "6", "*", "1", "2", "3", "-", "0", ".", "=", "+"]

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        root.title("Calculator")
        self.display = tk.StringVar(value="0")
        tk.Label(root, textvariable=self.display, anchor="e", font=("Consolas", 20), width=14,
                 relief="sunken").grid(row=0, column=0, columnspan=4, padx=6, pady=6)
        for index, key in enumerate(self.KEYS):
            tk.Button(root, text=key, width=4, height=2, command=lambda k=key: self.press(k)).grid(
                row=1 + index // 4, column=index % 4, padx=2, pady=2)
        tk.Button(root, text="C", command=lambda: self.press("C")).grid(row=5, column=0, columnspan=4, sticky="we")

        self.current = ""    # the number being typed, as a string
        self.stored = None   # the number stored before an operator, as a float (or None)
        self.op = None       # the pending operator: "+", "-", "*", "/" (or None)

    def press(self, key: str) -> None:
        if key == "C":
            self._clear()
        elif key.isdigit() or key == ".":
            if key == "." and "." in self.current:
                return
            self.current += key
            self.display.set(self.current)
        elif key in "+-*/":
            try:
                if self.current:
                    number = float(self.current)
                    self.stored = number if self.stored is None or self.op is None else calculate(self.stored, self.op, number)
                    self.current = ""
            except ZeroDivisionError:
                self._error()
                return
            if self.stored is not None:
                self.op = key
                self.display.set(format_number(self.stored))
        elif key == "=":
            if self.stored is None or self.op is None or not self.current:
                return
            try:
                result = calculate(self.stored, self.op, float(self.current))
            except ZeroDivisionError:
                self._error()
                return
            self.stored, self.op = None, None
            self.current = format_number(result)
            self.display.set(self.current)

    def _clear(self) -> None:
        self.current, self.stored, self.op = "", None, None
        self.display.set("0")

    def _error(self) -> None:
        self._clear()
        self.display.set("Error")


if __name__ == "__main__":
    root = tk.Tk()
    CalculatorApp(root)
    root.mainloop()
