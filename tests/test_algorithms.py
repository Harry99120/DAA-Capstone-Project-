import unittest

from relief_optimizer.graph import WeightedGraph
from relief_optimizer.knapsack import knapsack_01
from relief_optimizer.models import ReliefItem
from relief_optimizer.routing import nearest_neighbor_route
from relief_optimizer.sorting import merge_sort


class TestAlgorithms(unittest.TestCase):
    def setUp(self):
        self.items = [
            ReliefItem("A", "A", "X", 4, 40, 2, 3),
            ReliefItem("B", "B", "Y", 2, 25, 5, 1),
            ReliefItem("C", "C", "Z", 6, 60, 1, 2),
            ReliefItem("D", "D", "X", 3, 35, 4, 1),
        ]

    def test_merge_sort(self):
        result = merge_sort(self.items)
        self.assertEqual([x.item_id for x in result], ["B", "D", "C", "A"])

    def test_knapsack(self):
        value, selected, dp = knapsack_01(self.items, 6)
        self.assertEqual(value, 65)
        self.assertEqual(sum(x.weight for x in selected), 6)
        self.assertEqual(dp[-1][-1], 65)

    def test_dijkstra(self):
        graph = WeightedGraph()
        graph.add_edge("A", "B", 4)
        graph.add_edge("A", "C", 2)
        graph.add_edge("C", "B", 1)
        result = graph.shortest_path("A", "B")
        self.assertEqual(result.distance, 3)
        self.assertEqual(result.path, ["A", "C", "B"])

    def test_nearest_neighbor(self):
        graph = WeightedGraph()
        graph.add_edge("BASE", "A", 2)
        graph.add_edge("A", "B", 3)
        graph.add_edge("B", "BASE", 4)
        route, distance, _ = nearest_neighbor_route(graph, "BASE", ["A", "B"])
        self.assertEqual(route, ["BASE", "A", "B", "BASE"])
        self.assertAlmostEqual(distance, 9.0)


if __name__ == "__main__":
    unittest.main()
