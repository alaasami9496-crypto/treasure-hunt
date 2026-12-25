"""
algo_ucs.py  -  UCS (Uniform-Cost Search).
See common.py for the map numbers and the result format.
"""
import heapq
import time

from common import neighbors, make_result


def ucs(grid, start, goal):
    """Priority queue ordered by g(n) = cost so far -> always OPTIMAL (cheapest)."""
    t0 = time.perf_counter()
    parent = {start: None}
    best_g = {start: 0}
    heap = [(0, start)]
    closed = set()
    explored = []
    while heap:
        g, node = heapq.heappop(heap)
        if node in closed:
            continue
        closed.add(node)
        explored.append(node)
        if node == goal:
            break
        for nb, step in neighbors(grid, node):
            new_g = g + step
            if nb not in best_g or new_g < best_g[nb]:
                best_g[nb] = new_g
                parent[nb] = node
                heapq.heappush(heap, (new_g, nb))
    return make_result("UCS", grid, goal, parent, explored, len(explored), t0)
