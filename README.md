Treasure Hunt — AI Search Algorithms

Overview

Treasure Hunt is a Python-based interactive game that demonstrates and compares seven Artificial Intelligence search algorithms in a weighted grid environment.

The player and AI algorithms navigate a randomly generated map to find a hidden treasure while avoiding obstacles and considering different terrain movement costs.

The project provides a visual representation of the search process and a performance comparison between the implemented algorithms.

Features

- Randomly generated 20 × 20 grid maps.
- Different terrain types with different movement costs.
- Seven implemented AI search algorithms.
- Visual animation of explored cells and final paths.
- Interactive manual gameplay using keyboard controls.
- Comparison of algorithm performance through a results table.
- Execution time, visited nodes, path length, and path cost measurements.

Environment

The map contains four terrain types:

Terrain| Movement Cost
Grass| 1
Mud| 3
Water| 5
Wall| Blocked

The start and treasure positions are generated randomly, and the map generator ensures that the treasure is reachable.

Implemented Algorithms

1. Breadth-First Search (BFS)
2. Depth-First Search (DFS)
3. Depth-Limited Search (DLS)
4. Uniform-Cost Search (UCS)
5. Iterative Deepening Search (IDS)
6. Greedy Best-First Search
7. A* Search

A* uses the evaluation function:

f(n) = g(n) + h(n)

Where:

- "g(n)" represents the actual cost from the start node.
- "h(n)" represents the estimated distance to the goal using Manhattan distance.

Performance Comparison

The application provides a comparison table containing:

- Visited: Number of explored nodes.
- Steps: Number of moves in the final path.
- Cost: Total movement cost of the path.
- Time (ms): Algorithm execution time.

The comparison helps illustrate the differences between uninformed and informed search strategies.

Project Structure

Treasure-Hunt/
│
├── main.py
├── board.py
├── common.py
├── algorithms.py
│
├── algo_bfs.py
├── algo_dfs.py
├── algo_dls.py
├── algo_ucs.py
├── algo_ids.py
├── algo_greedy.py
├── algo_astar.py
│
├── tests.py
├── README.md
├── .gitignore
│
├── screenshots/
│
└── demo/
    └── demo.mp4

Requirements

- Python 3.x
- Tkinter (included with most standard Python installations)

No external Python packages are required if Tkinter is available.

How to Run

Clone the repository:

git clone https://github.com/YOUR-USERNAME/Treasure-Hunt.git

Navigate to the project folder:

cd Treasure-Hunt

Run the application:

python main.py

Run the tests:

python tests.py

How to Play

- Select any search algorithm to visualize its search process.
- Use Compare All to run all seven algorithms and compare their results.
- Use Play Myself to navigate manually using the arrow keys or W, A, S, D.
- Use New Map to generate another random map.

Technologies

- Python
- Tkinter
- Object-Oriented Programming
- Artificial Intelligence
- Search Algorithms
- Data Structures

---

Project: Treasure Hunt
Category: Artificial Intelligence — Search Algorithms
