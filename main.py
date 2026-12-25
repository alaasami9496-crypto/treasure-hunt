"""
main.py  -  Treasure Hunt: the window (Tkinter).        Run:  python main.py

This file is the PANEL on the right: buttons, messages, results table, and "Play myself".
The map on the left (drawing + animation) is in board.py.

  * Click an algorithm -> watch it search (dots = visited cells, red line = the final path).
                          Greedy and A* write h(n) = distance to the treasure on every visited cell.
  * Compare all        -> runs all 7 algorithms and fills the results table.
  * Play myself        -> walk to the treasure yourself (arrow keys or W A S D).
  * New map            -> a new random map.
"""
import tkinter as tk
from tkinter import ttk

import algorithms as alg
from board import Board, BG, COLORS, VISITED, PATH, START, TREASURE

PANEL, BUTTON, ACCENT = "#1f2d3d", "#2e4258", "#00bfa5"
LEGEND = [(COLORS[0], "black", "Grass (1)"), (COLORS[1], "black", "Mud (3)"), (COLORS[2], "black", "Water (5)"),
          (COLORS[3], "white", "Wall"), (VISITED, "white", "Visited"), (PATH, "white", "Path"),
          (START, "white", "Start"), (TREASURE, "black", "Treasure")]
KEYS = {"up": (-1, 0), "w": (-1, 0), "down": (1, 0), "s": (1, 0),
        "left": (0, -1), "a": (0, -1), "right": (0, 1), "d": (0, 1)}


class Game:
    def __init__(self, root):
        root.title("Treasure Hunt")
        root.configure(bg=BG)
        self.playing = False       # True while "Play myself" is on
        self.rows = {}             # algorithm name -> its result (shown in the table)

        self.board = Board(root)   # left: the map (board.py)
        self.board.canvas.grid(row=0, column=0, padx=14, pady=14, sticky="n")

        panel = tk.Frame(root, bg=PANEL, padx=16, pady=14)          # right: the panel
        panel.grid(row=0, column=1, sticky="nsew")
        tk.Label(panel, text="Treasure Hunt", font=("Arial", 17, "bold"), bg=PANEL, fg="white").pack(anchor="w", pady=(0, 10))

        buttons = tk.Frame(panel, bg=PANEL)                         # one button per algorithm
        buttons.pack(fill="x")
        for col in range(4):
            buttons.columnconfigure(col, weight=1, uniform="b")
        for i, name in enumerate(alg.ALGOS):
            command = lambda n=name: self.run(n)                    # n=name: each button keeps ITS name
            self.button(buttons, name, command).grid(row=i // 4, column=i % 4, sticky="ew", padx=2, pady=2)

        self.button(panel, "Compare all", self.compare_all, ACCENT).pack(fill="x", pady=(10, 2))
        self.button(panel, "Play myself", self.play).pack(fill="x", pady=2)
        self.button(panel, "New map", self.new_map).pack(fill="x", pady=2)

        self.info = tk.Label(panel, bg="white", fg="#37474f", anchor="nw", justify="left",
                             height=4, wraplength=330, padx=10, pady=8)
        self.info.pack(fill="x", pady=(12, 10))

        style = ttk.Style()                                         # the results table
        style.theme_use("clam")
        style.configure("Treeview.Heading", background="#37474f", foreground="white")
        columns = ("Algorithm", "Visited", "Steps", "Cost", "ms")
        self.table = ttk.Treeview(panel, columns=columns, show="headings", height=7, selectmode="none")
        for column in columns:
            self.table.heading(column, text=column)
            self.table.column(column, width=90 if column == "Algorithm" else 60, anchor="center")
        self.table.tag_configure("best", background="#c8e6c9")      # green row = the cheapest path
        self.table.pack(fill="x")

        legend = tk.Frame(panel, bg=PANEL)                          # what each color means
        legend.pack(fill="x", pady=(12, 0))
        for col in range(3):
            legend.columnconfigure(col, weight=1, uniform="l")
        for i, (color, text_color, text) in enumerate(LEGEND):
            tk.Label(legend, text=text, bg=color, fg=text_color, pady=3).grid(
                row=i // 3, column=i % 3, sticky="ew", padx=2, pady=2)

        root.bind("<Key>", self.on_key)
        self.say("Pick an algorithm!")

    # ---------------------------------------------------------------- small helpers
    def button(self, parent, text, command, color=BUTTON):
        """A flat button. (A Label that reacts to a click looks the same on every computer.)"""
        label = tk.Label(parent, text=text, bg=color, fg="white", pady=7, cursor="hand2", font=("Arial", 10, "bold"))
        label.bind("<Button-1>", lambda event: command())
        return label

    def say(self, text):
        self.info.config(text=text)

    def stop(self):
        """Every action starts by stopping the previous one."""
        self.board.stop()
        self.playing = False

    def new_map(self):
        self.stop()
        self.board.new_map()
        self.rows.clear()
        self.show_table()
        self.say("New map. Pick an algorithm!")

    # ---------------------------------------------------------------- the algorithms
    def run(self, name):
        """Run one of the 7 search algorithms and animate it."""
        self.stop()
        b = self.board
        res = alg.ALGOS[name](b.terrain, b.start, b.goal)
        self.rows[name] = res
        self.show_table()
        if res["found"]:
            self.say(f"{name}: visited {res['visited']} nodes, path {len(res['path']) - 1} steps, "
                     f"cost {res['cost']}. {res['note']}")
        else:
            self.say(f"{name}: no path found. {res['note']}")
        b.show(res["path"], res["explored"], numbers=name in ("Greedy", "A*"))   # these two use h(n): show it

    def compare_all(self):
        self.stop()
        self.rows.clear()                                           # start the table again, in the usual order
        b = self.board
        for name, algorithm in alg.ALGOS.items():
            self.rows[name] = algorithm(b.terrain, b.start, b.goal)
        self.show_table()
        self.say("All 7 algorithms ran. The green rows have the cheapest path.")

    def show_table(self):
        self.table.delete(*self.table.get_children())
        best = min((r["cost"] for r in self.rows.values() if r["found"]), default=None)
        for name, r in self.rows.items():
            self.table.insert("", "end", tags=("best",) if r["found"] and r["cost"] == best else (),
                              values=(name, r["visited"], max(len(r["path"]) - 1, 0), r["cost"] if r["found"] else "-",
                                      f"{r['time_ms']:.1f}"))

    # ---------------------------------------------------------------- play yourself
    def play(self):
        self.stop()
        self.playing = True
        self.me, self.my_cost = self.board.start, 0
        self.board.draw_player(self.me)
        self.say("Your turn! Walk to the treasure with the arrow keys or W A S D. Try to pay as little as you can.")

    def on_key(self, event):
        move = KEYS.get(event.keysym.lower())
        if not (self.playing and move):
            return
        cell = (self.me[0] + move[0], self.me[1] + move[1])
        if not self.board.can_walk(cell):
            return                                                  # outside the map or a wall: stay
        self.me = cell
        self.my_cost += alg.COSTS[self.board.terrain[cell[0]][cell[1]]]
        self.board.draw_player(cell)
        if cell == self.board.goal:
            self.playing = False
            best = alg.ucs(self.board.terrain, self.board.start, self.board.goal)["cost"]
            self.say(f"You found the treasure! Your cost: {self.my_cost}. The best possible cost: {best}.")
        else:
            self.say(f"Your cost so far: {self.my_cost}")


if __name__ == "__main__":
    root = tk.Tk()
    Game(root)
    root.mainloop()
