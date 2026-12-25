"""
algo_astar.py  -  A* Search.
See common.py for the map numbers and the result format.
"""
import heapq
import time

from common import neighbors, manhattan, make_result


def astar(grid, start, goal):
    """Priority = f(n) = g(n) + h(n).
    Optimal with an admissible and consistent heuristic.
    Often (not always) visits fewer nodes than UCS."""
    t0 = time.perf_counter()
    parent = {start: None}
    best_g = {start: 0}
    heap = [(manhattan(start, goal), start)]
    closed = set()
    explored = []
    while heap:
        _, node = heapq.heappop(heap)
        if node in closed:
            continue
        closed.add(node)
        explored.append(node)
        if node == goal:
            break
        g = best_g[node]
        for nb, step in neighbors(grid, node):
            new_g = g + step
            if nb not in best_g or new_g < best_g[nb]:
                best_g[nb] = new_g
                parent[nb] = node
                heapq.heappush(heap, (new_g + manhattan(nb, goal), nb))
    return make_result("A*", grid, goal, parent, explored, len(explored), t0)
