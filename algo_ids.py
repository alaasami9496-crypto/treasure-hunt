"""
algo_ids.py  -  IDS (Iterative Deepening Search).
See common.py for the map numbers and the result format.
"""
import time

from common import make_result
from algo_dls import dls


def ids(grid, start, goal):
    """Run DLS again and again with limit 0, 1, 2, ... until the goal is found.
    Gets BFS's 'fewest steps' with DFS's small memory, but repeats a lot of work."""
    t0 = time.perf_counter()
    total_visits = 0                  # visits counted over ALL iterations
    explored = {}                     # cell -> True; keeps the order of the first visit (for the animation)
    for limit in range(len(grid) * len(grid[0]) + 1):
        res = dls(grid, start, goal, limit)
        total_visits += res["visited"]
        explored.update(dict.fromkeys(res["explored"]))
        if res["found"]:
            path = res["path"]
            parent = dict(zip(path[1:], path))
            parent[start] = None
            note = f"IDS ran {limit + 1} iterations (depth limits 0..{limit}), re-visiting cells each time."
            return make_result("IDS", grid, goal, parent, list(explored), total_visits, t0, note)
    return make_result("IDS", grid, goal, {start: None}, list(explored), total_visits, t0)
