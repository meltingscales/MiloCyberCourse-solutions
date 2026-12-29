"""6g: FREEBIE: the Snake window. Arrow keys to steer, R to restart. Run:  python play_snake.py"""
import tkinter as tk

from snake import SnakeGame

CELL = 24
TICK_MS = 120


class SnakeWindow:
    def __init__(self, root: tk.Tk, width: int = 20, height: int = 15) -> None:
        self.root, self.width, self.height = root, width, height
        root.title("Snake")
        self.canvas = tk.Canvas(root, width=width * CELL, height=height * CELL, bg="#111")
        self.canvas.pack()
        self.label = tk.Label(root, font=("Consolas", 14))
        self.label.pack()
        keys = {"<Up>": "up", "<Down>": "down", "<Left>": "left", "<Right>": "right"}
        for key, direction in keys.items():
            root.bind(key, lambda _e, d=direction: self.game.turn(d))
        root.bind("r", lambda _e: self.restart())
        self.restart()
        self.tick()

    def restart(self) -> None:
        self.game = SnakeGame(self.width, self.height)

    def tick(self) -> None:
        self.game.step()
        self.draw()
        self.root.after(TICK_MS, self.tick)

    def draw(self) -> None:
        c = self.canvas
        c.delete("all")
        if self.game.food:
            fx, fy = self.game.food
            c.create_oval(fx * CELL + 4, fy * CELL + 4, (fx + 1) * CELL - 4, (fy + 1) * CELL - 4, fill="#e33")
        for i, (x, y) in enumerate(self.game.body):
            c.create_rectangle(x * CELL + 1, y * CELL + 1, (x + 1) * CELL - 1, (y + 1) * CELL - 1,
                               fill="#7f7" if i == 0 else "#3a3", outline="")
        status = "GAME OVER - press R" if self.game.game_over else ""
        self.label.config(text=f"Score: {self.game.score}   {status}")


if __name__ == "__main__":
    root = tk.Tk()
    SnakeWindow(root)
    root.mainloop()
