"""
algo_dls.py  -  DLS (Depth-Limited Search).
See common.py for the map numbers and the result format.
"""
import time

from common import neighbors, make_result

LIMIT = 60          # the deepest we are allowed to go (in steps from the start)


def dls(grid, start, goal, limit=LIMIT):
    """DFS with a depth limit: dive deep like DFS, but never go more than `limit` steps from the start.
    If the goal is deeper than the limit, DLS says 'not found' (that is its weakness).
    Trick: remember the shallowest depth we reached each cell, otherwise a grid makes the search explode."""
    t0 = time.perf_counter()
    best_depth = {}                   # cell -> shallowest depth we reached it
    explored = []                     # cells in the order they were first visited (for the animation)
    visits = 0
    path = []

    def dive(node, depth):
        nonlocal visits
        if node in best_depth and best_depth[node] <= depth:
            return False              # already reached it at the same/shallower depth
        if node not in best_depth:
            explored.append(node)     # the first time we ever see this cell (for the animation)
        best_depth[node] = depth
        visits += 1
        path.append(node)
        if node == goal:
            return True
        if depth < limit:             # the limit: below this depth we stop diving
            for nb, _ in neighbors(grid, node):
                if dive(nb, depth + 1):
                    return True
        path.pop()
        return False

    if dive(start, 0):
        parent = {path[0]: None}
        for a, b in zip(path, path[1:]):
            parent[b] = a
        note = f"DLS with depth limit {limit}."
    else:
        parent = {start: None}
        note = f"DLS found no path within the depth limit {limit}. The treasure may be deeper than that."
    return make_result("DLS", grid, goal, parent, explored, visits, t0, note)
