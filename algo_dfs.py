"""
algo_dfs.py  -  DFS (Depth-First Search).
See common.py for the map numbers and the result format.
"""
import time

from common import neighbors, make_result


def dfs(grid, start, goal):
    """Stack (LIFO). Dives deep first -> finds A path, usually long and expensive."""
    t0 = time.perf_counter()
    parent = {}
    visited = set()
    stack = [(start, None)]
    explored = []
    while stack:
        node, par = stack.pop()
        if node in visited:
            continue
        visited.add(node)
        parent[node] = par
        explored.append(node)
        if node == goal:
            break
        for nb, _ in neighbors(grid, node):
            if nb not in visited:
                stack.append((nb, node))
    return make_result("DFS", grid, goal, parent, explored, len(explored), t0)
