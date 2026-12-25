"""
common.py  -  what ALL the algorithms share: the map numbers, helper functions, and the result format.

Map cells (numbers inside the grid):
    0 = grass  (cost 1)
    1 = mud    (cost 3)
    2 = water  (cost 5)
    3 = wall   (can't enter)

Every algorithm has the SAME signature:
    algo(grid, start, goal) -> dict with:
        name      : algorithm name
        found     : True/False
        path      : list of (row, col) from start to goal
        cost      : total terrain cost of the path
        explored  : cells in the order they were FIRST visited (used for the animation)
        visited   : number of nodes processed (checked) during the search.
                    For IDS it also counts repeats across ALL iterations.
        note      : optional extra text shown in the GUI (used by IDS and DLS)
        time_ms   : running time
"""
import time

WALL = 3
COSTS = {0: 1, 1: 3, 2: 5}
MIN_COST = min(COSTS.values())  # cheapest step on the map -> keeps the heuristic admissible


# ----------------------------------------------------------------- helpers
def neighbors(grid, pos):
    """Yield (neighbor, step_cost) for the 4 directions, skipping walls/outside."""
    r, c = pos
    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        nr, nc = r + dr, c + dc
        if 0 <= nr < len(grid) and 0 <= nc < len(grid[0]) and grid[nr][nc] != WALL:
            yield (nr, nc), COSTS[grid[nr][nc]]


def manhattan(a, b):
    """Heuristic h(n). Admissible: every step costs >= MIN_COST, so
    real cost to goal >= (number of steps) * MIN_COST >= Manhattan * MIN_COST."""
    return (abs(a[0] - b[0]) + abs(a[1] - b[1])) * MIN_COST


def path_cost(grid, path):
    """Cost of a path = sum of the cost of every cell we ENTER (start is free)."""
    return sum(COSTS[grid[r][c]] for r, c in path[1:])


def rebuild_path(parent, goal):
    """Follow parent pointers backwards from goal to start, then reverse."""
    path, node = [], goal
    while node is not None:
        path.append(node)
        node = parent[node]
    return path[::-1]


def make_result(name, grid, goal, parent, explored, visited, t0, note=""):
    found = goal in parent
    path = rebuild_path(parent, goal) if found else []
    return {
        "name": name,
        "found": found,
        "path": path,
        "cost": path_cost(grid, path) if found else None,
        "explored": explored,
        "visited": visited,
        "note": note,
        "time_ms": (time.perf_counter() - t0) * 1000,
    }
