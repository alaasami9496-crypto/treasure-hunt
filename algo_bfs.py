"""
algo_bfs.py  -  BFS (Breadth-First Search).
See common.py for the map numbers and the result format.
"""
from collections import deque
import time

from common import neighbors, make_result


def bfs(grid, start, goal):
    """Queue (FIFO). Explores level by level -> fewest STEPS, ignores terrain cost."""
    t0 = time.perf_counter()
    parent = {start: None}
    queue = deque([start])
    explored = []
    while queue:
        node = queue.popleft()
        explored.append(node)
        if node == goal:
            break
        for nb, _ in neighbors(grid, node):
            if nb not in parent:          # 'parent' doubles as the visited set
                parent[nb] = node
                queue.append(nb)
    return make_result("BFS", grid, goal, parent, explored, len(explored), t0)
