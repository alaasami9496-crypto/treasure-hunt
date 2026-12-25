"""
algo_greedy.py  -  Greedy Best-First Search.
See common.py for the map numbers and the result format.
"""
import heapq
import time

from common import neighbors, manhattan, make_result


def greedy(grid, start, goal):
    """Priority = h(n) only (Manhattan distance to goal). Fast, but ignores cost -> NOT optimal."""
    t0 = time.perf_counter()
    parent = {start: None}
    heap = [(manhattan(start, goal), start)]
    explored = []
    while heap:
        _, node = heapq.heappop(heap)
        explored.append(node)
        if node == goal:
            break
        for nb, _ in neighbors(grid, node):
            if nb not in parent:          # each cell is added once, so no 'closed' set is needed
                parent[nb] = node
                heapq.heappush(heap, (manhattan(nb, goal), nb))
    return make_result("Greedy", grid, goal, parent, explored, len(explored), t0)
