import heapq
import math
from typing import Dict, List, Tuple
from .models import PathResult


class WeightedGraph:
    """Undirected road network represented with an adjacency list."""

    def __init__(self):
        self.adj: Dict[str, List[Tuple[str, float]]] = {}

    def add_edge(self, u: str, v: str, distance: float):
        if distance < 0:
            raise ValueError("Dijkstra requires non-negative edge weights.")

        self.adj.setdefault(u, []).append((v, distance))
        self.adj.setdefault(v, []).append((u, distance))

    def dijkstra(self, source: str):
        distances = {node: math.inf for node in self.adj}
        previous = {node: None for node in self.adj}

        if source not in self.adj:
            return distances, previous

        distances[source] = 0
        heap = [(0, source)]

        while heap:
            current_distance, current = heapq.heappop(heap)

            if current_distance != distances[current]:
                continue

            for neighbor, weight in self.adj[current]:
                new_distance = current_distance + weight

                if new_distance < distances[neighbor]:
                    distances[neighbor] = new_distance
                    previous[neighbor] = current
                    heapq.heappush(heap, (new_distance, neighbor))

        return distances, previous

    def shortest_path(self, source: str, target: str) -> PathResult:
        distances, previous = self.dijkstra(source)

        if target not in distances or math.isinf(distances[target]):
            return PathResult(math.inf, [])

        path = []
        current = target

        while current is not None:
            path.append(current)
            if current == source:
                break
            current = previous[current]

        path.reverse()

        if not path or path[0] != source:
            return PathResult(math.inf, [])

        return PathResult(distances[target], path)
