"""
board.py  -  the MAP part of the window (Tkinter).

It makes the random map, draws it, and animates what the algorithms do on it
(dots = visited cells, red line = the final path). It has no buttons and no table:
main.py tells it what to show, using only these calls:

    board.new_map()                        a new random map
    board.show(path, explored, numbers)    animate a search result
    board.draw_player(cell)                the pink dot of "Play myself"
    board.can_walk(cell)                   is this cell inside the map and not a wall?
    board.stop()                           cancel the animation and clear what was drawn on top
"""
import random
import tkinter as tk

import algorithms as alg

N = 20            # the map is N x N cells
CELL = 32         # one cell is 32 x 32 pixels
BATCH = 8         # how many visited cells we draw every 15 ms (higher = faster animation)

COLORS = {0: "#c5e1a5", 1: "#dfb878", 2: "#81c4ee", 3: "#455a64"}   # grass, mud, water, wall
VISITED, PATH, START, TREASURE = "#7e57c2", "#ff1744", "#00c853", "#ffc400"
BG = "#eef2ea"


def generate_map():
    """A random map: patches of mud and water, random walls. Tries again until the treasure is reachable."""
    while True:
        grid = [[0] * N for _ in range(N)]
        for terrain, patches in ((1, 8), (2, 6)):                  # 8 patches of mud, 6 of water
            for _ in range(patches):
                h, w = random.randint(2, 5), random.randint(2, 5)
                r0, c0 = random.randint(0, N - h), random.randint(0, N - w)
                for r in range(r0, r0 + h):
                    for c in range(c0, c0 + w):
                        grid[r][c] = terrain
        for r in range(N):
            for c in range(N):
                if random.random() < 0.18:                          # 18% of the cells are walls
                    grid[r][c] = 3
        start = (random.randint(0, 3), random.randint(0, 3))        # start: top-left corner
        goal = (random.randint(N - 4, N - 1), random.randint(N - 4, N - 1))   # treasure: bottom-right
        grid[start[0]][start[1]] = grid[goal[0]][goal[1]] = 0
        if alg.bfs(grid, start, goal)["found"]:                     # make sure a path exists
            return grid, start, goal


class Board:
    def __init__(self, parent):
        self.canvas = tk.Canvas(parent, width=N * CELL, height=N * CELL, bg=BG, highlightthickness=0)
        self.job = None            # the next animation step (kept so we can cancel it)
        self.new_map()

    # ---------------------------------------------------------------- the map
    def new_map(self):
        self.stop()
        self.terrain, self.start, self.goal = generate_map()
        self.canvas.delete("all")
        for r in range(N):
            for c in range(N):
                self.canvas.create_rectangle(c * CELL, r * CELL, (c + 1) * CELL, (r + 1) * CELL,
                                             fill=COLORS[self.terrain[r][c]], outline=BG)
        self.marker(self.start, "S", START, "white")
        self.marker(self.goal, "\u2605", TREASURE, "#212121")

    def can_walk(self, cell):
        r, c = cell
        return 0 <= r < N and 0 <= c < N and self.terrain[r][c] != alg.WALL

    def center(self, cell):
        """The pixel position of the middle of a cell (row, col)."""
        return cell[1] * CELL + CELL // 2, cell[0] * CELL + CELL // 2

    def marker(self, cell, label, color, text_color, tags="marker"):
        """A big colored circle with a letter inside: the start and the treasures."""
        x, y = self.center(cell)
        self.canvas.create_oval(x - 15, y - 15, x + 15, y + 15, fill=color, outline="white", width=3, tags=tags)
        self.canvas.create_text(x, y, text=label, font=("Arial", 14, "bold"), fill=text_color, tags=tags)

    def stop(self):
        """Cancel the running animation and wipe everything drawn on top of the map."""
        if self.job:
            self.canvas.after_cancel(self.job)
            self.job = None
        self.canvas.delete("overlay", "player")

    def draw_player(self, cell):
        x, y = self.center(cell)
        self.canvas.delete("player")
        self.canvas.create_oval(x - 9, y - 9, x + 9, y + 9, fill="#e91e63", outline="white", width=2, tags="player")

    # ---------------------------------------------------------------- animation
    def dot(self, cell):
        x, y = self.center(cell)
        self.canvas.create_oval(x - 4, y - 4, x + 4, y + 4, fill=VISITED, outline="", tags="overlay")

    def number(self, cell):
        """Write h(n) = the distance to the treasure on a cell (used by Greedy and A*)."""
        x, y = self.center(cell)
        self.canvas.create_text(x, y, text=alg.manhattan(cell, self.goal), fill="#4527a0", font=("Arial", 9, "bold"),
                                tags=("overlay", "marker"))

    def line(self, a, b):
        (x1, y1), (x2, y2) = self.center(a), self.center(b)
        self.canvas.create_line(x1, y1, x2, y2, fill=PATH, width=5, capstyle="round", tags="overlay")

    def show(self, path, explored, numbers=False):
        """Watch the search: first the visited cells (dots, or h(n) numbers), then the final red path."""
        cells = [c for c in explored if c not in (self.start, self.goal)]
        steps = [(self.number if numbers else self.dot, (c,)) for c in cells]
        steps += [(self.line, (a, b)) for a, b in zip(path, path[1:])]
        self.animate(steps)

    def animate(self, steps):
        """Do a few steps, then call ourselves again 15 ms later. That is how we WATCH the search."""
        if not steps:
            self.job = None
            return
        batch = 2 if steps[0][0] == self.line else BATCH            # the final path is drawn slower
        for draw, cells in steps[:batch]:
            draw(*cells)
        self.canvas.tag_raise("marker")                             # keep S, the treasure and numbers on top
        self.job = self.canvas.after(15, lambda: self.animate(steps[batch:]))
