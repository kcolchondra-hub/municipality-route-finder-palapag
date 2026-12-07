from collections import deque
import json
from pathlib import Path


def load_graph(filepath: str = "palapag_graph.json") -> tuple[str, dict[str, str], dict[str, list[str]]]:
    data = json.loads(Path(filepath).read_text(encoding="utf-8"))
    municipality = data.get("municipality", "Palapag, Northern Samar")
    nodes = data["nodes"]
    raw_edges = data["edges"]

    # Normalize adjacency list and ensure bidirectional links where listed
    adj: dict[str, list[str]] = {node_id: [] for node_id in nodes}
    for src, neighbors in raw_edges.items():
        if src not in adj:
            continue
        for dst in neighbors:
            if dst in adj and dst not in adj[src]:
                adj[src].append(dst)
            if dst in adj and src not in adj[dst]:
                adj[dst].append(src)

    return municipality, nodes, adj


def bfs_route(adj: dict[str, list[str]], start: str, goal: str) -> tuple[list[str] | None, int]:
    """Breadth-First Search: finds a valid route with the fewest edges."""
    if start == goal:
        return [start], 1

    visited = {start}
    queue = deque([[start]])
    nodes_explored = 0

    while queue:
        path = queue.popleft()
        current = path[-1]
        nodes_explored += 1

        for neighbor in adj.get(current, []):
            if neighbor not in visited:
                visited.add(neighbor)
                new_path = path + [neighbor]
                if neighbor == goal:
                    return new_path, nodes_explored
                queue.append(new_path)

    return None, nodes_explored


def dfs_route(adj: dict[str, list[str]], start: str, goal: str) -> tuple[list[str] | None, int]:
    """Depth-First Search: finds a valid route by exploring deep branches first."""
    visited: set[str] = set()
    nodes_explored = 0

    def _dfs(current: str, path: list[str]) -> list[str] | None:
        nonlocal nodes_explored
        visited.add(current)
        nodes_explored += 1

        if current == goal:
            return path

        for neighbor in adj.get(current, []):
            if neighbor not in visited:
                result = _dfs(neighbor, path + [neighbor])
                if result is not None:
                    return result
        return None

    route = _dfs(start, [start])
    return route, nodes_explored


def resolve_location(user_input: str, nodes: dict[str, str]) -> str | None:
    """Matches either a node ID (e.g., N01) or exact/case-insensitive location name."""
    cleaned = user_input.strip()
    upper = cleaned.upper()
    if upper in nodes:
        return upper

    lower = cleaned.lower()
    for node_id, label in nodes.items():
        if label.lower() == lower:
            return node_id
    return None


def display_locations(nodes: dict[str, str]) -> None:
    print("\nAvailable Locations in Palapag:")
    print("-" * 52)
    for node_id, label in nodes.items():
        print(f"  {node_id:<4} : {label}")
    print("-" * 52)


def format_route(route: list[str], nodes: dict[str, str]) -> str:
    return " -> ".join(f"{node_id} ({nodes[node_id]})" for node_id in route)


def run_cli() -> None:
    municipality, nodes, adj = load_graph()
    print(f"=== Municipality Route Finder: {municipality} ===")

    while True:
        display_locations(nodes)
        start_raw = input("Enter starting point (ID or exact name, or 'q' to quit): ").strip()
        if start_raw.lower() == "q":
            print("Exiting program.")
            break

        goal_raw = input("Enter destination (ID or exact name): ").strip()
        algo_choice = input("Choose an algorithm:\n  1. BFS (Fewest edges)\n  2. DFS (Depth-first valid route)\n> ").strip()

        start_id = resolve_location(start_raw, nodes)
        goal_id = resolve_location(goal_raw, nodes)

        if start_id is None:
            print(f"\n[Error] Unknown starting location: '{start_raw}'. Please select from the list above.")
            continue
        if goal_id is None:
            print(f"\n[Error] Unknown destination location: '{goal_raw}'. Please select from the list above.")
            continue

        if algo_choice == "1":
            algo_name = "BFS"
            route, explored = bfs_route(adj, start_id, goal_id)
        elif algo_choice == "2":
            algo_name = "DFS"
            route, explored = dfs_route(adj, start_id, goal_id)
        else:
            print("\n[Error] Invalid algorithm choice. Enter 1 for BFS or 2 for DFS.")
            continue

        print(f"\n--- Result ({algo_name}) ---")
        if route is None:
            print(f"No route exists between {start_id} ({nodes[start_id]}) and {goal_id} ({nodes[goal_id]}).")
            print(f"Nodes visited before concluding unreachable: {explored}")
        else:
            print("Route found:")
            print(format_route(route, nodes))
            print(f"Total hops (edges): {max(0, len(route) - 1)} | Nodes explored: {explored}")

        again = input("\nRun another search? (y/n): ").strip().lower()
        if again != "y":
            print("Goodbye!")
            break


if __name__ == "__main__":
    run_cli()
