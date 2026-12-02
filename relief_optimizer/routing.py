from typing import Dict, List, Tuple
from .graph import WeightedGraph
from .models import PathResult


def nearest_neighbor_route(
    graph: WeightedGraph,
    start: str,
    destinations: List[str],
):
    """Nearest-neighbor approximation for a delivery/relief tour.

    At every step, choose the nearest unvisited destination according
    to Dijkstra's shortest-path distance.

    This is a heuristic for TSP and does not guarantee an optimal route.
    """
    remaining = set(destinations)
    route = [start]
    total_distance = 0.0
    paths: Dict[Tuple[str, str], PathResult] = {}
    current = start

    while remaining:
        best_node = None
        best_path = None

        for node in sorted(remaining):
            candidate = graph.shortest_path(current, node)
            paths[(current, node)] = candidate

            if best_path is None or candidate.distance < best_path.distance:
                best_node = node
                best_path = candidate

        if best_node is None or best_path is None or not best_path.path:
            raise ValueError(f"No reachable destination from {current}.")

        total_distance += best_path.distance
        route.append(best_node)
        current = best_node
        remaining.remove(best_node)

    back = graph.shortest_path(current, start)
    paths[(current, start)] = back

    if back.path:
        total_distance += back.distance
        route.append(start)

    return route, total_distance, paths
