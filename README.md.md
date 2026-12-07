# Municipality Route Finder — Palapag, Northern Samar

## 1. Municipality & Modeled Area
- **Municipality:** Palapag, Northern Samar
- **Area Modeled:** Central Poblacion landmarks, public complexes, road junctions, coastal pier, school crossings, and footpaths (16 nodes total).
- **Assumptions:**
  - The road and walkway network is modeled as an **unweighted, undirected graph** using an adjacency list.
  - Every edge represents a valid passable street or footpath segment between two connected nodes.
  - Node `N16` (`Flooded / Blocked Outpost (Unreachable Test)`) is intentionally disconnected (`[]`) to demonstrate how the algorithms handle unreachable destinations.

## 2. How to Run the Application
1. Ensure Python 3.10+ is installed.
2. Keep `route_finder.py` and `palapag_graph.json` in the same folder.
3. Run the console application:
   ```bash
   python route_finder.py
   ```

## 3. Graph Representation & Algorithms
- **Graph Representation (`palapag_graph.json`):** Stored as JSON with a `nodes` dictionary (`ID -> Location Name`) and an `edges` adjacency list (`ID -> list of neighbor IDs`).
- **Breadth-First Search (`bfs_route`):** Uses a FIFO queue (`collections.deque`) to explore level-by-level, guaranteeing a valid route with the **fewest edges (hops)**.
- **Depth-First Search (`dfs_route`):** Explores deep along each branch before backtracking, returning a valid path without guaranteeing minimum hops.

## 4. Sample Program Output & Test Cases
### Test Case 1: Successful Route via BFS (`N01` to `N06`)
```text
Route found:
N01 (Municipality of Palapag (National Highway)) -> N04 (Town Plaza Junction) -> N05 (Rizal Street Corner) -> N06 (Coastal Pier / Seawall)
Total hops (edges): 3 | Nodes explored: 8
```

### Test Case 2: Successful Route via DFS (`N01` to `N06`)
```text
Route found:
N01 (Municipality of Palapag (National Highway)) -> N04 (Town Plaza Junction) -> N02 (Palapag People's Center Complex) -> N03 (Palapag Old Market) -> N05 (Rizal Street Corner) -> N06 (Coastal Pier / Seawall)
Total hops (edges): 5 | Nodes explored: 6
```

### Test Case 3: Unreachable Destination (`N01` to `N16`)
```text
No route exists between N01 (Municipality of Palapag (National Highway)) and N16 (Flooded / Blocked Outpost (Unreachable Test)).
Nodes visited before concluding unreachable: 15
```

### Test Case 4: Unknown Location Input
```text
[Error] Unknown starting location: 'Unknown Place'. Please select from the list above.
```

## 5. Team Contributions
| Member | Role | Contributions |
| :--- | :--- | :--- |
| Member 1 | Map & Graph Architect | Modeled Palapag landmarks/junctions in `palapag_graph.json` and verified graph connectivity. |
| Member 2 | BFS Algorithm Lead | Implemented custom Breadth-First Search (`bfs_route`) and shortest-hop verification. |
| Member 3 | DFS & CLI Interaction Lead | Implemented custom Depth-First Search (`dfs_route`), menu prompts, and location resolution. |
| Member 4 | QA & Documentation Lead | Tested edge cases (unreachable node `N16`, unknown inputs) and authored `README.md`. |
