"""
algorithms.py  -  puts the 7 algorithms together. Each one lives in its own file:

    algo_bfs.py   BFS      algo_dfs.py     DFS      algo_dls.py   DLS      algo_ucs.py  UCS
    algo_ids.py   IDS      algo_greedy.py  Greedy   algo_astar.py A*

    common.py        what they ALL share (map numbers, helper functions, the result format)

The window (main.py, board.py) and tests.py only talk to this file.
"""
from common import WALL, COSTS, manhattan, path_cost      # re-exported: other files write alg.WALL, alg.COSTS ...
from algo_bfs import bfs
from algo_dfs import dfs
from algo_dls import dls
from algo_ucs import ucs
from algo_ids import ids
from algo_greedy import greedy
from algo_astar import astar

ALGOS = {
    "BFS": bfs,
    "DFS": dfs,
    "DLS": dls,
    "UCS": ucs,
    "IDS": ids,
    "Greedy": greedy,
    "A*": astar,
}
